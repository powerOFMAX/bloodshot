"""Build from locked official sources when Clang lives outside system paths.

Use only with trusted official sources. The temporary workspace compiles their
native code as local members. Run blood pkg fetch and blood check first.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
cache = Path(os.environ.get("BLOOD_PKG_CACHE", Path.home()/".cache/blood/v1/pkgs"))
lock = (root/"package.lock").read_text()
deps = re.findall(r'name: "([a-z_.]+)"[^}]+hash: "blake3:([a-f0-9]{64})"', lock)
assert len(deps) == 13 and lock.count('commit: "c3b7430d145ebedb7248e0b92a86780d14c8c211"') == 13
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    (work/"app").mkdir()
    for name, digest in deps:
        shutil.copytree(cache/digest, work/name)
    members = [name for name, _ in deps] + ["app"]
    (work/"workspace.blood").write_text('Workspace { toolchain: "0.0.28", members: '+json.dumps(members)+' }')
    for file in root.glob("*.blood"):
        if file.name == "package.blood":
            data = file.read_text().replace(' toolchain: "0.0.28"', '')
            data = data.replace('source: .Blood', 'source: .Workspace')
            data = data.replace(', allow_callbacks: ["blood_ui_live_relayout_cb"]','')
            (work/"app"/file.name).write_text(data)
        else:
            shutil.copy(file, work/"app")
    subprocess.run(["blood","build","--release","bloodshot.main","-o",str(root/"BloodShot")],cwd=work,check=True)
