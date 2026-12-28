# Alt-Pptx

<img src="assets/app-icon/hicolor/128x128/apps/io.github.fukaminlab.altpptx.png" width="96" height="96" alt="Alt-Pptx icon">

Alt-Pptx is an independent fork of [DeckCraft](https://github.com/storytold/deckcraft), originally developed by the DeckCraft contributors and the ArtCraft team. It is a Rust presentation editor with an interactive desktop app, a CLI, and an MCP server. It opens and saves PPTX and native `.deckcraft` presentations.

- [Build and run](#getting-started)
- [CLI and MCP](#agents-cli-and-mcp)
- [License and credits](#license-and-credits)

The [official product page](https://getartcraft.com/apps/deckcraft), [issues](https://github.com/storytold/deckcraft/issues), [upstream releases](https://github.com/storytold/deckcraft/releases), and [ArtCraft Discord](https://discord.gg/artcraft) refer to upstream DeckCraft. See also the [ArtCraft home page](https://getartcraft.com/) and [app directory](https://getartcraft.com/apps). This fork disables in-app updates and upstream publishing jobs.

## What works today

Alt-Pptx is in alpha, heading for beta (see the [roadmap](ROADMAP.md)).
Today it can:

- **Make decks**: slide masters and eleven layouts with placeholders that inherit position and
  formatting, eight original themes with colour and font schemes, sections, notes, comments,
  headers and footers, custom slide sizes.
- **Draw**: 150+ preset shapes with adjust handles, connectors that stay glued to shapes, freeform,
  curve and scribble tools, merge shapes (union, combine, fragment, intersect, subtract), gradient,
  picture and pattern fills, outlines with dashes and arrowheads, shadows, glow, soft edges and
  reflections.
- **Write**: in-place text editing with full font and paragraph formatting, bullets and numbering,
  columns, autofit, vertical text, fields and hyperlinks.
- **Add content**: pictures with crop and corrections, tables with styles, charts, SmartArt basics,
  audio and video (MP3, AAC, FLAC, ALAC, Ogg, Opus, WAV, AIFF; H.264, HEVC, VP9, AV1).
- **Present**: transitions (including Morph), entrance/emphasis/exit and motion-path animations,
  by-paragraph builds, full-screen slide show, presenter view, pen, rehearse timings, media playback.
- **Exchange files**: open and save .pptx presentations, open PowerPoint 97–2003 .ppt/.pot/.pps files (import only: Save asks for a new name), export PDF (slides, notes pages, handouts
  with selectable text), PNG/JPEG, an animated GIF of the deck and outlines. Unsaved work is kept by AutoRecover.
- **Automate**: 200+ commands with undo, all scriptable from the CLI, a JSON control channel and an
  MCP server for AI agents.

<table>
  <tr>
    <td width="50%"><img alt="A selected shape with the Shape Format tab" src="docs/images/shape-format.png"><br><sub>Shape Format contextual tab and selection handles</sub></td>
    <td width="50%"><img alt="The Format Shape pane editing a gradient fill" src="docs/images/format-pane.png"><br><sub>Format Shape pane: gradient type, direction and stops</sub></td>
  </tr>
  <tr>
    <td width="50%"><img alt="Slide Sorter view with transitions under each slide" src="docs/images/slide-sorter.png"><br><sub>Slide Sorter with each slide's transition</sub></td>
    <td width="50%"><img alt="Upstream DeckCraft in dark mode showing a chart slide" src="docs/images/dark-mode.png"><br><sub>Dark mode, with a native chart</sub></td>
  </tr>
</table>

<p align="center">
  <img alt="All eight slides of the Northern Lights sample deck" src="docs/images/sample-deck.png" width="900"><br>
  <sub>The built-in sample deck, rendered by <code>alt-pptx-cli render --sample --all</code></sub>
</p>

## Getting started

PDF export uses the shared `craft-pdf` writer with import features disabled. See
[`crates/pdf/README.md`](crates/pdf/README.md) for the dependency and validation requirements.

```sh
cd src-tree
cargo run --release -p alt-pptx-cli -- render --sample --all --scale 1 out/
```

On Linux, the build also needs the ALSA headers for slide-show sound: `alsa-lib-devel` on Fedora,
`libasound2-dev` on Debian and Ubuntu, `alsa-lib` on Arch. Without them it stops at `alsa-sys`.

Fonts come from [craft-fonts](https://github.com/storytold/craft-fonts): clone it next to this repo
(`../craft-fonts`) and local builds pick it up automatically; without it Alt-Pptx uses your system
fonts.

The [upstream releases](https://github.com/storytold/deckcraft/releases) distribute DeckCraft. Build Alt-Pptx from this checkout using the commands above.

### Logs

The desktop app writes its `log` records to standard error and to `logs/alt-pptx.log` in the
settings directory, beside `ui.json` and `prefs.json` (Linux `~/.config/alt-pptx/logs/`, or
`$XDG_CONFIG_HOME/alt-pptx/logs/`; macOS `~/Library/Application Support/Alt-Pptx/logs/`; Windows
`%APPDATA%\Alt-Pptx\logs\`). A start from a desktop menu or the Dock has no terminal, so this file
is what to attach to a bug report: the crash guard's panic report, a failed crash-recovery save,
Parts skipped on import and audio output problems land there. Each launch moves the
previous log to `alt-pptx.1.log` (and that one to `alt-pptx.2.log`), so the log of a run that
crashed survives the next start. The file stops growing at 16 MiB. `--version` writes no file.

| Variable | Effect |
|---|---|
| `RUST_LOG` | Log levels for standard error and the log file. Default: `info` for Alt-Pptx's own crates, `warn` for everything else. env_logger-style directives replace that, e.g. `RUST_LOG=debug`, `RUST_LOG=warn,alt_pptx_pptx=trace` or `RUST_LOG=info,wgpu_core=warn`; a directive ending in `*` covers every target starting with it (`alt-pptx*=debug`). |

The logger is `apps/alt-pptx/src/logging.rs`; the realtime audio callback does not log. The web
app logs to the browser console instead.

## Agents, CLI and MCP

Every action in Alt-Pptx is a command with a stable id, so people, scripts and AI agents use the
same verbs:

```sh
alt-pptx-cli commands format.          # list commands
alt-pptx-cli run --sample --cmd 'slide.new={"layout":"titleOnly","title":"Hello"}' --save hello.deckcraft
alt-pptx-cli mcp                       # MCP server over stdio (headless)
alt-pptx-cli mcp --connect 7990 --control-token-file PATH   # drive the running app with its token file
alt-pptx-cli mcp --automation-read-root DIR --automation-write-root DIR   # confine the headless agent to folders
```

## Roadmap

Alt-Pptx is in **alpha**. It covers **84% of the features tracked in [`docs/target-app-parity.md`](docs/target-app-parity.md) by breadth** (92% of the core
ones, measured) and is about **55% ready for real work across all tracked capabilities** (estimated).
See [ROADMAP.md](ROADMAP.md) for the stage, numbers by dimension and what's next,
[docs/target-app-parity.md](docs/target-app-parity.md) for the full assessment,
[docs/gaps.md](docs/gaps.md) for every known shortfall and
[docs/parity-checklist.md](docs/parity-checklist.md) for the feature-by-feature checklist.

## Nightly builds (not released yet)

Alt-Pptx has a separate **Alt-Pptx Nightly** channel for Launcher-managed nightly builds beside
the stable app: its own application ID, package identity, data folder, taskbar entry and window
class, so it never reads or writes stable Alt-Pptx's settings, recovery autosaves, logs, user
dictionary or single window state. The Nightly app is started only by ArtCraft Launcher
(`--launch-profile nightly-v1 --profile-root <dir> -- <files>`); the profile root is validated and
fenced against every stable data and install folder, so a Nightly window cannot fall back to
stable state. Nightly is managed by the Launcher and does not self-update.

On Linux, the plain nightly `.tar.gz` starts through the canonical shared launcher template
(`packaging/linux/nightly-launch.sh`, rendered from `craft-common-actions`'s
`scripts/nightly-launcher.sh.in`): `alt-pptx` starts `alt-pptx-bin` beside it on the nightly-v1
profile under the Nightly package identity. The distro formats keep their own launcher
(`packaging/linux/nightly-package-launch.sh`) and their own profile folder; the AppImage, the deb/rpm
package, the Flatpak and the Arch handoff all pass `--launch-profile nightly-v1 --profile-root <dir>
-- <files>` to the GUI, so an unpacked or distro-installed copy is isolated without the Launcher.

The channel's packaging lives in `packaging/nightly-common.sh`, `packaging/{linux,macos,windows}/nightly*`
and `.github/workflows/nightly*.yml`. The producer and signer workflows are registered and can be
dispatched by the reviewed release managers only; there is no schedule or automatic dispatch yet.
Read [`docs/nightly-release-preparation.md`](docs/nightly-release-preparation.md) before the first
supervised run. The channel is compiled with `ALT_PPTX_BUILD_CHANNEL=nightly-v1`, which also
selects the deeper-background icons recorded in
[`assets/app-icon/nightly-provenance.json`](assets/app-icon/nightly-provenance.json).

## Upstream DeckCraft downloads

For DeckCraft installers and package archives, see the [latest upstream release](https://github.com/storytold/deckcraft/releases/latest) or the [release history](https://github.com/storytold/deckcraft/releases).

## The Crafting Apps

Alt-Pptx is one of the **Crafting Apps**: free, open-source creative tools from the
[ArtCraft](https://getartcraft.com/) team, each written from scratch in Rust and each able to
stand on its own.

| | App | What it's for | Code | Learn more |
|:-:|---|---|---|---|
| | **PhotoCraft** | Image editing: layers, masks, type and real PSD files | [GitHub](https://github.com/storytold/photocraft) | [Website](https://getartcraft.com/apps/photocraft) |
| | **VectorCraft** | Vector illustration | [GitHub](https://github.com/storytold/vectorcraft) | [Website](https://getartcraft.com/apps/vectorcraft) |
| | **FilmCraft** | Video editing, color and sound | [GitHub](https://github.com/storytold/filmcraft) | [Website](https://getartcraft.com/apps/filmcraft) |
| | **LightCraft** | Photo library and raw development | [GitHub](https://github.com/storytold/lightcraft) | [Website](https://getartcraft.com/apps/lightcraft) |
| | **PdfCraft** | Reading, organizing and protecting PDFs | [GitHub](https://github.com/storytold/pdfcraft) | [Website](https://getartcraft.com/apps/pdfcraft) |
| | **EffectCraft** | Motion graphics and visual effects | [GitHub](https://github.com/storytold/effectcraft) | [Website](https://getartcraft.com/apps/effectcraft) |
| | **DesignCraft** | Page layout and publishing | [GitHub](https://github.com/storytold/designcraft) | [Website](https://getartcraft.com/apps/designcraft) |
| | **FigCraft** | Interface design and prototyping | [GitHub](https://github.com/storytold/figcraft) | [Website](https://getartcraft.com/apps/figcraft) |
| | **WordCraft** | Word processing and documents | [GitHub](https://github.com/storytold/wordcraft) | [Website](https://getartcraft.com/apps/wordcraft) |
| | **SoundCraft** | Audio recording and editing | [GitHub](https://github.com/storytold/soundcraft) | [Website](https://getartcraft.com/apps/soundcraft) |
| | **DeckCraft** | Presentations and slide decks | [GitHub](https://github.com/storytold/deckcraft) | [Website](https://getartcraft.com/apps/deckcraft) |
| | **CADCraft** | Computer-aided design | [GitHub](https://github.com/storytold/cadcraft) | [Website](https://getartcraft.com/apps/cadcraft) |
| | **GridCraft** | Spreadsheets and data | [GitHub](https://github.com/storytold/gridcraft) | [Website](https://getartcraft.com/apps/gridcraft) |
| | **TextureCraft** | 3D texture painting | [GitHub](https://github.com/storytold/texturecraft) | [Website](https://getartcraft.com/apps/texturecraft) |
| | **Craft Anything** | See how any software works, then build your own | [GitHub](https://github.com/storytold/craft-anything) | [Website](https://getartcraft.com/apps/craft-anything) |
| <img src="https://raw.githubusercontent.com/tangency-labs/solidcraft/main/assets/icons/app/linux/exports/hicolor/64x64/apps/io.tangencylabs.solidcraft.png" alt="" width="32" height="32"> | **SolidCraft** | Parametric 3D CAD by Tangency Labs (community app) | [GitHub](https://github.com/tangency-labs/solidcraft) | |

And [**ArtCraft**](https://getartcraft.com/) itself, our AI image and video studio for artists who want real control.

<br>

<p align="center">
  <a href="https://discord.gg/artcraft"><img alt="Join the ArtCraft community on Discord" src="https://img.shields.io/badge/Join%20us%20on%20Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" height="40"></a>
</p>

<h3 align="center">Come make things with us</h3>

<p align="center">
  Our Discord is where artists of every kind hang out: people who paint, shoot, draw, cut film,
  set type, and people still figuring out what they like to make. Share what you're working on,
  ask for help, tell us what's broken, or tell us what you wish these tools could do.
  Whatever your medium and however long you've been at it, you're welcome here.
</p>

<p align="center">
  <a href="https://discord.gg/artcraft"><b>discord.gg/artcraft</b></a> ·
  <a href="https://getartcraft.com/">getartcraft.com</a> ·
  <a href="https://getartcraft.com/apps">The Crafting Apps</a> ·
  <a href="https://getartcraft.com/apps/deckcraft">DeckCraft</a>
</p>

## License and credits

Alt-Pptx is dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
Copyright (c) 2026 ArtCraft Team and the Alt-Pptx contributors. Required notices are in [NOTICE](NOTICE).

Bundled fonts, icons, images and other assets keep their own open licenses; each one is listed
with its author, source and license in [ATTRIBUTION.md](ATTRIBUTION.md).

Alt-Pptx's themes, layouts, shape geometry, icons and sample decks are original work, drawn or
generated in code; no proprietary artwork, fonts, themes or templates are used.

The ArtCraft name, wordmark and logos in [`docs/brand/`](docs/brand/) are trademarks of the
ArtCraft Team and are not covered by this license. They may be used only unmodified, and only as
part of this repository and Alt-Pptx, under [`docs/brand/LICENSE-brand.txt`](docs/brand/LICENSE-brand.txt).
Forks and modified versions must remove them.

<p align="center">
  <sub>Based on Alt-Pptx by the <a href="https://getartcraft.com/">ArtCraft</a> team and community.</sub>
</p>
