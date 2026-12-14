"""One-Swap Studio Shot: a reusable product-photo prompt formula.

Writes the entry text, byte for byte every run, to entry.txt in the
output directory (OUTPUT_DIR / MAKEFUN_OUTPUT_DIR, else /output).
Standard library only; no network.
"""

import os
import shutil

ENTRY = (
    "FORMULA, swap [PRODUCT] only: \"Studio e-commerce photo of "
    "[color+material+PRODUCT], centered, 80% square frame, "
    "[ANGLE 45\u00b0 three-quarter, slightly above], on [SURFACE matte "
    "white acrylic], seamless [BACKGROUND pure-white sweep], "
    "[LIGHTING softbox key 45\u00b0 left, fill card right, rim "
    "light behind], soft shadow beneath, [LENS 85mm f/8, sharp "
    "front-to-back], true color, [STYLE premium minimal], no "
    "props/hands/text/watermark.\"\n"
    "EXAMPLE: \"Studio e-commerce photo of matte sage ceramic mug, "
    "centered, 80% square frame, 45\u00b0 three-quarter "
    "slightly above, on matte white acrylic, seamless pure-white "
    "sweep, softbox key 45\u00b0 left, fill card right, rim "
    "light behind, soft shadow beneath, 85mm f/8 sharp front-to-back, "
    "true color, premium minimal, no props/hands/text/watermark.\"\n"
)


def main() -> None:
    out = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out, exist_ok=True)
    # Clean only the contents: the output directory itself may be a
    # mount point in the grader, so it must never be removed.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
