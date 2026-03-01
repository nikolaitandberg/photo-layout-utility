# photo layout utility

Lays out photos 4-per-page on A4 with cut guides, ready to print.

## Usage

Drop photos into `./photos/`, then:

```
python3 main.py
```

Output: `output/photos.pdf`

## Details

- 2×2 grid, portrait A4 at 300 DPI
- Each photo rotated 90° clockwise
- Dashed cut lines between photos
- Supports JPG and PNG
