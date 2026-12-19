# OpenCV inpaint for Subtitld

A [Subtitld](https://subtitld.org) add-on that takes burned-in subtitles, a
logo, a watermark or a small thing out of the video, filled in from around
it by OpenCV's inpainting.

It is one of Subtitld's three removal add-ons:

- [OpenCV inpaint](https://github.com/Subtitld/addon-opencv-inpaint) carries
  the colours at the hole's edge into it, in milliseconds a frame: very good
  for thin things (the letters of a subtitle, a wire, a scratch), a smudge on
  a wide area;
- [LaMa](https://github.com/Subtitld/addon-lama) paints what would be behind
  the hole, one frame at a time: wide areas come back as picture, though the
  fill can shimmer a little from frame to frame on a moving shot;
- [ProPainter](https://github.com/Subtitld/addon-propainter) fills the hole
  from the frames around it, along the optical flow: what the camera shows a
  moment earlier or later comes back as it was, and the fill holds still and
  moves with the picture. The slowest by far.

- Runs on the CPU in milliseconds a frame: a minute of video in a minute or
  so, most of it reading and writing frames.
- No model, nothing downloaded, nothing leaves the computer.
- Linux, macOS, Windows and Haiku. On Haiku it runs on HaikuPorts' Python and
  numpy, with its own OpenCV module (`tools/build_opencv_haiku.sh`).

## How it works

`cv2.inpaint` (OpenCV's photo module) fills each frame's hole from its edge
inwards: Telea's fast marching method (2004), or the Navier-Stokes one
(Bertalmío, Bertozzi and Sapiro, 2001). Each point of the hole takes the
colours of the picture around it within a few pixels, so a thin hole closes
cleanly and a wide one comes out as a smooth smear.

## Using it

Add a video layer over the shot and give it the **Remove, fast** effect. Put
its selection over what should go: move and size the layer's region on the
preview, and key it (position, size, rotation) where the thing moves, or give
the layer a mask for an outline that is not a rectangle. Subtitld makes the
layer frame by frame where the selection is on that frame and lays the result
where it was made.

The effect's settings:

- **Take out**: all of the selection, or only the *light letters* or *dark
  letters* in it, with their outline: for burned-in subtitles and captions,
  the picture between the letters stays as it is. Only strokes as thin as a
  letter's count, so a light wall or sky behind the text stays too.
- **Grow by**: pixels the hole grows around what is taken out, for a soft
  edge, a shadow or compression around it.
- **Method**: Telea or Navier-Stokes; Telea is a little sharper.
- **Looks around**: how far around each point of the hole it takes colours
  from, in pixels.

## Protocol

It serves `video.patch` with one effect, `remove`, declared
`"selection": true`. Subtitld sends:

    {effect, frames_path, mask_path, frames_rect: [x, y, w, h], start_frame,
     end_frame, fps, width, height, region, output_dir, options}

`frames_path` is a lossless FFV1 video of the area `frames_rect` of the
picture; `mask_path` a grey FFV1 video of the same area, white where the
selection is on each frame. (Without `mask_path`, `region` is the selection
on every frame.) The add-on answers with progress, then a result,
`{manifest: output_dir/patches.json}`, which lists one PNG a frame:
`{patches: [{frame, x, y, w, h, file}]}`, the filled picture over the hole
and clear elsewhere, in picture pixels. `removal.py`, which reads the request
and writes the patches, is the same file in the three removal add-ons
([OpenCV inpaint](https://github.com/Subtitld/addon-opencv-inpaint),
[LaMa](https://github.com/Subtitld/addon-lama),
[ProPainter](https://github.com/Subtitld/addon-propainter)).

## Building

    pip install -c constraints.txt -e '.[dev]'
    pytest

The release archives are frozen with PyInstaller, with an OpenCV built from
source with a few modules only (`tools/build_opencv.sh`; the PyPI wheel
carries FFmpeg and more, which the add-on never uses):

    tools/build_linux.sh   # Linux, in an AlmaLinux 8 container (glibc 2.28)

macOS and Windows build in `.github/workflows/release.yml`. The Haiku archive
is built on Haiku (`tools/build_opencv_haiku.sh`, then `tools/build_haiku.py`)
and attached to the release by hand.

## Licence

GPL-3.0-or-later. Each archive carries `THIRD_PARTY_LICENSES/` with the
licence of everything in it (OpenCV Apache-2.0, numpy BSD, CPython PSF). The
add-on's complete source is attached to each release.
