"""OpenCV inpaint add-on for Subtitld: text or a thing taken out of the video.

Copyright (C) 2026 Subtitld contributors
SPDX-License-Identifier: GPL-3.0-or-later

The package exists so the entry point can run both from source
(`python -m opencv_inpaint_addon`) and as the frozen PyInstaller binary
(`bin/opencv-inpaint-addon`).
"""

__version__ = '26.12.2'
ADDON_ID = 'opencv-inpaint'
PROTOCOL_VERSION = 1
