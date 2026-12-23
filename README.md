<p align="center">
  <a href="https://norite.studio/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/brand/norite-lockup-dark.svg">
      <img alt="Norite" src="docs/brand/norite-lockup-light.svg" width="200">
    </picture>
  </a>
</p>


<p align="center">
  <img src="assets/app-icon/hicolor/256x256/apps/studio.norite.stibnitevector.png" width="128" height="128" alt="StibniteVector icon: lead-gray badge with a Bone path glyph">
</p>

<h1 align="center">StibniteVector</h1>

<p align="center">
  <b>Vector illustration, part of the Norite Suite.</b>
</p>

<p align="center">
  A vector illustration app in the Norite Suite. It runs natively on
  macOS, Windows, Linux and FreeBSD, and in the browser via WebAssembly. Built by the Norite team.
</p>

<p align="center">
  <img alt="Status: in active development" src="https://img.shields.io/badge/status-in%20active%20development-4B4F58?style=flat-square">
  <img alt="Written in pure Rust" src="https://img.shields.io/badge/pure-Rust-b83a24?style=flat-square&logo=rust&logoColor=white">
  <img alt="Runs on macOS, Windows, Linux, FreeBSD and the web" src="https://img.shields.io/badge/runs%20on-macOS%20%C2%B7%20Windows%20%C2%B7%20Linux%20%C2%B7%20FreeBSD%20%C2%B7%20Web-555555?style=flat-square">
  <img alt="MCP server for agents" src="https://img.shields.io/badge/agents-MCP%20server-555555?style=flat-square">
  <img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-555555?style=flat-square">
  <br>
</p>


<p align="center">
  <a href="https://norite.studio/stibnitevector"><b>StibniteVector on norite.studio</b></a> ·
  <a href="https://norite.studio/">Norite</a>
</p>

<br>

<p align="center">
  <br><sub><b>Neon Drive</b>: a Pathfinder-cut sun, live Outer Glow on the type and grid, and clipping masks · <code>examples/neon-drive.vectorcraft</code></sub>
</p>

> [!NOTE]
> StibniteVector is part of the **Norite Suite**. The app, documentation, and downloads live at
> [norite.studio/stibnitevector](https://norite.studio/stibnitevector).

<p align="center">
  <a href="#a-look-around">A look around</a> ·
  <a href="#made-in-stibnitevector">Made in StibniteVector</a> ·
  <a href="#why-stibnitevector">Why StibniteVector</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#status">Status</a> ·
  <a href="#downloads">Downloads</a> ·
  <a href="#the-norite-suite">The Norite Suite</a> ·
  <a href="#license-and-credits">License</a>
</p>

## A look around

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><sub><b>Live Blends and Layers</b>: editable key paths, smooth colour, every object a row</sub></p>
</td>
<td width="50%" valign="top">
  <p align="center"><sub><b>Pen and Direct Selection</b>: real Bézier anchors and handles, plus a contextual task bar</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><sub><b>3D Revolve</b>: smooth vector shading, caps and a rotation gizmo · <code>examples/still-life.vectorcraft</code></sub></p>
</td>
<td width="50%" valign="top">
  <p align="center"><sub><b>Dimension tool</b>: lengths, angles and radii that follow the art they measure · <code>examples/bracket-drawing.vectorcraft</code></sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><sub><b>Perspective Grid</b>: art attached to its planes stays editable in perspective · <code>examples/perspective-city.vectorcraft</code></sub></p>
</td>
<td width="50%" valign="top">
  <p align="center"><sub><b>Multiple artboards, light theme</b>: Pathfinder · Gradient Mesh · live radial Repeat · Envelope Distort · <code>examples/feature-sheet.vectorcraft</code></sub></p>
</td>
</tr>
</table>

## Made in StibniteVector

Every piece below was built entirely through StibniteVector's command API, the same one the MCP server
exposes to agents, and exported by StibniteVector's own renderer. The source files are in
[`examples/`](examples).

<table>
<tr>
<td width="50%" valign="top">
  <img src="docs/images/art-neon-drive.png" alt="Neon Drive synthwave poster: a striped orange sun setting between purple mountains over a glowing pink grid" width="100%">
  <p align="center"><sub><b>Neon Drive</b>: synthwave poster with glowing type and grid</sub></p>
</td>
<td width="50%" valign="top">
  <img src="docs/images/dusk-poster.png" alt="Dusk poster: a gradient sky with stars and birds, a glowing sun behind layered purple mountains and pine trees" width="100%">
  <p align="center"><sub><b>Dusk</b>: gradient sky, glowing sun, layered mountains</sub></p>
</td>
</tr>
<tr>
<td colspan="2" valign="top">
  <img src="docs/images/art-ribbons.png" alt="Live Blends: three wide ribbons blending yellow to pink and teal to purple, crossing over a dark background" width="100%">
  <p align="center"><sub><b>Live Blends</b>: 70 steps, smooth colour, editable spines</sub></p>
</td>
</tr>
<tr>
<td colspan="2" valign="top">
  <img src="docs/images/art-still-life.png" alt="Still life: a teal vase, a coral bowl, a white sphere and a mustard bottle on a warm table, all made with 3D Revolve" width="100%">
  <p align="center"><sub><b>Still Life</b>: four revolved profiles with smooth vector shading</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <img src="docs/images/art-repeat.png" alt="Radial Repeat mandala: teal petals around a coral center, ringed by yellow dots" width="100%">
  <p align="center"><sub><b>Radial Repeat</b>: a live mandala</sub></p>
</td>
<td width="50%" valign="top">
  <img src="docs/images/art-envelope.png" alt="Envelope Distort: rainbow stripes and the word WARP bent into a waving flag" width="100%">
  <p align="center"><sub><b>Envelope Distort</b>: striped type warped into a flag</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <img src="docs/images/art-mesh.png" alt="Gradient Mesh: three softly shaded purple, pink and cyan spheres on a dark background" width="100%">
  <p align="center"><sub><b>Gradient Mesh</b>: shaded spheres</sub></p>
</td>
<td width="50%" valign="top">
  <img src="docs/images/art-pathfinder.png" alt="Pathfinder: a purple gradient crescent moon and three orange stars on a peach background" width="100%">
  <p align="center"><sub><b>Pathfinder</b>: a crescent and stars from exact booleans</sub></p>
</td>
</tr>
</table>

## Why StibniteVector

- **Familiar.** A familiar layout, tools, menus, panels and shortcuts: the Pen, Direct Selection,
  Pathfinder, Smart Guides, Appearance, Swatches, Layers and more. You already know how to use it.
- **Fast.** Multithreaded SIMD rendering off the UI thread. 20,000 shapes render in about 27 ms at
  full retina resolution while the interface stays at 120 fps.
- **Robust.** Exact curve booleans (no "cannot perform operation"), unlimited undo via structural
  sharing, and property-tested file round trips.
- **Open.** A documented native format (`.vectorcraft`, JSON), first-class SVG, PDF (and
  PDF-compatible `.ai`) import and export, PNG/JPEG/WebP export, Export for Screens, and SVGZ,
  templates, GIF, TIFF and BMP on open.
- **Agent-native.** Every menu item, tool gesture, panel and dialog can be driven over a JSON
  control channel and an **MCP server**, so Claude and other agents can draw, edit and export the
  way a person does.
- **Everywhere.** One codebase for the desktop apps and the same UI in the browser.

## Quick start

For posters and sewing patterns, see [Print a large poster across multiple pages](docs/print-tiling.md).

```sh
git clone https://github.com/Tera-Tech-Group/stibnitevector
cd stibnitevector

cargo run --release -p vectorcraft                          # desktop app
cargo run --release -p vectorcraft -- examples/dusk-poster.vectorcraft
cargo run --release -p vectorcraft -- --control 7979        # + JSON control channel
cargo run --release -p vectorcraft-cli -- mcp               # MCP server (stdio)
cargo run --release -p vectorcraft-cli -- run --in examples/ribbons.vectorcraft --export out.pdf   # headless batch
cargo run --release -p vectorcraft-cli -- bench examples/neon-drive.vectorcraft                   # render timing
cargo xtask bundle                                        # dist/StibniteVector.app (macOS)
cd apps/vectorcraft-web && trunk build --release            # web build → dist/web
cargo xtask ci                                            # fmt, clippy, tests, layering, wasm, vendor names
```

For text and custom letter shapes, see [Typography and Custom Lettering](docs/typography-lettering.md).

Japanese fonts come from [storytold/craft-fonts](https://github.com/storytold/craft-fonts), an optional
build input (releases always use it): `CRAFT_FONTS_DIR="$PWD/../craft-fonts" cargo run --release -p vectorcraft` (an absolute path).
Without it, Japanese text uses the installed system fonts. See [`docs/development.md`](docs/development.md#fonts-craft-fonts-optional-build-input).

On machines with two graphics processors, StibniteVector renders on the power-saving (integrated) one by default on
Windows and macOS, and on the one the desktop runs on under Linux. To choose, use **Preferences › Performance ›
Graphics Processor** and restart. If a graphics processor can't show the window, StibniteVector starts again on the
next one. To pick one when starting the app, set `WGPU_POWER_PREF=high` (or `low`), or `WGPU_ADAPTER_NAME` to part of
its name, such as `WGPU_ADAPTER_NAME=nvidia` (see [`docs/development.md`](docs/development.md#desktop-graphics-processor)).

On native Wayland, winit 0.30 does not deliver dropped files. To open an SVG, use File › Open;
to place artwork in the current document, copy and paste the file in a file manager. For file
drag-and-drop, set **Preferences › User Interface › Linux Display Server** to **X11 (XWayland)** and restart, or start
the app with `WAYLAND_DISPLAY= stibnitevector`: the window then opens through XWayland, where drops work
(see [`docs/development.md`](docs/development.md#linux-wayland-and-x11)).

On Linux with Wayland, under KDE Plasma 6.3 or later and under GNOME, StibniteVector can't get a drawing tablet's pen
input on native Wayland yet (#491, #2028). When a pen is attached as StibniteVector starts, the window opens through
XWayland, where the pen works as a mouse and the app reads its pressure (#4967; `STIBNITEVECTOR_NATIVE_WAYLAND=1` keeps
Wayland). For a pen attached later, set the same preference to **X11 (XWayland)** and restart, or start the app with
`WAYLAND_DISPLAY= stibnitevector` (see [`docs/development.md`](docs/development.md#linux-wayland-and-x11)).

### Use it from Claude Code and other agents

The MCP client starts `stibnitevector-cli` itself; register it by its absolute path
(`VECTORCRAFT_EMBED_FONTS=1 cargo install --path apps/vectorcraft-cli --locked` from the repository root puts it in
Cargo's `bin` folder with its fonts compiled in, and release packages ship it beside the app). In PowerShell, run
`$env:VECTORCRAFT_EMBED_FONTS = '1'`, then `cargo install --path apps/vectorcraft-cli --locked`, then
`Remove-Item Env:VECTORCRAFT_EMBED_FONTS` (see [`docs/mcp.md`](docs/mcp.md#from-a-checkout)).

To let the agent work in the open StibniteVector window, turn on agents in *Edit › Preferences › AI Integrations*
(*Let AI agents use this window* and Allow Agent Control on) and register plain `mcp`:

```sh
claude mcp add stibnitevector -- /absolute/path/to/stibnitevector-cli mcp
```

To run without a window and keep the agent to one project's files, give both folders, as existing absolute
paths:

```sh
claude mcp add stibnitevector-headless -- /absolute/path/to/stibnitevector-cli mcp --automation-read-root /work/project --automation-write-root /work/project/out
```

The details are in [`docs/mcp.md`](docs/mcp.md) and [`docs/control-protocol.md`](docs/control-protocol.md).

## Status

StibniteVector is under active development. [**ROADMAP.md**](ROADMAP.md) has the stage, the numbers by dimension
and what's next; [`docs/target-app-parity.md`](docs/target-app-parity.md) the full parity assessment and
[`docs/gaps.md`](docs/gaps.md) the ranked list of what's missing.

**Where we are (2026-11-30): alpha.** About 96% of core menu items, tools, effects and formats exist
(99.9% of menu items do something), feature depth is ~79%, and we estimate ~65% ready for real work for a mainstream illustrator (~67% across all tracked features): everyday
vector illustration is close to usable: drawing and path tools,
Pathfinder and Shape Builder, paint, gradients, appearance and transparency, type with styles, threading and Hebrew/Arabic bidirectional layout, and
files (SVG, PDF and PDF-compatible `.ai` with PDF/X, legacy version 7 `.ai` keeping layers, groups and type, EPS, DXF, EMF/WMF, raster formats, PSD out, PSD/PSB opened with their layers and placed as their merged image, JPEG XL in, Print, Package).
Affinity documents (`.af` from Affinity 3, `.afdesign`, `.afpub` and, by their content, `.afphoto` from Affinity 1 and 2) open
and place natively: layers, groups, artboards and pages, curves and shapes, fills, gradients and strokes, clipping
and masks, text with each paragraph's indents, spacing and leading, tables (as text frames and lines), master
pages, shadows, glows, outlines and overlays, embedded Affinity documents and images, with what didn't come in
(adjustments, blurs, bevels, brushes…) listed in the import warning; a file whose native data can't be read opens as its embedded preview, saying why. StibniteVector
doesn't write Affinity files. Current `.af` validation includes 33 pinned files, native save/reload
and every-board SVG/PDF/PSD export, with fixes for Affinity 3 artboards, source-backed JPEGs and text runs.
[Scope and limits](crates/affinity/README.md); [source audit and remaining gaps](docs/affinity-validation.md).
The interface
is available in languages such as English, German, Japanese, Korean, Vietnamese, Traditional and Simplified Chinese, Spanish, French, Hungarian, Italian, Polish, Brazilian Portuguese, Russian, Swedish, Ukrainian, Finnish, Bulgarian, Greek, Czech, Georgian and Catalan;
[localization-parity.md](docs/localization-parity.md) has the details.
The scores are self-assessed from our code against public documentation;
[target-app-parity.md](docs/target-app-parity.md#how-this-was-measured-2026-10-10) explains how far to trust them.

All 57 approximated Photoshop-style raster filters are available. The Effect Gallery includes filter thumbnails and an in-dialog preview.

**What's missing:**
- reliable exchange of .ai files (layer structure in real files; the editing copy a save writes keeps live effects only on paths, compound paths and groups that qualify (at most a fill and a stroke, a non-zero fill rule when filled, no large canvas) and whose appearance and effects the art-style writer supports (see [docs/file-format-parity.md](docs/file-format-parity.md)), leaves out other objects' effects other than geometry effects, and writes live objects as their art);
- an interaction-fidelity pass covering every tool's modifiers and small behaviours;
- the rest of 3D and Materials (Adobe Substance materials, adding or deleting materials, shadows from lights after the first, ray-traced rendering, Turntable; the base material's Roughness and Metallic are built; see [docs/three-d.md](docs/three-d.md));
- CJK composition for vertical type (vertical type itself has initial support, with a Japanese interface);
- scripting, and the rest of Variables (image and graph kinds, dataset import);
- generative AI features.

**Where we're going:** next is the interaction-fidelity pass, `.ai` files from real users and start-up stability,
alongside the raster-effects package; then type, recent additions and 3D. The ranked list is in
[`docs/gaps.md`](docs/gaps.md).

**Workspace:** `crates/{geom, color, doc, pathops, text, effects, three-d, trace, brush, render, svg, pdf, eps, cad, metafile, format, tools, engine, ui-egui, mcp, testkit}`
and `apps/{stibnitevector, stibnitevector-cli, vectorcraft-web}`. The egui frontend is its own crate, so
the UI can be swapped without touching the engine.

Agent and contributor rules are the shared rules in
[`AGENTS.md`](AGENTS.md), which also lists the checks for the crates you change; [`docs/development.md`](docs/development.md#robustness-stibnitevector-never-crashes)
explains how StibniteVector avoids crashing, and [`docs/releasing.md`](docs/releasing.md) how releases are built,
signed and published. Every bundled asset is listed with its licence in [`ASSETS.md`](ASSETS.md).

## Downloads

**New to StibniteVector?** Download it from the [StibniteVector page on norite.studio](https://norite.studio/stibnitevector). That's the easiest way to install it.

**Want a specific build or format?** On GitHub, the [latest release](https://github.com/Tera-Tech-Group/stibnitevector/releases/latest) has every build listed below, and [all releases](https://github.com/Tera-Tech-Group/stibnitevector/releases) has earlier versions and their notes. `<ver>` in the file names is the version number, and `SHA256SUMS.txt` lists a checksum for every file.

**With [Homebrew](https://brew.sh)** on macOS or Linux, which keeps them current with `brew upgrade`:

```sh
brew install --cask stibnitevector    # the app
brew install stibnitevector-cli       # the command-line tool
```

### Windows

| Build | Installer | Portable |
|---|---|---|
| x64 (64-bit Intel/AMD) | `stibnitevector-<ver>-windows-x64.msi` | `stibnitevector-<ver>-windows-x64-portable.zip` |
| arm64 (Snapdragon and other ARM PCs) | `stibnitevector-<ver>-windows-arm64.msi` | `stibnitevector-<ver>-windows-arm64-portable.zip` |

For 32-bit Windows, [StibniteVector v0.22.0](https://github.com/Tera-Tech-Group/stibnitevector/releases/tag/v0.22.0)
was the last release with both an x86 MSI and portable ZIP.

Installers and executables are code-signed.

The installer registers a thumbnail handler, so Explorer shows a preview of `.vectorcraft`,
`.drawcraft` and `.vctemplate` files. In the portable folder, run
`regsvr32 vectorcraft_thumbnail_handler.dll` to register it for your account (no administrator
rights needed) and `regsvr32 /u vectorcraft_thumbnail_handler.dll` to remove it. Both use the same
registration, so register the portable copy only when the installer's copy is not installed.

### macOS

| Build | File | Notes |
|---|---|---|
| App, universal (Apple silicon + Intel) | `stibnitevector-<ver>-macos-universal.dmg` | Signed and notarized |
| Command-line tool, universal | `stibnitevector-cli-<ver>-macos-universal.zip` | Signed and notarized |

### Linux

| Format | x86_64 | aarch64 (ARM64) | Notes |
|---|---|---|---|
| AppImage | `stibnitevector-<ver>-linux-x86_64.AppImage` | `stibnitevector-<ver>-linux-aarch64.AppImage` | Runs anywhere; updates itself with [AppImageUpdate](https://github.com/AppImageCommunity/AppImageUpdate) (`.zsync` files) |
| Flatpak | `stibnitevector-<ver>-linux-x86_64.flatpak` | `stibnitevector-<ver>-linux-aarch64.flatpak` | Sandboxed; `flatpak install --user <file>` |
| Debian/Ubuntu | `stibnitevector-<ver>-linux-x86_64.deb` | `stibnitevector-<ver>-linux-aarch64.deb` | |
| Fedora/RHEL/openSUSE | `stibnitevector-<ver>-linux-x86_64.rpm` | `stibnitevector-<ver>-linux-aarch64.rpm` | |
| Arch Linux | `stibnitevector-<ver>-linux-x86_64.pkg.tar.zst` | `stibnitevector-<ver>-linux-aarch64.pkg.tar.zst` | |
| Tarball | `stibnitevector-<ver>-linux-x86_64.tar.gz` | `stibnitevector-<ver>-linux-aarch64.tar.gz` | Unpack anywhere |

The AppImage also holds the command-line tool. Start it with a leading `--cli`, for example
`./stibnitevector-<ver>-linux-x86_64.AppImage --cli --help`. For an MCP client, register the AppImage's
absolute path followed by `--cli` and the `mcp` arguments from
[Use it from Claude Code and other agents](#use-it-from-claude-code-and-other-agents). A symlink to the
AppImage named `stibnitevector-cli` starts the command-line tool too.

RISC-V (riscv64) packages are `stibnitevector-<ver>-linux-riscv64.deb`,
`stibnitevector-<ver>-linux-riscv64.rpm`, and `stibnitevector-<ver>-linux-riscv64.tar.gz`.

### FreeBSD

Prebuilt FreeBSD release archives target FreeBSD 15.1 or newer; FreeBSD 14.x is not supported by these builds.

| Build | File |
|---|---|
| x86_64 | `stibnitevector-<ver>-freebsd-x86_64.tar.gz` |
| aarch64 (ARM64) | `stibnitevector-<ver>-freebsd-aarch64.tar.gz` |

### Web (WebAssembly)

| Build | File | Notes |
|---|---|---|
| Static site | `vectorcraft-web-<ver>.zip` | Runs in a browser with WebAssembly SIMD (Chrome/Edge 91, Firefox 89, Safari 16.4 or newer), see `packaging/web/README.md`; host it on any static server |

## The Norite Suite

StibniteVector is the vector illustration app in the [Norite Suite](https://norite.studio/).
It is based on VectorCraft (MIT OR Apache-2.0). Norite does not read or migrate a VectorCraft profile.

| Product | What it's for |
|---|---|
| [BrucitePDF](https://norite.studio/brucitepdf) | PDF editor |
| [WulfeniteCAD](https://norite.studio/wulfenitecad) | 2D CAD |
| [BorniteUI](https://norite.studio/borniteui) | Interface design |
| [LimonitePaint](https://norite.studio/limonitepaint) | Raster and painting |
| [BrookitePhoto](https://norite.studio/brookitephoto) | Photo library and RAW |
| [Cryolite3D](https://norite.studio/cryolite3d) | Parametric 3D CAD |
| [StibniteVector](https://norite.studio/stibnitevector) | Vector illustration |


## License and credits

StibniteVector is dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
Copyright (c) Norite. Required notices are in [NOTICE](NOTICE), [LICENSE-MIT](LICENSE-MIT), [LICENSE-APACHE](LICENSE-APACHE), and [ASSETS.md](ASSETS.md).

Bundled fonts, icons, images and other assets keep their own open licenses; each one is listed
with its author, source and license in [ASSETS.md](ASSETS.md). Release builds also embed the
fonts of [craft-fonts](https://github.com/storytold/craft-fonts/blob/main/ATTRIBUTION.md) (Japanese,
Simplified Chinese and Arabic faces; SIL Open Font License 1.1).

The app icon (the Norite lead-gray badge (`#4B4F58`) and Bone glyph) is the owner's original artwork; its
palette and files are in [`assets/app-icon/`](assets/app-icon/README.md).

The Norite name, wordmark and logos in [`docs/brand/`](docs/brand/) are trademarks of the
Norite Team and are not covered by this license. They may be used only unmodified, and only as
part of this repository and StibniteVector, under [`docs/brand/LICENSE-brand.txt`](docs/brand/LICENSE-brand.txt).
Forks and modified versions must remove them.

<p align="center">
  <a href="https://norite.studio/"><img alt="Norite" src="docs/brand/norite-mark-light.svg" width="28"></a><br>
  <sub>Made by the <a href="https://norite.studio/">Norite</a> team and community.</sub>
</p>
