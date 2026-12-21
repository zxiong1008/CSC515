"""Display a course image and save a PNG copy in the desktop project folder."""

import argparse
from pathlib import Path

import cv2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Path to the brain or numbers image")
    source = parser.parse_args().image
    print(f"OpenCV version: {cv2.__version__}")

    image = cv2.imread(str(source), cv2.IMREAD_UNCHANGED)
    if image is None:
        parser.error(f"Could not read image: {source}")

    output = Path(__file__).resolve().parent / f"{source.stem}_copy.png"
    try:
        cv2.imshow("Original Image", image)
        if not cv2.imwrite(str(output), image):
            raise OSError(f"Could not save image: {output}")
        print(f"Saved copy to: {output}")
        cv2.waitKey(0)
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
