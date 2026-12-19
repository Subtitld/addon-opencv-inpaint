"""OpenCV's inpainting, filling a hole in one picture from its edge inwards.

Copyright (C) 2026 Subtitld contributors
SPDX-License-Identifier: GPL-3.0-or-later

cv2.inpaint (OpenCV's photo module, Apache-2.0): Telea's fast marching method ("An Image Inpainting Technique
Based on the Fast Marching Method", 2004) or the Navier-Stokes one (Bertalmio et al., 2001). Both carry the
colours at a hole's edge into it, smoothly: in milliseconds a frame, no model, very well for thin things (the
letters of a subtitle, a logo's lines, a wire, a scratch), and as a smudge for a wide one, where LaMa or
ProPainter rebuild the picture instead.
"""

from __future__ import annotations

import numpy as np

METHODS = ('telea', 'ns')


def fill(picture: np.ndarray, hole: np.ndarray, method: str = 'telea', radius: int = 5) -> np.ndarray:
    """`picture` (H, W, 3 uint8 RGB) with `hole` (H, W uint8, 255 where to fill) filled in from its edge.
    `radius`: how far around each point of the hole it looks, in pixels."""
    import cv2
    flag = cv2.INPAINT_NS if method == 'ns' else cv2.INPAINT_TELEA
    mask = np.where(hole >= 128, 255, 0).astype(np.uint8)
    if not mask.any():
        return picture.copy()
    return cv2.inpaint(np.ascontiguousarray(picture), mask, float(max(1, int(radius))), flag)
