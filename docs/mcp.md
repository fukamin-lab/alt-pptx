# Alt-Pptx MCP — local Windows build

Both folders must exist. Give clients an explicit argument array, for example

```json
["mcp", "--automation-read-root", "C:/Slides/Input", "--automation-write-root", "C:/Slides/Output"]
```

This starts an in-process stdio server. Repeat flags for additional folders.
With either flag missing the process exits before initialization. Clients that previously
used just `mcp` must update their arguments. Live attachment and automatic launch cannot
enforce these roots and are disabled. Tool names and deckcraft resource URIs are unchanged.

## Confining file access

Place input decks and media in the read folder. Save presentations and exports in the
write folder. Repeat a flag to add another folder. Use absolute paths in tool calls.
Start with `new_presentation`, then `add_slide` and `save_presentation`.
Use `tools/list` for the exact argument schemas and `resources/list` for
`deckcraft://document` and `deckcraft://commands`.

Use dedicated folders without sensitive files. A Windows test for case-sensitive
directories currently fails. Avoid folders where another process can swap links
between a path check and a file operation.

## Tools

| Tool | What it does |
|---|---|
| `list_commands` | Every command (id, label, menu, shortcut, params doc), optionally filtered |
| `run_command` | Run one command: `{command, params}` — every menu item, ribbon button and gesture is a command |
| `batch` | Run several commands in order and stop at the first error |
| `new_presentation`, `open_presentation`, `save_presentation`, `export` | Files: native `.deckcraft`, PowerPoint `.pptx`, PDF (slides, notes pages, handouts), PNG/JPEG, outline, animated GIF (size, seconds per slide, loop, slides) |
| `inspect_document`, `inspect_slide` | Structure of the deck / one slide (shapes, text, placeholders, animations) |
| `render_slide` | A slide as an image the model can look at |
| `add_slide`, `go_to_slide` | Slides by layout |
| `add_shape`, `add_text_box`, `set_text` | Shapes and text |
| `insert_picture`, `insert_table`, `insert_chart` | Content |
| `select`, `pointer`, `select_tool`, `key`, `type_text` | The same selection, mouse and keyboard paths as the UI |
| `screenshot` | The whole window, UI included (requires a live window, unavailable in this CLI mode) |
| `call_app` | Any [control protocol](control-protocol.md) method (requires a live window, unavailable in this CLI mode) |
| `agent_folders` | Where the app opens and saves files for agents (`read_folder`, `write_folder`) |

A tool refuses an argument that is not in its schema (`insert_chart: unknown argument "data" (expected: categories, h, series, title, type, w, x, y)`). Keys inside `run_command`'s `params` are that command's parameters.

Useful commands for building decks: `slide.new {layout, title, body}`, `shape.insert {preset,
rect, text}`, `shape.connect {from, to, preset}`, `shape.freeform {points, closed, smooth}`,
`shape.merge {op, ids}`, `format.*`, `design.theme`, `transition.set`, `animation.set`,
`chart.*` (`chart.options {textColor}` colours a chart's title, axes, legend and labels), `table.*`, `file.export {path, layout}` (PDF) or `{path, width, secondsPerSlide, loop}`
(GIF). `alt-pptx-cli describe COMMAND` prints any
command's parameters.
