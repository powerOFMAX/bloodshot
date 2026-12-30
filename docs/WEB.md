# Browser feasibility with Blood 0.0.28

Blood supports wasm32 builds. The [ui.web host](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/ui/web) can move a scene snapshot and input events between WebAssembly and the browser. The stock renderer does not yet draw the editor's uploaded RGBA images.

- [Surface.copy_images](https://github.com/anomalyco/blood/blob/v0.0.28/pkg/ui/web/surface.blood#L993) copies [ImageInst](https://github.com/anomalyco/blood/blob/v0.0.28/pkg/ui/gpu/abi.blood#L310) records with geometry, clipping, UVs, tint, an image ID and flags. Pixel buffers are separate.
- [window.js](https://github.com/anomalyco/blood/blob/v0.0.28/pkg/ui/web/js/window.js#L310) exposes these records as `images` and `imageCount`. [render.js](https://github.com/anomalyco/blood/blob/v0.0.28/pkg/ui/web/js/render.js) draws quads and labels without consuming this plane. A native image handle has no browser texture behind it.

A static port needs a browser-side texture upload contract for the Blood-rendered pixels and support for image composition in the host. It also needs a wasm entry point that omits desktop services and connects file input and Blob downloads to the existing Blood codecs. Validate it against the native pixel fixtures before distributing. This repository ships no web build.
