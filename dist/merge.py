#!/usr/bin/env python3
"""合并分卷并还原 SmolLM2-135M.zip（跨平台，只需 Python 3）。

用法：
    python merge.py            # 合并为 SmolLM2-135M.zip
    python merge.py --verify   # 合并后校验 SHA256
"""
import glob
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = "SmolLM2-135M.zip."
OUT = os.path.join(HERE, "SmolLM2-135M.zip")
EXPECTED = "2ffb601a0238f19e7b1b90e9ccb2cea15b3ce826c364e087c2601721ec59c029"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


parts = sorted(glob.glob(os.path.join(HERE, PREFIX + "*")))
if not parts:
    sys.exit("未找到分卷文件（*.zip.001 ...）")

with open(OUT, "wb") as out:
    for p in parts:
        with open(p, "rb") as f:
            while True:
                b = f.read(1 << 20)
                if not b:
                    break
                out.write(b)
        print("merged:", os.path.basename(p))

digest = sha256(OUT)
print("OUTPUT:", OUT)
print("SHA256:", digest)
ok = digest == EXPECTED
print("VERIFY:", "OK" if ok else "MISMATCH!")
sys.exit(0 if ok else 1)
