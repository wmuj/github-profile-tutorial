#!/usr/bin/env python3
"""
Convert wmuj_avatar.jpg into a razor-sharp, instantly recognizable 48x48 cyber halftone
portrait focused tightly on wmuj's dramatic side-profile silhouette (suppressing the
over-exposed car window glare while blending Sobel edge contours).
"""

from __future__ import annotations

import json
import math
import pathlib
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

SRC = pathlib.Path(r"C:\Users\王帅强\.gemini\antigravity\scratch\wmuj-profile-v2\wmuj_avatar.jpg")
DST = pathlib.Path(r"C:\Users\王帅强\.gemini\antigravity\scratch\wmuj-profile-v2\terminal_edition\data\portrait_matrix.json")


def main() -> None:
    im = Image.open(SRC).convert("L")
    w, h = im.size
    # Tightly frame the side-profile head/face/neck silhouette (avoiding right-side bright car window)
    crop = im.crop((int(w * 0.01), int(h * 0.22), int(w * 0.56), int(h * 0.77)))

    cols, rows = 48, 48
    small = crop.resize((cols, rows), Image.Resampling.LANCZOS)

    # Extract crisp facial silhouette edges (nose, brow, lips, jawline, ear, hair)
    edges = small.filter(ImageFilter.FIND_EDGES)
    edges = ImageEnhance.Contrast(edges).enhance(2.2)

    # Suppress extreme white sky/window patches (>215) so the face skin & profile shine as hero
    base_px = list(small.getdata())
    edge_px = list(edges.getdata())

    cx, cy = (cols - 1) / 2.0, (rows - 1) / 2.0
    max_d = cols * 0.52

    out = []
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            v = base_px[idx]
            e = edge_px[idx]

            # Tone curve: gently roll off blown-out car window background while lifting face midtones
            if v > 205:
                tone = 120.0 - (v - 205) * 1.4  # tame pure-white car window glare
            else:
                tone = (v / 205.0) ** 0.78 * 215.0

            # Blend structural edge contour so jawline/nose/hair read like a sci-fi biometric scan
            combined = min(255.0, tone * 0.72 + e * 0.68)

            # Circular soft mask
            dist = math.hypot(c - cx, r - cy)
            fade = max(0.0, 1.0 - max(0.0, (dist - max_d * 0.78) / (max_d * 0.28)))

            level = int(round((combined / 255.0) * 9.0 * fade))
            out.append(max(0, min(9, level)))

    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(json.dumps({"rows": rows, "cols": cols, "data": out}), encoding="utf-8")
    print(f"[ok] Re-encoded focused {cols}x{rows} cyber side-profile portrait -> {DST}")


if __name__ == "__main__":
    main()
