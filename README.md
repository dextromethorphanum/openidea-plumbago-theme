<p align="center"><img src="icons/plugin_dark.svg" width="96" alt=""></p>

# Plumbago

A strict theme pair for [OpenIDEA](https://github.com/l0ng-ai/openidea): **Plumbago** (dark)
and **Plumbago Light**. Graphite greys, one indigo accent, no italics.

*Plumbago* is an old name for graphite, and also a plant with blue flowers.

![Plumbago, the dark theme, with Rust, PHP, TypeScript, Python, Go and Java samples](docs/dark.png)

![Plumbago Light with the same samples](docs/light.png)

<sub>Rendered from the theme's colours by `themes-src/preview.py`; not screenshots of the IDE.</sub>

## What it does

- **Neutral surfaces.** Greys with no warm tint, and window chrome a shade apart from the editor.
- **Colours that don't blur.** Keywords, functions, types, strings, numbers, variables and
  fields each have their own hue, the same in every language and in both themes.
- **Readable contrast.** Every syntax colour, comments included, has at least 4.5:1 contrast
  with the editor background (WCAG AA), at least 3:1 on selected text, search results and
  diff lines, and at least 2.5:1 on the current search result.
- **No italics.** Comments, doc comments, constants and static members are all upright.
- **Terminal included.** Matching ANSI palettes for the console and the terminal.

The plugin is data only: it has no code and asks for no permissions.

## Install

**From the marketplace** (once the plugin is listed): *Settings › Plugins*, search for
**Plumbago**, install it, then press **Apply** next to Plumbago or Plumbago Light.

**From a release:** download the `.oiplugin` file from
[Releases](https://github.com/dextromethorphanum/openidea-plumbago-theme/releases), then
*Settings › Plugins › ⚙ › Install Plugin from Package File…*

Needs plugin API 1.2 or later.

## Palette

| Role | Plumbago | Plumbago Light | |
|---|---|---|---|
| Editor background | `#1e1e20` | `#fbfbfc` | graphite / paper grey |
| Window chrome | `#17171a` | `#eeeef1` | |
| Text | `#c8c8cc` | `#25252b` | |
| Accent | `#5661d4` | `#4b55c8` | indigo |
| Keywords | `#78a2e8` | `#2f5fc4` | steel blue |
| Functions, builtins | `#5ec4bf` | `#0f7a78` | teal |
| Types | `#e0b872` | `#8f5510` | amber |
| Strings | `#9cc49a` | `#3f7a3d` | sage |
| Numbers | `#e59b7b` | `#b0461d` | coral |
| Variables, parameters | `#c49ae0` | `#8640b8` | lilac |
| Fields, constants, enum cases | `#e48fab` | `#b02f6a` | rose |
| Annotations, decorators | `#98904a` | `#54481e` | dark olive |
| Comments | `#82868f` | `#6f6f79` | grey, upright |

## Development

The files in `themes/` are generated; don't edit them by hand. Change the colours in
[`themes-src/palettes.py`](themes-src/palettes.py), then run (Python 3, no dependencies):

```sh
python3 themes-src/generate.py   # writes themes/ and checks contrast
python3 themes-src/preview.py    # writes themes-src/preview.html, both themes side by side
openidea-plugin check            # validates the plugin as the IDE would
```

The generator also reports the two closest syntax colours (OKLab ΔE), so a palette change
can't quietly make two roles look alike.

To try changes in the IDE, run `openidea-plugin link` in this folder, then use
**Reload Plugins** after each edit.

## License

[Apache License 2.0](LICENSE)
