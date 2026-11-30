"""Make fake test photos (so you can demo without any client photos).

    python make_test_photos.py test_photos
"""
import sys
from pathlib import Path

import cv2
import numpy as np


def scene(seed, w=1200, h=800):
    rng = np.random.default_rng(seed)
    layout = rng.integers(40, 215, size=(6, 9, 3), dtype=np.uint8)
    img = cv2.resize(layout, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    texture = cv2.GaussianBlur(rng.normal(0, 28, size=(h, w)).astype(np.float32), (0, 0), 1.2)
    img += texture[..., None]
    for _ in range(25):
        x, y = int(rng.integers(0, w - 80)), int(rng.integers(0, h - 80))
        color = tuple(int(c) for c in rng.integers(0, 255, 3))
        cv2.rectangle(img, (x, y), (x + int(rng.integers(20, 80)), y + int(rng.integers(20, 80))), color, -1)
    return np.clip(img, 0, 255).astype(np.uint8)


def blur(img, amount):
    return cv2.GaussianBlur(img, (0, 0), amount)


out = Path(sys.argv[1] if len(sys.argv) > 1 else "test_photos")
out.mkdir(exist_ok=True)
photos = [
    scene(1), scene(2), scene(3),                                  # sharp, different shots
    blur(scene(10), 1.3), scene(10), blur(scene(10), 1.0),         # a burst of the same moment
    scene(11), blur(scene(11), 1.2),                               # another burst
    blur(scene(20), 7),                                            # blurry
    np.clip(scene(30) * 0.04, 0, 255).astype(np.uint8),            # too dark
    np.clip(scene(31).astype(np.int32) * 0.4 + 235, 0, 255).astype(np.uint8),  # too bright
]
for i, img in enumerate(photos, start=1):
    cv2.imwrite(str(out / f"IMG_{i:04d}.jpg"), img)
print(f"Made {len(photos)} fake photos in {out}")
