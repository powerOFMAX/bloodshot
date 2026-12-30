# Editing and export benchmarks

Run `python3 scripts/bench.py 5` from the checkout after fetching project dependencies. Use Python 3.9+ on Linux or macOS with Blood 0.0.28 and Clang on PATH. The optional argument controls repetitions per size and defaults to one. The script creates and removes a temporary release build of the editor core using the locked image package.

The [fixture](../examples/terminal.png) is an original synthetic terminal screen with a fictional address. A separate process prepares 4K and 5K PNG inputs by scaling the fixture. Each sample starts a new process and uses Blood's monotonic clock to time these operations in order.

1. Read and decode a PNG.
2. Render an arrow and opaque redaction, a 48 px gradient border, rounded corners and shadow. [View the actual 1080p input's exported PNG](../examples/redacted.png).
3. Encode and atomically save a PNG.
4. Flatten, encode and atomically save a quality 94 JPEG.

Peak resident memory covers the whole sample using `wait4`. Preparation, compiler, UI, display and startup time are excluded from stage timings. Input files are cache-warm and export timings do not guarantee durable storage. Highly compressible terminal screens are a different workload from photographs.

## Linux observations

Medians of five runs per size on shared x86-64 Linux, AMD EPYC 9V74, Clang 19.1.7 and Blood 0.0.28 release mode. The **headless benchmark executable** measured 1,496,648 bytes. The app measurement below includes presentation. Apple Silicon performance is unknown.

| Input | Load ms | Render ms | PNG ms | JPEG ms | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| 1920 × 1080 | 5.75 | 15.86 | 19.48 | 8.41 | 26.9 |
| 3840 × 2160 | 19.06 | 48.11 | 64.79 | 30.27 | 99.4 |
| 5120 × 2880 | 32.84 | 183.75 | 111.95 | 66.07 | 174.1 |

Timing varied during concurrent builds, especially 5K rendering (68.74–291.89 ms). Use local measurements for performance decisions.

## Native app smoke measurement

The Linux release executable was 3,166,256 bytes excluding shared libraries. One offscreen run each on Mesa software Vulkan at 1240 × 800 logical points and 2× scale peaked at 228,920 KiB RSS for terminal.png and 232,880 KiB for demo.shot. These include startup, graphics libraries, the framebuffer and PNG readback. They do not predict Apple Silicon memory use. Run after the [Linux setup](BUILD.md).

```sh
python3 - <<'PY'
import os
print(os.stat("BloodShot").st_size)
for path in ("examples/terminal.png", "examples/demo.shot"):
    args = ["./BloodShot", path, "--headless-render", "/tmp/bloodshot-preview.png", "--frames", "8"]
    pid = os.spawnv(os.P_NOWAIT, args[0], args)
    _, code, usage = os.wait4(pid, 0)
    assert code == 0
    print(path, usage.ru_maxrss)
PY
```
