"""Build the nine Codex animations from Claudia's 3 by 3 portrait grid."""

from math import cos, sin, tau
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

source = Path("artwork/poses.png")
output = Path("Claudia/spritesheet.webp")
animations = {
    "idle": [0, 0, 1, 1, 2, 1],
    "right": [6] * 8,
    "left": [6] * 8,
    "wave": [5] * 4,
    "jump": [1, 8, 8, 8, 1],
    "failed": [4, 7, 7, 7, 7, 7, 7, 4],
    "waiting": [1, 1, 2, 1, 0, 0],
    "working": [3, 3, 3, 3, 4, 4],
    "review": [4, 4, 3, 3, 3, 4],
}


def magick(*args):
    run(["magick", *args], check=True)


with TemporaryDirectory() as directory:
    work = Path(directory)
    empty = work / "empty.png"
    magick("-size", "192x208", "xc:none", empty)

    # The source has uneven gaps between rows. Skip the edges of adjacent poses.
    poses = []
    for top, height in [(0, 397), (409, 391), (810, 395)]:
        for left in [0, 431, 862]:
            pose = work / f"pose-{len(poses)}.png"
            magick(
                source, "-crop", f"431x{height}+{left}+{top}", "+repage",
                "-channel", "A", "-level", "18%,92%", "+channel",
                "-background", "none", "-trim", "+repage", "-resize", "172x179", pose,
            )
            poses.append(pose)

    rows = []
    for name, sequence in animations.items():
        frames = []
        for i, index in enumerate(sequence):
            phase = tau * i / len(sequence)
            angle = 0
            shift = 0
            lift = round(11 - cos(2 * phase))
            if name in ("left", "right"):
                angle = 2 * sin(phase)
                lift = round(11 - 5 * cos(2 * phase))
            elif name == "wave":
                angle = [0, -4, 2, -3][i]
            elif name == "jump":
                lift = [9, 17, 33, 17, 9][i]
            elif name == "failed":
                shift = round(2 * sin(2 * phase))

            frame = work / f"{name}-{i}.png"
            mirror = ["-flop"] if name == "left" else []
            magick(
                poses[index], *mirror, "-background", "none", "-rotate", str(angle),
                "-gravity", "south", "-extent", f"192x208{shift:+d}-{lift}", frame,
            )
            frames.append(frame)

        row = work / f"{name}.png"
        frames.extend([empty] * (8 - len(frames)))
        magick(*frames, "+append", row)
        rows.append(row)

    magick(*rows, "-append", "-define", "webp:lossless=true", output)
