"""Check stable JEWEL sources and the nine PNG payloads in a Windows build."""
from hashlib import sha256
from pathlib import Path
import struct
import sys

root = Path(__file__).resolve().parents[2] / "assets/app-icon"
ico = (root / "alt-pptx.ico").read_bytes()
if sha256(ico).hexdigest() != "66edbf1966c279a0d0c29b0739b24345c459fcf71aed4a33be59b814448921d8":
    sys.exit("unexpected JEWEL ICO")
frames = {}
for index in range(9):
    width, size, offset = struct.unpack_from("<B7xII", ico, 6 + index * 16)
    frames[width or 256] = ico[offset:offset + size]
for side in (16, 24, 32, 48, 64, 128, 256, 512):
    png = (root / f"hicolor/{side}x{side}/apps/io.github.fukaminlab.altpptx.png").read_bytes()
    if side == 512:
        if sha256(png).hexdigest() != "9abbdbd3bf633d3c27c98a7a5b67f4783af7d1d8c76184cb5139f0ccf4336fed":
            sys.exit("unexpected JEWEL PNG")
    elif png != frames[side]:
        sys.exit(f"unexpected {side}px PNG")
print("JEWEL sources match")
if len(sys.argv) == 2:
    exe = Path(sys.argv[1]).read_bytes()
    for side, frame in frames.items():
        if frame not in exe:
            sys.exit(f"missing JEWEL {side}px payload in executable")
    print("All nine ICO payloads found in", sha256(exe).hexdigest())
