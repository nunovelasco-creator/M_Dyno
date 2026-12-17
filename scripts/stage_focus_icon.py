#!/usr/bin/env python3
"""Stage a transparent focus margin without changing the approved artwork."""
from pathlib import Path
from PIL import Image
import sys

source, target = map(Path, sys.argv[1:3])
with Image.open(source) as image:
    original = image.convert("RGBA")
assert original.size == (140, 140), "Unexpected launcher icon size"
margin = 14
inner = 140 - 2 * margin
artwork = original.resize((inner, inner), Image.Resampling.LANCZOS)
out = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
out.paste(artwork, (margin, margin))
assert out.getchannel("A").getbbox() is not None
assert out.getchannel("A").getbbox()[0] >= margin
assert out.getchannel("A").getbbox()[1] >= margin
assert out.getchannel("A").getbbox()[2] <= 140 - margin
assert out.getchannel("A").getbbox()[3] <= 140 - margin
assert out.crop((margin, margin, 140-margin, 140-margin)).tobytes() == artwork.tobytes()
out.save(target, format="PNG")
with Image.open(target) as saved:
    assert saved.mode == "RGBA" and saved.tobytes() == out.tobytes()
print("Candidate launcher icon: 140x140 RGBA with a 14px transparent focus margin")
