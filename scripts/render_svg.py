"""Render custom SVG diagrams to 3x HD PNG (288 DPI) and bundle with lossless SVG.

Requires: weasyprint, pdftoppm (poppler-utils), Pillow.
"""

import os
import subprocess
import zipfile
from typing import Iterable, Tuple

import weasyprint
from PIL import Image


def render_svg_to_hd_png(
    svg_code: str,
    name: str,
    width: int,
    height: int,
    out_dir: str = "/tmp/pretty_diagrams",
    dpi: int = 288,
    bg_color: str = "#FFFFFF",
) -> Tuple[str, str, Tuple[int, int]]:
    """Render an SVG string to an exact-sized PDF, then rasterize to 3x PNG.

    Returns:
        (png_path, svg_path, (pixel_width, pixel_height))
    """
    os.makedirs(out_dir, exist_ok=True)
    svg_path = os.path.join(out_dir, f"{name}.svg")
    pdf_path = os.path.join(out_dir, f"{name}.pdf")
    png_prefix = os.path.join(out_dir, name)
    png_path = f"{png_prefix}.png"

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_code)

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
@page {{
    size: {width}px {height}px;
    margin: 0;
}}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    width: {width}px;
    height: {height}px;
    background: {bg_color};
    overflow: hidden;
}}
svg {{
    display: block;
    width: {width}px;
    height: {height}px;
}}
</style>
</head>
<body>
{svg_code}
</body>
</html>"""

    weasyprint.HTML(string=html).write_pdf(pdf_path)
    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), "-singlefile", pdf_path, png_prefix],
        check=True,
    )

    with Image.open(png_path) as im:
        size = im.size

    return png_path, svg_path, size


def render_batch_to_zip(
    diagrams: Iterable[Tuple[str, str, int, int]],
    zip_path: str = "diagrams_hd.zip",
    out_dir: str = "/tmp/pretty_diagrams",
    dpi: int = 288,
    bg_color: str = "#FFFFFF",
) -> str:
    """Render multiple (name, svg_code, width, height) tuples and bundle into a ZIP."""
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, svg_code, width, height in diagrams:
            png_path, svg_path, size = render_svg_to_hd_png(
                svg_code=svg_code,
                name=name,
                width=width,
                height=height,
                out_dir=out_dir,
                dpi=dpi,
                bg_color=bg_color,
            )
            print(f"Rendered {name}.png -> {size[0]}x{size[1]}px")
            zf.write(png_path, f"png_3x/{name}.png")
            zf.write(svg_path, f"svg/{name}.svg")
    return zip_path
