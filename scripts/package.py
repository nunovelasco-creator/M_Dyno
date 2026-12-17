#!/usr/bin/env python3
"""Verify the SDK-free M_Dyno archive and generate catalog metadata."""
import hashlib, json, os, shutil, sys, tarfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
up = Path(sys.argv[1]).resolve()
spec = json.loads((root / "apps/dyno/app.json").read_text())
assert spec["id"] == "dyno" and spec["title"] == "M_Dyno"
v = spec["version"]
out = root / "release"
out.mkdir(exist_ok=True)
pkg = out / f"dyno@{v}.tgz"
icon = out / "dyno.png"
shutil.copyfile(up / "dist" / pkg.name, pkg)
shutil.copyfile(root / "apps/dyno/icon.png", icon)
with tarfile.open(pkg, "r:gz") as a:
    names = set(a.getnames())
    assert not any("oap-sdk" in n for n in names)
    assert {"package/LICENSE", "package/rhmiData/application.json", "package/package.json"} <= names
    manifest = json.load(a.extractfile("package/package.json"))
    assert manifest["name"] == "dyno" and manifest["version"] == v
    expected_icon = icon.read_bytes()
    assert a.extractfile("package/rhmiData/variantGroups/Common/images/dyno_icon.png").read() == expected_icon
    runtime = json.load(a.extractfile("package/javascript/kit/app-spec.json"))
    assert runtime["title"] == "M_Dyno"
    for src in (root / "apps/dyno").glob("*.js"):
        target = "app.js" if src.name == "main.js" else src.name
        actual = a.extractfile("package/javascript/" + target).read()
        expected = src.read_bytes()
        if target == "app.js" and actual != expected:
            assert actual.endswith(expected), "Main source changed in builder"
            prefix = actual[:-len(expected)].decode("utf-8")
            assert prefix.endswith("\n") and "\r" not in prefix and "\u2028" not in prefix and "\u2029" not in prefix
            assert all(line.startswith("// ") for line in prefix.split("\n")[:-1]), "Non-comment builder prefix"
        else:
            assert actual == expected, target
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/v{v}/"
entry = {"id":"dyno","kind":"app","title":"M_Dyno","version":v,
         "description":spec["description"]+" | M_Dyno branding. Experimental; acceleration testing in a controlled environment.",
         "author":"cauliflowermossgrape and contributors; M_Dyno adaptation by nunovelasco-creator",
         "requires":spec["requires"],"mguHmi":["ID7"],"uninstallable":True,
         "texts":spec.get("texts",{}),
         "artifact":{"name":pkg.name,"size":pkg.stat().st_size,"sha256":sha(pkg),"url":url+f"dyno%40{v}.tgz"},
         "icon":url+icon.name,"iconSha256":sha(icon)}
(out / "catalog.json").write_text(json.dumps({"schema":2,"components":[entry]},indent=2,ensure_ascii=False)+"\n")
print("SDK-free package and catalog verified")
