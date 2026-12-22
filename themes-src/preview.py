"""Write themes-src/preview.html: code in several languages for every theme.

    python3 themes-src/preview.py [theme name ...]

Samples are written with inline marks: [role|text] paints text with --syn-<role>;
unmarked text is plain editor text. A line starting with ">" is the caret line.
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from palettes import THEMES, expand  # noqa: E402

SAMPLES = {
    "Rust": r"""
[doc-comment|/// Splits a log line into its level and message.]
[annotation|#[inline\]]
[keyword|pub fn] [function|parse_line]([param|line]: &[type|str]) -> [type|Option]<([type|Level], &[type|str])> {
>    [keyword|let] [variable|line] = [variable|line].[function-call|trim]();
    [keyword|if] [variable|line].[function-call|len]() < [number|3] { [keyword|return] [constant|None]; }
    [comment|// TODO: support RFC 5424 priorities]
    [keyword|let] ([variable|head], [variable|rest]) = [variable|line].[function-call|split_once]([string|'][escape|\t][string|'])?;
    [keyword|match] [variable|head] {
        [string|"ERROR"] => [type|Level]::[constant|Error],
        [variable|other] => [builtin|panic!]([string|"unknown level {other}"]),
    }
}""",
    "PHP": r"""
[keyword|public function] [function|latestRates](
    [type|Connection] [variable|$db],
    [type|DateTimeInterface] [variable|$date],
): ?[type|RateList] {
    [variable|$rows] = [variable|$db]->[function-call|table]([string|'rates'])
>        ->[function-call|where]([string|'day'], [string|'<='], [variable|$date]->[function-call|format]([string|'Y-m-d']))
        ->[function-call|where]([string|'is_active'], [keyword|true])
        ->[function-call|where]([string|'status'], [type|Status]::[property|PUBLISHED]);
    [variable|$this]->[property|count] += [number|1];  [comment|// cached below]""",
    "TypeScript": r"""
[keyword|import] { [variable|useState] } [keyword|from] [string|"react"];

[keyword|export] [keyword|interface] [type|User] { [property|id]: [type|number]; [property|name]: [type|string] }

[keyword|export] [keyword|async] [keyword|function] [function|loadUsers]([param|limit] = [number|20]): [type|Promise]<[type|User][]> {
>  [keyword|const] [variable|res] = [keyword|await] [builtin|fetch]([string|`/api/users?limit=][keyword|${][variable|limit][keyword|}][string|`]);
  [keyword|if] (![variable|res].[property|ok]) [keyword|throw] [keyword|new] [type|Error]([variable|res].[property|statusText]);
  [keyword|return] [variable|res].[function-call|json]();  [comment|// TODO: paginate]
}""",
    "Python": r'''
[decorator|@dataclass]
[keyword|class] [type|Invoice]:
    [docstring|"""A customer invoice with VAT applied."""]
    [property|items]: [type|list][[type|Item]]
>    [property|VAT_RATE] = [number|0.2]

    [keyword|def] [function|total]([self|self], [param|discount]: [type|float] = [number|0.0]) -> [type|float]:
        [variable|net] = [builtin|sum]([variable|i].[property|price] [keyword|for] [variable|i] [keyword|in] [self|self].[property|items])
        [keyword|return] [builtin|round]([variable|net] * ([number|1] + [self|self].[property|VAT_RATE]) - [param|discount], [number|2])''',
    "Go": r"""
[keyword|package] [go-package|server]

[keyword|func] (s *[go-type|Server]) [function|Handle]([param|w] [go-package|http].[go-type|ResponseWriter], [param|r] *[go-package|http].[go-type|Request]) {
>	[variable|id], [variable|err] := [go-package|strconv].[go-call|Atoi]([param|r].[property|URL].[go-call|Query]().[go-call|Get]([string|"id"]))
	[keyword|if] [variable|err] != [constant|nil] {
		[go-package|http].[go-call|Error]([param|w], [string|"bad id"], [go-package|http].[constant|StatusBadRequest])
		[keyword|return]
	}
	[comment|// lookup is cached for 5 minutes]
}""",
    "Java": r"""
[annotation|@Service]
[keyword|public final class] [type|OrderService] {
    [keyword|private static final] [type|int] [constant|MAX_RETRIES] = [number|3];
>    [keyword|private final] [type|OrderRepository] [property|repository];

    [doc-comment|/** Cancels the order. ][doc-comment-tag|@param][doc-comment| ][doc-comment-tag-value|id][doc-comment| the order id */]
    [keyword|public void] [function|cancel]([type|long] [param|id]) {
        [type|Order] [variable|order] = [property|repository].[function-call|findById]([param|id]).[function-call|orElseThrow]();
        [variable|order].[function-call|setStatus]([type|Status].[constant|CANCELLED]);
    }
}""",
}

MARK = re.compile(r"\[([a-z-]+)\|((?:[^\]\\]|\\.)*)\]")
# What the IDE draws in italics unless the theme sets --syn-<role>-italic.
ITALIC_BY_DEFAULT = {"constant", "doc-comment", "docstring"}


def resolve(t, key):
    """Follow var(--other) references to a literal value."""
    v = t[key]
    while v.startswith("var(--"):
        v = t[v[4:-1]]
    return v


def style(t, extra, role):
    color = resolve(t, "--syn-" + role)
    if role == "comment":
        italic = t["--syn-comment-style"]
    else:
        italic = extra.get("--syn-%s-italic" % role, "italic" if role in ITALIC_BY_DEFAULT else "normal")
    return "color:%s;font-style:%s" % (color, italic)


def render_line(t, extra, line):
    out, pos = [], 0
    for m in MARK.finditer(line):
        out.append(html.escape(line[pos:m.start()]))
        text = m.group(2).replace("\\]", "]")
        out.append('<span style="%s">%s</span>' % (style(t, extra, m.group(1)), html.escape(text)))
        pos = m.end()
    out.append(html.escape(line[pos:]))
    return "".join(out)


def code(t, extra, sample):
    rows = []
    for i, line in enumerate(sample.strip("\n").split("\n"), 1):
        caret = line.startswith(">")
        line = line[1:] if caret else line
        bg = ' style="background:%s"' % t["--bg-current-line"] if caret else ""
        num = t["--fg-line-number-current" if caret else "--fg-line-number"]
        rows.append('<div%s><span style="color:%s;display:inline-block;width:2.2em">%d</span>%s</div>' % (
            bg, num, i, render_line(t, extra, line.replace("\t", "    "))))
    return "".join(rows)


def card(name, kind, t, extra):
    swatches = "".join('<i title="%s" style="background:%s"></i>' % (k, resolve(t, "--syn-" + k)) for k in (
        "keyword", "function", "type", "string", "number", "variable", "property", "annotation", "comment"))
    blocks = "".join(f"""
    <figure><figcaption style="color:{t['--fg-muted']}">{lang}</figcaption>
    <pre style="background:{t['--bg-island']};color:{t['--fg-editor']}">{code(t, extra, src)}</pre></figure>"""
                     for lang, src in SAMPLES.items())
    return f"""
<section style="background:{t['--bg-frame']};border-color:{t['--border-strong']}">
  <header style="color:{t['--fg']}">
    <b>{name}</b> <span style="color:{t['--fg-muted']}">{kind}</span>
    <span class="sw">{swatches}</span>
    <button style="background:{t['--accent']};color:{t['--fg-on-accent']}">Apply</button>
    <a style="color:{t['--link']}">link</a>
  </header>
  <div class="grid">{blocks}</div>
</section>"""


def main():
    names = sys.argv[1:]
    cards = "".join(card(name, kind, expand(p, kind == "dark"), p.get("extra", {}))
                    for _, name, kind, p in THEMES if not names or name in names)
    page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Theme preview</title>
<style>
body {{ margin: 0; padding: 16px; background: #777; font: 13px system-ui, sans-serif; display: grid; gap: 16px; }}
section {{ border: 1px solid; border-radius: 10px; padding: 10px; }}
header {{ display: flex; gap: 12px; align-items: center; padding: 2px 6px 8px; }}
.sw {{ display: flex; gap: 4px; margin-left: 12px; }}
.sw i {{ width: 16px; height: 16px; border-radius: 4px; }}
button {{ border: 0; border-radius: 4px; padding: 3px 12px; margin-left: auto; font: inherit; }}
.grid {{ display: grid; gap: 8px; grid-template-columns: repeat(auto-fit, minmax(520px, 1fr)); }}
figure {{ margin: 0; }}
figcaption {{ padding: 0 4px 3px; font-size: 11px; }}
pre {{ margin: 0; padding: 10px 6px; border-radius: 8px; font: 12px/1.6 "JetBrains Mono", ui-monospace, monospace; overflow: auto; }}
</style></head><body>{cards}
</body></html>
"""
    out = Path(__file__).parent / "preview.html"
    out.write_text(page)
    print(out)


if __name__ == "__main__":
    main()
