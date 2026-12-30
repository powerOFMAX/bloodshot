# Design decisions

Keep source pixels immutable. History retains up to 64 edit snapshots and clears redo after branching. Marks use source coordinates. Crop, image size and frame dimensions are independent. Project v1 stores a magic line, a single JSON edit descriptor and a lossless PNG. It contains the private original. Exports must start from a newly rendered raster and never append project or input metadata.

## Native stack

Blood 0.0.28 and the official libraries at c3b7430d145ebedb7248e0b92a86780d14c8c211 provide image, ui, ui.app and ui.desktop. Reviewed the [official skill](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md), [UI](https://github.com/anomalyco/blood/blob/dev/docs/guide/ui.md) and [FFI](https://github.com/anomalyco/blood/blob/dev/docs/guide/ffi.md) guides and compared against the pinned source. The UI runner gives access to a native window and GPU image replacement. Small Blood canvas strokes supply the toolbar icons. This avoids an SVG asset pipeline. The UI host handles system typography. A bundled DejaVu Sans Mono atlas makes exported text repeatable across machines without depending on installed fonts.

Blood's official native host supplies its own C and Objective-C adapters for file panels, clipboard, hotkeys and GPU presentation. BloodShot adds no custom C or Objective-C. It invokes Apple's screencapture with a fixed argument list after an explicit command. See [macOS](docs/MACOS.md) and [WebAssembly](docs/WEB.md).

## Rendering

Editor gestures use logical points relative to the presented image. The viewport converts through zoom, pan, padding, title bar, resampling and crop. Feedback is painted into a separate preview. On release the CPU rasterizer composites onto a cropped copy, resizes with the image library, and decorates it. A nearest-neighbor fallback covers resize plans rejected by the library. Rounded clipping and shadow use distances to the window outline. Rendering and encoding are synchronous. Export starts from a fresh opaque buffer.
