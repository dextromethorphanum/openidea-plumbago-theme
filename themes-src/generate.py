"""Write the theme files of every theme in palettes.THEMES and check contrast.

    python3 themes-src/generate.py

The templates in themes-src/template/ are the `openidea-plugin new --template theme`
files (all 281 tokens, grouped and commented); only their values are replaced.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from palettes import THEMES, expand, _hex  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(__file__).parent / "template"
TOKEN_LINE = re.compile(r'^(\s*)"(--[a-z0-9-]+)": "([^"]*)"(,?)$')


def fill(template, tokens, used):
    out = []
    for line in template.splitlines():
        m = TOKEN_LINE.match(line)
        if m:
            indent, key, _, comma = m.groups()
            if key not in tokens:
                sys.exit("no value for " + key)
            used.add(key)
            line = '%s"%s": "%s"%s' % (indent, key, tokens[key], comma)
        out.append(line)
    return "\n".join(out) + "\n"


def add_extra(scheme, extra):
    """Append tokens the template does not list (font styles the IDE reads with a default)."""
    end = scheme.rindex("\n  }\n}")
    body = scheme[:end] + ",\n\n    // Font styles (read by the IDE, not in the template; the default is italic)\n"
    body += ",\n".join('    "%s": "%s"' % kv for kv in extra.items())
    return body + scheme[end:]


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in _hex(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def oklab(c):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in _hex(c))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995457 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


# Roles that sit next to each other in ordinary code and must not blur.
DISTINCT = ["keyword", "string", "type", "function", "number", "variable", "property", "annotation"]
MIN_DISTANCE = 0.06  # OKLab ΔE: below it two roles are hard to tell apart


def closest_pair(t):
    best = None
    for i, a in enumerate(DISTINCT):
        for b in DISTINCT[i + 1:]:
            ca, cb = t["--syn-" + a], t["--syn-" + b]
            if ca == cb:
                continue
            d = sum((x - y) ** 2 for x, y in zip(oklab(ca), oklab(cb))) ** 0.5
            if best is None or d < best[0]:
                best = (d, a, b)
    return best


# Backgrounds that code is painted on besides the plain editor, and the contrast every
# syntax colour keeps there. The current search result has to stand out more, so its
# target is lower.
SURFACES = {
    "--bg-editor-selection": 3.0,
    "--bg-text-search-result": 3.0,
    "--bg-text-search-result-current": 2.5,
    "--diff-modified": 3.0,
    "--diff-inserted": 3.0,
    "--diff-deleted": 3.0,
}


def report(name, t):
    d, a, b = closest_pair(t)
    print("%s: closest syntax colours %s / %s, ΔE %.3f%s" % (
        name, a, b, d, "" if d >= MIN_DISTANCE else "  (below %.2f)" % MIN_DISTANCE))
    bg = t["--bg-island"]
    checks = {"--fg": 4.5, "--fg-secondary": 4.5, "--fg-muted": 4.5, "--link": 4.5}
    checks.update({k: 4.5 for k in t if k.startswith("--syn-") and t[k].startswith("#")})
    low = []
    for k, need in sorted(checks.items()):
        r = contrast(t[k], bg)
        if r < need:
            low.append("  %-28s %s  %.2f < %.1f" % (k, t[k], r, need))
    for surface, need in SURFACES.items():
        for k in sorted(t):
            if k.startswith("--syn-") and t[k].startswith("#") and contrast(t[k], t[surface]) < need:
                low.append("  %-28s %s  %.2f < %.1f on %s" % (
                    k, t[k], contrast(t[k], t[surface]), need, surface))
    # Terminal text; the colour nearest the background (black on dark) is exempt.
    for k in sorted(t):
        if k.startswith("--terminal-ansi-") and t[k] != bg and contrast(t[k], bg) < 3.0:
            low.append("  %-28s %s  %.2f < 3.0" % (k, t[k], contrast(t[k], bg)))
    sel = contrast(t["--fg-editor"], t["--bg-editor-selection"])
    acc = contrast("#ffffff", t["--accent"])
    print("%s: text on selection %.2f, white on accent %.2f, %s" % (
        name, sel, acc, "all colours pass" if not low else "below target:"))
    for l in low:
        print(l)
    return not low and sel >= 4.5


def main():
    ok = True
    theme_tpl = (TEMPLATE / "theme.json").read_text()
    scheme_tpl = (TEMPLATE / "scheme.json").read_text()
    for stem, name, kind, palette in THEMES:
        tokens = expand(palette, kind == "dark")
        used = set()
        head = lambda s: s.replace("{{NAME}}", name).replace("{{ID}}", stem).replace("{{KIND}}", kind)
        theme = fill(head(theme_tpl), tokens, used)
        scheme = fill(head(scheme_tpl), tokens, used)
        extra = {k: v for k, v in palette.get("extra", {}).items()}
        missing = set(tokens) - used - set(extra)
        if missing:
            sys.exit("%s: tokens not in the template: %s" % (name, ", ".join(sorted(missing))))
        if extra:
            scheme = add_extra(scheme, extra)
        out = ROOT / "themes"
        out.mkdir(parents=True, exist_ok=True)
        (out / (stem + ".theme.json")).write_text(theme)
        (out / (stem + ".scheme.json")).write_text(scheme)
        ok &= report(name, tokens)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
