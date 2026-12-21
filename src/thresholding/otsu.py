'''TrabajoTDI
    Copyright (C) 2022  Alberto Cano Delgado
    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.'''

import argparse
from pathlib import Path

import cv2


def segment(image):
    """Return Otsu's threshold and the binary mask for an 8-bit gray image."""
    return cv2.threshold(image, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)


def main():
    parser = argparse.ArgumentParser(description="Compare two Otsu segmentations.")
    parser.add_argument("-i1", "--image1", required=True, type=Path)
    parser.add_argument("-i2", "--image2", required=True, type=Path)
    parser.add_argument("-o", "--output", type=Path, help="Save a new PNG instead of opening a window")
    args = parser.parse_args()
    if args.output and args.output.suffix.lower() != ".png":
        parser.error("Output must be a PNG file")

    images = []
    for path in (args.image1, args.image2):
        image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
        if image is None:
            parser.error(f"Cannot read image: {path}")
        images.append(image)

    if args.output:
        import matplotlib
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, rows = plt.subplots(2, 2, figsize=(9, 7), constrained_layout=True)
    for index, (image, axes) in enumerate(zip(images, rows), start=1):
        threshold, mask = segment(image)
        axes[0].set_title(f"Imagen {index}")
        axes[1].set_title(f"Otsu (T = {threshold:.0f})")
        for axis, pixels in zip(axes, (image, mask)):
            axis.imshow(pixels, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
            axis.set_axis_off()

    if args.output:
        try:
            with args.output.open("xb") as stream:
                fig.savefig(stream, format="png")
        except OSError as error:
            parser.error(str(error))
        finally:
            plt.close(fig)
    else:
        plt.show()


if __name__ == "__main__":
    main()
