# BloodShot

**Take a shot. Make it bloody beautiful.**

A local screenshot editor written in Blood. Open a screenshot, point to a change, cover private details and export a framed PNG or JPEG. No sign-in, telemetry or network access at runtime.

![BloodShot editing the included project with a redaction and arrow](docs/editor.png)

Actual Linux release build rendering [demo.shot](examples/demo.shot) at 2× via Blood UI and software Vulkan. The example uses fictional data. [Original](examples/terminal.png) · [Example export](examples/redacted.png) · [Benchmarks](docs/BENCHMARKS.md)

**Developer preview.** BloodShot has launched successfully on macOS with Blood 0.0.28. Capture, clipboard integration, global shortcuts and the revised title bar still need [macOS validation](docs/MACOS.md). The automated tests and benchmarks ran on x86-64 Linux. This release includes source code only.

## Quick start

With [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) on your PATH, run these commands from the project directory.

```sh
blood pkg fetch
blood run
```

To explore the editor with an editable example, run `blood run -- examples/demo.shot`.

## Build on Apple Silicon

Install Xcode Command Line Tools with `xcode-select --install` if needed. Use a recent Clang with C23 and Objective-C ARC support. Run from the repository root in a fresh shell. Install Blood into a temporary directory for this session.

```sh
sdk=$(mktemp -d)
curl -fLsS https://github.com/anomalyco/blood/releases/download/v0.0.28/blood-0.0.28-macos-arm64.tar.gz -o "$sdk/blood.tar.gz"
echo "67037f4b13d6e8eacfd9f320dac2a02f9f6fe393263bed06d02ba281db2d9ee1  $sdk/blood.tar.gz" | shasum -a 256 -c - && tar xzf "$sdk/blood.tar.gz" -C "$sdk"
export PATH="$sdk:$PATH"
blood --version
blood pkg fetch
blood check
blood test
blood lint
blood build --release -o BloodShot
./BloodShot examples/demo.shot
```

Launch without arguments for the file picker screen or pass a PNG, JPEG or project path. The compiler and official dependency revisions are pinned in `package.blood` and `package.lock`. See [Linux and nonstandard toolchains](docs/BUILD.md) for the tested workspace build. The macOS CI workflow runs the native checks on pushes and pull requests.

## Edit

- Choose a tool and drag across the image. **Text** fits the annotation field into the dragged box. Change the field while a text annotation is selected. **Size** adjusts strokes, blur radius and pixel blocks.
- **Select** picks the topmost bounding box and lets you drag it. Choose **Resize** and drag to the new endpoint. **Delete** removes the selection. Undo and redo retain up to 64 changes.
- **Crop** takes a dragged region. Type a content width and click **Apply** to preserve aspect ratio. The 1200 and 1600 presets include padding. Use **Pan** after zooming in. Click **Fit** to reset the view.
- **Auto frame** adds padding, corners and a shadow. Add the window title bar separately. **Ember** and **Dusk** set gradients. **Solid** uses the selected swatch. Select a drawing tool to clear the current selection before changing only the background.
- Save a private editable project with a lowercase `.shot` suffix. Reopen with **Open**. Use **Export PNG**, **JPEG** or **Copy** to share a flat image.
- On macOS, **Screen** captures the main display. **Region** and **Window** invoke interactive selection. macOS controls permission prompts. Escape cancels the system picker.

| macOS shortcut | Action |
| --- | --- |
| ⌘O / ⌘V | Open / paste |
| ⌘S / ⌘E / ⌘C | Save project / export PNG / copy PNG |
| ⌘Z / ⇧⌘Z | Undo / redo |
| ⌘0 / Escape | Fit / select |
| Delete | Remove selected mark |
| ⌥⇧⌘S | Global region capture while running, if registration succeeded |

## Privacy

**Use Redact for secrets. Blur and Pixelate are visual effects.** Cover the entire secret, including edges, and inspect the exported file. Redactions replace pixels before filtering and are reapplied after scaling. PNG and JPEG are encoded from the flattened raster. The export path does not copy source metadata, thumbnails, undo history or selection guides. Tests change a hidden secret and compare both encoded files byte for byte.

**Projects contain the unredacted original.** Keep them private. Source files remain unchanged unless you explicitly overwrite them. An export cannot remove earlier copies, backups or clipboard history.

## Contribute

Read [design decisions](DECISIONS.md), [known limitations](KNOWN_LIMITATIONS.md), [progress](PROGRESS.md), [release notes](RELEASE_NOTES.md) and [browser feasibility](docs/WEB.md). Run the checks above and `python3 scripts/bench.py 5` for render changes. BloodShot is [MIT licensed](LICENSE). The embedded DejaVu Sans Mono glyphs retain their [font license](FONT-LICENSE).
