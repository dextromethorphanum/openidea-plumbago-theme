"""Palettes of the Plumbago themes (dark and light).

Each theme is a small set of named colours (`P`) expanded into every themeable
OpenIDEA token. `generate.py` writes them into the theme files and checks
contrast. Edit colours here, then run:  python3 themes-src/generate.py
"""


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """a blended toward b by t (0..1), as #rrggbb."""
    ra, ga, ba = _hex(a)
    rb, gb, bb = _hex(b)
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in ((ra, rb), (ga, gb), (ba, bb)))


def syntax_aliases():
    """Language-specific tokens that follow the generic syntax colours."""
    return {
        "--syn-global": "var(--syn-variable)",
        "--syn-namespace": "var(--fg-editor)",
        "--syn-python-local-variable": "var(--syn-variable)",
        "--syn-python-global-variable": "var(--syn-global)",
        "--syn-python-instance-attribute": "var(--syn-property)",
        "--syn-python-class-attribute": "var(--syn-property)",
        "--syn-python-constant": "var(--syn-constant)",
        "--syn-python-property": "var(--syn-property)",
        "--syn-python-type-parameter": "var(--syn-type)",
        "--syn-python-parentheses": "var(--syn-punct)",
        "--syn-python-brackets": "var(--syn-punct)",
        "--syn-python-braces": "var(--syn-punct)",
        "--syn-python-nested-function": "var(--syn-function)",
        "--syn-python-method-call": "var(--syn-function-call)",
        "--syn-python-annotation": "var(--syn-type)",
        "--syn-python-format": "var(--syn-escape)",
        "--syn-python-builtin": "var(--syn-builtin)",
        "--syn-python-predefined-definition": "var(--syn-predefined)",
        "--syn-python-predefined-usage": "var(--syn-predefined)",
        "--syn-python-fstring": "var(--syn-string)",
        "--syn-python-bytes": "var(--syn-string)",
        "--syn-python-docstring-tag": "var(--syn-doc-comment-tag)",
        "--syn-python-docstring-tag-effect": "var(--syn-doc-comment-tag-effect)",
        "--syn-python-docstring-keyword": "var(--syn-doc-comment-tag-value)",
        "--syn-php-variable": "var(--syn-property)",
        "--syn-php-function-call": "var(--syn-function-call)",
        "--diff-separator-wave": "var(--fg-subtle)",
        "--bg-log-current-branch": "color-mix(in srgb, var(--accent) 8%, var(--bg-app))",
        "--bg-stripe-tooltip": "var(--bg-tooltip)",
        "--fg-stripe-tooltip": "var(--fg-tooltip)",
        "--border-stripe-tooltip": "var(--border-tooltip)",
        "--shadow-stripe-tooltip": "var(--shadow-tooltip)",
        "--fg-editor-selection": "inherit",
        "--fg-identifier-under-caret": "inherit",
        "--fg-identifier-under-caret-write": "inherit",
        "--syn-doc-comment-tag-effect": "none",
        "--traffic-close": "#ff5f57",
        "--traffic-close-border": "#e0443e",
        "--traffic-close-pressed": "#bf4942",
        "--traffic-glyph": "#4d0000",
    }


def expand(P, dark):
    """Every themeable token from the palette P."""
    t = syntax_aliases()
    ink = P["fg"]
    # ── Surfaces, lines, text ────────────────────────────────────────────────
    t.update({
        "--bg-app": P["island"],
        "--bg-island": P["island"],
        "--bg-frame": P["frame"],
        "--bg-elev": P["elev"],
        "--bg-popup": P["popup"],
        "--bg-floating-toolbar": P["popup"],
        "--bg-hover": P["hover"],
        "--bg-selected": P["sel"],
        "--bg-selected-strong": P["sel_strong"],
        "--bg-current-line": P["line"],
        "--bg-debug-line": P["debug_line"],
        "--bg-backdrop": P["frame"],
        "--bg-input": P["field"],
        "--bg-field": P["field"],
        "--bg-checkbox": P["field"],
        "--bg-dialog": P["dialog"],
        "--bg-popup-inline": P["elev"],
        "--bg-popup-advertiser": P["elev"],
        "--bg-control": P["control"],
        "--bg-control-hover": P["control_hover"],
        "--bg-active": P["active"],
        "--border": P["border"],
        "--border-popup": P["border_popup"],
        "--border-strong": P["border_strong"],
        "--border-window": P["border_strong"],
        "--border-editor-tabs": P["border"],
        "--border-button": P["border_strong"],
        "--border-checkbox": P["fg_faint"],
        "--control-off": P["control_off"],
        "--fg-strong": P["fg_strong"],
        "--fg-emphasis": P["fg_strong"],
        "--fg": ink,
        "--fg-secondary": P["fg_secondary"],
        "--fg-muted": P["fg_muted"],
        "--fg-subtle": P["fg_subtle"],
        "--fg-faint": P["fg_faint"],
        "--fg-gutter": P["gutter"],
        "--fg-icon": P["icon"],
        "--fg-stripe-label": P["fg_secondary"],
        "--fg-stripe-selected-active": "#ffffff",
        # ── Accent ──────────────────────────────────────────────────────────
        "--accent": P["accent"],
        "--bg-button-primary-hover": P["accent_hover"],
        "--fg-on-accent": "#ffffff",
        "--fg-button-primary": "#ffffff",
        "--link": P["link"],
        "--link-hover": P["link_hover"],
        "--focus-ring-soft": P["focus"],
        "--bg-tab-selected": P["tab"],
        "--border-tab-selected": P["tab_border"],
        "--bg-tab-selected-inactive": P["frame"],
        "--border-tab-selected-inactive": P["border_strong"],
        "--bg-tree-selected": P["sel"],
        "--bg-tree-selected-inactive": P["sel_inactive"],
        "--bg-toolbar-selected": P["sel_strong"],
        "--bg-toolbar-selected-hover": mix(P["sel_strong"], P["accent"], 0.3),
        "--bg-toggle-on": P["toggle_on"],
        "--fg-toggle-on": "#ffffff",
        "--bg-toggle-off": P["field"],
        "--fg-toggle-off": P["fg_subtle"],
        "--border-toggle": P["control_off"],
        "--bg-toggle-knob": P["control_off"],
        "--bg-progress-track": P["active"],
        "--bg-counter": P["fg_subtle"],
        "--fg-counter": "#000000" if dark else "#ffffff",
        "--bg-button": "transparent" if dark else P["popup"],
        "--bg-tooltip": P["tooltip"],
        "--fg-tooltip": ink,
        "--border-tooltip": P["tooltip_border"],
        # ── Translucent overlays ────────────────────────────────────────────
        **({
            "--bg-stripe-hover": "#ffffff17", "--bg-stripe-selected": "#ffffff29",
            "--bg-tab-hover": "#ffffff17", "--bg-tree-hover": "#ffffff10",
            "--bg-toolbar-hover": "#ffffff17", "--bg-toolbar-pressed": "#ffffff29",
            "--scrollbar-thumb": "#ffffff33", "--scrollbar-thumb-hover": "#ffffff59",
            "--bg-scrim": "rgba(0, 0, 0, 0.45)",
            "--shadow-popup": "0 6px 20px rgba(0, 0, 0, 0.45)",
            "--shadow-dialog": "0 0 0 0.5px rgba(0, 0, 0, 0.6), 0 10px 24px rgba(0, 0, 0, 0.35), 0 24px 72px rgba(0, 0, 0, 0.45)",
            "--shadow-tooltip": "0 4px 12px rgba(0, 0, 0, 0.4)",
            "--shadow-balloon": "0 8px 24px rgba(0, 0, 0, 0.45)",
            "--bg-inlay": P["inlay_bg"],
        } if dark else {
            "--bg-stripe-hover": "#00000012", "--bg-stripe-selected": "#00000020",
            "--bg-tab-hover": "#00000012", "--bg-tree-hover": "#00000008",
            "--bg-toolbar-hover": "#00000012", "--bg-toolbar-pressed": "#00000020",
            "--scrollbar-thumb": "#00000033", "--scrollbar-thumb-hover": "#00000080",
            "--bg-scrim": "rgba(0, 0, 0, 0.16)",
            "--shadow-popup": "0 6px 20px rgba(0, 0, 0, 0.12)",
            "--shadow-dialog": "0 0 0 0.5px rgba(0, 0, 0, 0.1), 0 10px 24px rgba(0, 0, 0, 0.1), 0 24px 72px rgba(0, 0, 0, 0.2)",
            "--shadow-tooltip": "0 4px 12px rgba(0, 0, 0, 0.12)",
            "--shadow-balloon": "0 8px 24px rgba(0, 0, 0, 0.14)",
            "--bg-inlay": P["inlay_bg"],
        }),
        "--traffic-off": P["active"],
        "--traffic-off-border": P["border_strong"],
        # ── Status, charts ──────────────────────────────────────────────────
        "--danger": P["danger"],
        "--warning": P["warning"],
        "--success": P["success"],
        "--info": P["info"],
        "--db-connected": P["success"],
        "--db-connected-ring": mix(P["success"], P["island"], 0.5),
        "--chart-series": P["danger"],
        "--chart-series-secondary": P["warning"],
        "--bg-search-match": P["match"],
        "--bg-search-match-current": P["match_current"],
        "--fg-search-match": P["match_fg"],
        "--bg-list-match": P["match"],
        "--fg-list-match": P["match_fg"],
    })
    for kind in ("info", "error", "warning", "success"):
        tone = {"info": P["info"], "error": P["danger"], "warning": P["warning"], "success": P["success"]}[kind]
        t["--bg-feedback-" + kind] = mix(P["island"], tone, 0.16 if dark else 0.07)
        t["--border-feedback-" + kind] = mix(P["island"], tone, 0.38 if dark else 0.35)
    # ── VCS and diff ─────────────────────────────────────────────────────────
    for k in ("modified", "added", "deleted", "untracked", "ignored", "conflict"):
        t["--vcs-" + k] = P["vcs_" + k]
    for k in ("modified", "added", "deleted"):
        t["--gutter-" + k] = P["gutter_" + k]
    t.update({
        "--diff-modified": P["diff_modified"],
        "--diff-inserted": P["diff_inserted"],
        "--diff-deleted": P["diff_deleted"],
        "--diff-modified-stripe": mix(P["diff_modified"], P["vcs_modified"], 0.25),
        "--diff-inserted-stripe": mix(P["diff_inserted"], P["vcs_added"], 0.25),
        "--diff-deleted-stripe": mix(P["diff_deleted"], P["vcs_deleted"], 0.25),
        "--diff-conflict-stripe": mix(P["island"], P["vcs_conflict"], 0.4 if dark else 0.3),
    })
    # ── Syntax ───────────────────────────────────────────────────────────────
    S = P["syn"]
    t.update({"--syn-" + k: v for k, v in S.items()})
    t.update({
        "--syn-comment-style": P["comment_style"],
        "--syn-doc-markup-bg": "transparent",
        "--syn-inline-value": S["comment"],
    })
    for i, c in enumerate(P["rainbow"], 1):
        t["--syn-rainbow-%d" % i] = c
    for i, c in enumerate(P["brackets"], 1):
        t["--syn-bracket-%d" % i] = c
    # ── Editor ───────────────────────────────────────────────────────────────
    t.update({
        "--fg-editor": ink,
        "--caret": P["caret"],
        "--fg-line-number": P["gutter"],
        "--fg-line-number-current": P["fg_secondary"],
        "--border-gutter": P["border"],
        "--border-indent-guide": P["indent"],
        "--border-indent-guide-active": P["indent_active"],
        "--border-right-margin": P["indent"],
        "--border-doc-comment-guide": P["indent"],
        "--bg-editor-selection": P["esel"],
        "--bg-editor-selection-inactive": P["esel_inactive"],
        "--bg-text-search-result": P["find"],
        "--bg-text-search-result-current": P["find_current"],
        "--bg-search-result": P["find_usage"],
        "--bg-matched-brace": P["brace"],
        "--bg-matched-tag": P["brace_tag"],
        "--bg-fold-placeholder": P["inlay_bg"],
        "--fg-fold-placeholder": P["fg_muted"],
        "--fg-fold-marker": P["fg_subtle"],
        "--fg-whitespace": P["whitespace"],
        "--fg-unused": P["fg_subtle"],
        "--fg-deprecated": P["fg_muted"],
        "--bg-identifier-under-caret": P["ident"],
        "--bg-identifier-under-caret-write": P["ident_write"],
        "--fg-inlay": P["fg_muted"],
        "--wave-typo": P["success"],
        "--wave-error": P["wave_error"],
        "--wave-warning": P["wave_warning"],
        "--editor-error-decoration": "underline wavy " + P["wave_error"],
        "--editor-warning-decoration": "underline wavy " + P["wave_warning"],
        "--editor-warning-background": "transparent",
        "--matched-brace-weight": "700",
        "--bg-breakpoint-line": P["breakpoint"],
        "--fg-completion-match": P["link"],
        "--bg-editor-inline": P["elev"],
        "--bg-editor-banner": mix(P["island"], P["accent"], 0.18 if dark else 0.08),
        "--fg-weak-warning": P["fg_subtle"],
        "--fg-bulb": P["wave_warning"],
    })
    names = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
    for prefix in ("--ansi-", "--terminal-ansi-"):
        for n, c in zip(names, P["ansi"]):
            t[prefix + n] = c
        for n, c in zip(names, P["ansi_bright"]):
            t[prefix + "bright-" + n] = c
    return t


# ═════════════════════════════════════════════════════════════════════════════
# Plumbago — dark and strict: neutral graphite greys, darker chrome around the
# editor, one indigo accent, everything upright (no italics). Syntax hues are
# spread around the wheel so neighbours never blur: coral numbers, amber types,
# olive annotations, sage strings, teal functions, blue keywords, lilac
# variables, rose properties and constants.
# ═════════════════════════════════════════════════════════════════════════════
UPRIGHT = {
    "--syn-constant-italic": "normal",
    "--syn-static-italic": "normal",
    "--syn-doc-comment-italic": "normal",
    "--syn-docstring-italic": "normal",
}

# Tokens the IDE reads that the template does not list, the same in every theme.
EXTRA = {
    **UPRIGHT,
    # `run(data: $data)`: unset, the name takes the parameter colour and blurs with `$data`.
    "--syn-php-named-argument": "var(--syn-keyword-arg)",
}

PLUMBAGO = {
    "island": "#1e1e20", "frame": "#17171a", "elev": "#212124", "popup": "#252528",
    "dialog": "#1e1e20", "field": "#2a2a2e", "control": "#29292d", "control_hover": "#313136",
    "active": "#3a3a40", "hover": "#29292e", "line": "#252529", "debug_line": "#2f3452",
    "border": "#29292d", "border_popup": "#3d3d44", "border_strong": "#38383f",
    "control_off": "#5b5b63", "tooltip": "#2a2a2e", "tooltip_border": "#3d3d44",
    "fg": "#c8c8cc", "fg_strong": "#e8e8ec", "fg_secondary": "#9d9da5", "fg_muted": "#8e8e96",
    "fg_subtle": "#707078", "fg_faint": "#58585f", "gutter": "#5f6068", "icon": "#c0c0c6",
    "accent": "#5661d4", "accent_hover": "#4b55c2", "link": "#9aa2f5", "link_hover": "#bcc1ff",
    "focus": "#5661d4", "toggle_on": "#5661d4",
    "sel": "#2d3260", "sel_strong": "#383f7a", "sel_inactive": "#323238",
    "tab": "#24253a", "tab_border": "#5661d4",
    "match": "#c9a24a", "match_current": "#e8c060", "match_fg": "#1e1e20",
    "danger": "#f0616d", "warning": "#d9a843", "success": "#6fbf8a", "info": "#7b95f0",
    "vcs_modified": "#7ea7f0", "vcs_added": "#6fbf8a", "vcs_deleted": "#7a7d85",
    "vcs_untracked": "#e58a8a", "vcs_ignored": "#8a8d94", "vcs_conflict": "#f0616d",
    "gutter_modified": "#4a63b8", "gutter_added": "#3e8a58", "gutter_deleted": "#a04848",
    "diff_modified": "#232a44", "diff_inserted": "#1f3328", "diff_deleted": "#3a2427",
    "caret": "#aab1ff", "indent": "#2c2c31", "indent_active": "#55555d", "whitespace": "#45454c",
    "esel": "#30355f", "esel_inactive": "#2b2e45",
    "find": "#3f3518", "find_current": "#5a4508", "find_usage": "#253b2c",
    "brace": "#353a55", "brace_tag": "#2e3040", "ident": "#2e3142", "ident_write": "#40303a",
    "inlay_bg": "#2a2a2e", "breakpoint": "#3d2529",
    "wave_error": "#f0616d", "wave_warning": "#d9a843",
    "comment_style": "normal",
    "extra": EXTRA,
    "syn": {
        "keyword": "#78a2e8",          # steel blue
        "string": "#9cc49a",           # sage
        "type": "#e0b872",             # amber
        "function": "#5ec4bf",         # teal
        "function-call": "#9ed3cf",    # pale teal
        "shell-command": "#5ec4bf",
        "comment": "#82868f",          # graphite
        "doc-comment": "#8d95a1",
        "doc-comment-tag": "#78a2e8",
        "doc-comment-tag-value": "#b0b7c2",
        "doc-markup": "#9ba4b0",
        "docstring": "#8d95a1",
        "annotation": "#98904a",       # olive
        "decorator": "#98904a",
        "number": "#e59b7b",           # coral
        "punct": "#a0a0a8",
        "variable": "#c49ae0",         # lilac: variables in every language
        "param": "#c49ae0",
        "property": "#e48fab",         # rose: fields, properties, enum cases
        "constant": "#e48fab",
        "php-variable": "var(--syn-variable)",
        "go-package": "#e0b872",
        "go-type": "#e0b872",
        "go-call": "#9ed3cf",
        "builtin": "#5ec4bf",
        "self": "#78a2e8",
        "keyword-arg": "#e48fab",
        "predefined": "#5ec4bf",
        "escape": "#e0b872",
        "regexp": "#e59b7b",
        "tag": "#78a2e8",
        "custom-tag": "#e0b872",
        "attribute": "#5ec4bf",
        "todo": "#e0b872",
        "link": "#9aa2f5",
        "markup-heading": "#78a2e8",
        "markup-code": "#9cc49a",
        "invalid": "#f0616d",
    },
    "rainbow": ["#5ec4bf", "#e0b872", "#c49ae0", "#9cc49a", "#e59b7b"],
    "brackets": ["#e0b872", "#c49ae0", "#5ec4bf", "#9cc49a", "#e59b7b"],
    "ansi": ["#1e1e20", "#e5636e", "#6fbf8a", "#d9b25a", "#6f8ff0", "#c084e0", "#5cc0d4", "#c8c8cc"],
    "ansi_bright": ["#6a6d75", "#f2848d", "#8fd9a6", "#ecc97a", "#94acff", "#d4a3f0", "#84d6e6", "#f0f0f2"],
}

# ═════════════════════════════════════════════════════════════════════════════
# Plumbago Light — the same theme on a neutral light grey: the same roles and
# hues as Plumbago, in deep inks that keep AA contrast on the light editor.
# ═════════════════════════════════════════════════════════════════════════════
PLUMBAGO_LIGHT = {
    "island": "#fbfbfc", "frame": "#eeeef1", "elev": "#f4f4f6", "popup": "#ffffff",
    "dialog": "#f4f4f6", "field": "#ffffff", "control": "#ffffff", "control_hover": "#f2f2f5",
    "active": "#dcdce2", "hover": "#ececf0", "line": "#f3f3f6", "debug_line": "#dde0f7",
    "border": "#e6e6ea", "border_popup": "#d2d2d9", "border_strong": "#d2d2d9",
    "control_off": "#bdbdc6", "tooltip": "#ffffff", "tooltip_border": "#d2d2d9",
    "fg": "#25252b", "fg_strong": "#0d0d10", "fg_secondary": "#55555e", "fg_muted": "#62626b",
    "fg_subtle": "#74747d", "fg_faint": "#a0a0a9", "gutter": "#a5a5ae", "icon": "#5a5a63",
    "accent": "#4b55c8", "accent_hover": "#3f48b0", "link": "#3d47b8", "link_hover": "#2c3490",
    "focus": "#a9afef", "toggle_on": "#4b55c8",
    "sel": "#dfe1fa", "sel_strong": "#cbcff7", "sel_inactive": "#e6e6ea",
    "tab": "#e7e9fb", "tab_border": "#9aa1ee",
    "match": "#fde6a8", "match_current": "#f6c75a", "match_fg": "#0d0d10",
    "danger": "#c8323f", "warning": "#946708", "success": "#2f7d4b", "info": "#3a55c8",
    "vcs_modified": "#2a55c0", "vcs_added": "#2d7a3a", "vcs_deleted": "#74747d",
    "vcs_untracked": "#b23a4a", "vcs_ignored": "#8a5a12", "vcs_conflict": "#d42a36",
    "gutter_modified": "#9aaef0", "gutter_added": "#8fcb9b", "gutter_deleted": "#e0a0a6",
    "diff_modified": "#dde5f8", "diff_inserted": "#d8f0dc", "diff_deleted": "#f8dfe1",
    "caret": "#4b55c8", "indent": "#ececf0", "indent_active": "#b8b8c2", "whitespace": "#c2c2ca",
    "esel": "#d6dbf8", "esel_inactive": "#e1e4f8",
    "find": "#fde3a1", "find_current": "#f6cd6e", "find_usage": "#d9ecd0",
    "brace": "#d4d8f5", "brace_tag": "#e3e6f8", "ident": "#e8e8f2", "ident_write": "#f6e3ea",
    "inlay_bg": "#00000010", "breakpoint": "#fae6e6",
    "wave_error": "#d42a2a", "wave_warning": "#b57f10",
    "comment_style": "normal",
    "extra": EXTRA,
    "syn": {
        "keyword": "#2f5fc4",          # steel blue
        "string": "#3f7a3d",           # sage
        "type": "#8f5510",             # amber
        "function": "#0f7a78",         # teal
        "function-call": "#22605f",
        "shell-command": "#0f7a78",
        "comment": "#6f6f79",
        "doc-comment": "#66717d",
        "doc-comment-tag": "#2f5fc4",
        "doc-comment-tag-value": "#45454e",
        "doc-markup": "#5d6977",
        "docstring": "#5f6b77",
        "annotation": "#54481e",       # olive
        "decorator": "#54481e",
        "number": "#b0461d",           # coral
        "punct": "#5a5a63",
        "variable": "#8640b8",         # lilac
        "param": "#8640b8",
        "property": "#b02f6a",         # rose
        "constant": "#b02f6a",
        "php-variable": "var(--syn-variable)",
        "go-package": "#8f5510",
        "go-type": "#8f5510",
        "go-call": "#22605f",
        "builtin": "#0f7a78",
        "self": "#2f5fc4",
        "keyword-arg": "#b02f6a",
        "predefined": "#0f7a78",
        "escape": "#8f5510",
        "regexp": "#b0461d",
        "tag": "#2f5fc4",
        "custom-tag": "#8f5510",
        "attribute": "#0f7a78",
        "todo": "#8f5510",
        "link": "#3d47b8",
        "markup-heading": "#2f5fc4",
        "markup-code": "#3f7a3d",
        "invalid": "#d42a2a",
    },
    "rainbow": ["#0f7a78", "#8f5510", "#8640b8", "#3f7a3d", "#b0461d"],
    "brackets": ["#8f5510", "#8640b8", "#0f7a78", "#3f7a3d", "#b0461d"],
    "ansi": ["#25252b", "#c8323f", "#2f7d4b", "#946708", "#2f5fc4", "#8640b8", "#0f7a78", "#74747d"],
    "ansi_bright": ["#62626b", "#de4d58", "#3f9a5e", "#b3850f", "#4a78dc", "#a05ad0", "#1d9895", "#8a8a93"],
}

THEMES = [
    # (theme file stem, display name, kind, palette)
    ("plumbago", "Plumbago", "dark", PLUMBAGO),
    ("plumbago-light", "Plumbago Light", "light", PLUMBAGO_LIGHT),
]
