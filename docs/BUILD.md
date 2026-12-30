# Reproducing the Linux build

The reference build used x86-64 Linux, Blood 0.0.28, Debian Clang 19.1.7, XCB, FreeType, HarfBuzz, Fontconfig, xkbcommon, wgpu-native 29.0.1.1 and Mesa lavapipe. Install Zenity for the optional Linux dialog fallback. A working Vulkan device or software ICD is required. Missing graphics headers can leave the official UI host with a stub backend.

Linux compiler archive SHA-256 is `6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b`. Install from the [release](https://github.com/anomalyco/blood/releases/tag/v0.0.28) and keep the standard store next to the executable. Install wgpu-native headers and library on the compiler's include and link paths. Check the [official Linux backend](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/ui/linux) for native dependencies.

The project normally uses `blood build --release -o BloodShot`. With a custom Clang wrapper in this environment, Blood refused to link fetched ui.desktop because a compiler header under /tmp was outside its package root. The release was built from the same 13 locked official source directories via a temporary local workspace. The helper treats those sources as trusted local code. Use a clean, verified package cache. Set BLOOD_PKG_CACHE to the directory containing the locked hash directories if using a nondefault cache.

```sh
blood pkg fetch
blood check
blood test
blood lint
python3 scripts/workspace.py
./BloodShot examples/demo.shot --headless-render docs/editor.png --frames 8
```
