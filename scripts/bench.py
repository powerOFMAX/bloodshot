#!/usr/bin/env python3
"""Build a headless release harness, then time each resolution in its own process."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    (work / "package.blood").write_text("""Package {
    name: "bloodshot"
    entry: "bloodshot.main"
    toolchain: "0.0.28"
    caps: [.Fs, .Stdio, .Env, .Clock]
    deps: [Dep { name: "image", source: .Blood }]
}
""")
    for filename in ("io.blood", "model.blood", "atlas.blood", "render.blood"):
        shutil.copy(root / filename, work)
    shutil.copy(root / "scripts/bench.blood.in", work / "bench.blood")
    shutil.copy(root / "examples/terminal.png", work)
    # Preserve the exact image revision while excluding native UI FFI grants.
    lock = (root / "package.lock").read_text()
    image = lock.split('name: "image"', 1)[1].split("}", 1)[0]
    (work / "package.lock").write_text('Lock { deps: [LockedDep { name: "image"' + image + "} ] }\n")
    subprocess.run(["blood", "build", "--release", "-o", "measure"], check=True, cwd=work)
    print("Harness size (bytes)", (work / "measure").stat().st_size)
    subprocess.run(["./measure", "prepare"], check=True, cwd=work)
    print("width,height,load_ms,edit_ms,png_ms,jpeg_ms,peak_MiB")
    for name in ("terminal.png", "4k.png", "5k.png"):
        for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1):
            with (work / "sample").open("w+") as stream:
                proc = subprocess.Popen(["./measure", name], cwd=work, stdout=stream)
                _, status, usage = os.wait4(proc.pid, 0)
                proc.returncode = os.waitstatus_to_exitcode(status)
                if proc.returncode:
                    raise SystemExit(f"Benchmark failed ({proc.returncode})")
                stream.seek(0)
                w, h, *times = map(int, stream.read().strip().split(","))
                peak = usage.ru_maxrss / (1024**2 if sys.platform == "darwin" else 1024)
                print(w, h, *(round(t / 1e6, 2) for t in times), round(peak, 1),
                      sep=",", flush=True)
