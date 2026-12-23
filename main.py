#!/usr/bin/env python3
"""Area Closed, Nothing to See -- a square image entry.

The scene is staged like a tiny incident report that nobody filed.
An orange tabby sits upright in warm morning kitchen light, staring
straight at the viewer with wide, perfectly innocent eyes. One front
paw hovers in the air, frozen halfway through a gesture that could
be a wave, a warning, or the exact moment after a push.

In front of the cat, three miniature orange traffic cones with white
reflective stripes cordon off the evidence. Inside the little cordon
lies a plain ceramic mug on its side, handle up, mouth open toward
the camera. A glossy pool of spilled coffee spreads across the pale
wooden tabletop, catching the window light and mirroring one cone.

The comedy is in the overreaction: nobody puts traffic cones around
a coffee spill unless the spill is being treated as a crime scene,
and nobody looks that calm next to a crime scene unless they are
either innocent or extremely committed to the performance.

Composition notes:
- The cat occupies the upper centre, ears up, expression deadpan.
- The raised paw sits between the cat's face and the fallen mug,
  so the eye travels face, paw, mug, spill, in that order.
- The three cones form a loose triangle around the puddle: one at
  lower left, one beside the cat's grounded paw, one at lower right.
- The mug is oversized in the foreground, which makes the spill
  feel important and the cones feel even more miniature.
- Morning light from the left window warms the cat's fur, the wood,
  and the coffee, tying the whole palette into oranges and browns.
- The kitchen background stays soft and plain: plants, utensils,
  a cutting board, fruit. Nothing competes with the main joke.
- There is deliberately no text anywhere in the image; the cones
  already say "area closed" more clearly than a caption could.

Delivery notes:
- The artwork ships as entry.png beside this script in the repo.
- At run time the script copies those exact bytes, unchanged, into
  the directory named by the MAKEFUN_OUTPUT_DIR environment value.
- Only the Python standard library is used, so the entry runs in a
  clean grader environment with no third-party packages installed.
- Reading through __file__ keeps the source path correct no matter
  which working directory the grader launches the script from.
- The copy is done in chunks so memory stays flat even if the PNG
  grows larger in a future revision of the artwork.
- A missing output directory is created rather than treated as an
  error, because graders sometimes hand over a fresh empty path.
- The script prints one short confirmation line and nothing else,
  keeping stdout tidy for whatever harness collects the result.
"""

import os
import shutil
import struct
import sys
from pathlib import Path


def check_square_png(path: Path) -> None:
    """Fail loudly if the shipped artwork is not a 1024x1024 PNG.

    The bounty asks for a square image, so verifying the IHDR chunk
    here turns a silently wrong deliverable into an obvious error
    during local runs, long before any grader sees the entry.
    """
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")


def main() -> int:
    # Source artwork lives next to this file in the repository root.
    source = Path(__file__).resolve().with_name("entry.png")
    check_square_png(source)
    # Destination is dictated by the harness, never hard-coded here.
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    # Stream the bytes across untouched: no re-encoding, no resizing,
    # so the delivered image is bit-for-bit the committed artwork.
    with source.open("rb") as src, destination.open("wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 64)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
