#!/usr/bin/env python3
import json, subprocess, struct
from pathlib import Path
app=Path("apps/dyno")
s=json.loads((app/"app.json").read_text())
assert s["id"]=="dyno" and s["title"]=="M_Dyno"
assert s["screens"][0]["title"]==s["texts"]["zh-CN"]["title"]=="M_Dyno"
assert subprocess.check_output(["git","hash-object",str(app/"icon.png")],text=True).strip()=="077f8c6762981599524832048a9b68e38647c236"
b=(app/"icon.png").read_bytes()
assert b.startswith(bytes.fromhex("89504e470d0a1a0a")) and struct.unpack(">II",b[16:24])==(140,140)
