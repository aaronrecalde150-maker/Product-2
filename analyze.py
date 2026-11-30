"""The analysis code: score a photo, fingerprint it, and group similar photos."""
import cv2
import numpy as np

IMAGE_TYPES = {".jpg", ".jpeg", ".png"}


def load_small(path, width=1000):
    """Read a photo and shrink it so every photo is judged at the same size."""
    img = cv2.imread(str(path))
    if img is None:
        return None  # file could not be read
    height, w = img.shape[:2]
    return cv2.resize(img, (width, int(height * width / w)))


def score_photo(img):
    """Return (sharpness, share_too_dark, share_too_bright) for one photo."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Sharpness: a blurry photo has soft edges, so brightness changes slowly
    # between neighboring pixels. The Laplacian measures that change, and its
    # variance is LOW for blurry photos and HIGH for sharp ones.
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Exposure: what share of pixels are almost black / almost white?
    too_dark = float(np.mean(gray <= 5))
    too_bright = float(np.mean(gray >= 250))
    return sharpness, too_dark, too_bright


def fingerprint(img):
    """A tiny 64-bit fingerprint of how a photo looks (called a "dHash").

    Shrink the photo to 9x8 gray pixels. For each pixel, record 1 if it is
    brighter than its right-hand neighbor, otherwise 0. Photos that look alike
    get fingerprints that differ in only a few bits.
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    small = cv2.resize(gray, (9, 8), interpolation=cv2.INTER_AREA)
    bits = (small[:, 1:] > small[:, :-1]).flatten()
    return sum(1 << i for i, bit in enumerate(bits) if bit)


def difference(a, b):
    """How many bits differ between two fingerprints (0 = identical look)."""
    return bin(a ^ b).count("1")


def group_photos(fingerprints, max_difference=10):
    """Give each photo a group number.

    Photos are in shooting order. A photo joins the group of the photo before
    it if they look similar; otherwise it starts a new group.
    """
    groups = []
    current = 0
    for i, fp in enumerate(fingerprints):
        if i > 0 and difference(fp, fingerprints[i - 1]) > max_difference:
            current += 1
        groups.append(current)
    return groups
