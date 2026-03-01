"""
Lay out 4 photos per A4 page in a 2x2 grid with cut marks.
Output: single pdf
"""

import glob
import os
from PIL import Image, ImageDraw

DPI = 300
MM = DPI / 25.4  # pixels per mm

A4_W = round(210 * MM)   # 2480 px
A4_H = round(297 * MM)   # 3508 px
MARGIN = round(10 * MM)  # outer margin
GAP = round(8 * MM)      # gap between photos (cut zone)

CELL_W = (A4_W - 2 * MARGIN - GAP) // 2
CELL_H = (A4_H - 2 * MARGIN - GAP) // 2


def draw_cut_lines(draw, page_w, page_h):
    """Dashed cut lines along the gap between cells."""
    dash = round(4 * MM)
    gap_dash = round(2 * MM)
    color = (180, 180, 180)

    # Vertical centre line (x mid)
    x = MARGIN + CELL_W + GAP // 2
    y = 0
    while y < page_h:
        draw.line([(x, y), (x, min(y + dash, page_h))], fill=color, width=2)
        y += dash + gap_dash

    # Horizontal centre line (y mid)
    y = MARGIN + CELL_H + GAP // 2
    x = 0
    while x < page_w:
        draw.line([(x, y), (min(x + dash, page_w), y)], fill=color, width=2)
        x += dash + gap_dash


def fit_image(img, cell_w, cell_h):
    """Rotate 90° clockwise, then scale to fit the cell."""
    img = img.transpose(Image.Transpose.ROTATE_270)
    img.thumbnail((cell_w, cell_h), Image.LANCZOS)
    return img


def make_page(photos):
    page = Image.new("RGB", (A4_W, A4_H), "white")
    draw = ImageDraw.Draw(page)

    for i, path in enumerate(photos):
        col = i % 2
        row = i // 2

        cell_x = MARGIN + col * (CELL_W + GAP)
        cell_y = MARGIN + row * (CELL_H + GAP)

        img = fit_image(Image.open(path), CELL_W, CELL_H)

        # Centre photo inside its cell
        x = cell_x + (CELL_W - img.width) // 2
        y = cell_y + (CELL_H - img.height) // 2

        page.paste(img, (x, y))

    draw_cut_lines(draw, A4_W, A4_H)
    return page


def main():
    photos = sorted(
        glob.glob("./photos/*.JPG")
        + glob.glob("./photos/*.jpg")
        + glob.glob("./photos/*.jpeg")
        + glob.glob("./photos/*.png")
    )

    if not photos:
        print("No photos found in ./photos/")
        return

    os.makedirs("output", exist_ok=True)

    pages = []
    for offset in range(0, len(photos), 4):
        pages.append(make_page(photos[offset : offset + 4]))

    out = "output/photos.pdf"
    pages[0].save(out, "PDF", resolution=DPI, save_all=True, append_images=pages[1:])
    print(f"Saved {out}  ({len(pages)} pages, {len(photos)} photos)")


if __name__ == "__main__":
    main()
