"""Genererar heart_icon.png och heart_icon.ico till appen. Körs en gång."""

from PIL import Image, ImageDraw, ImageFilter, ImageChops


def heart_mask(size):
    """Silhuett av ett hjärta som en enhetlig vit form (ingen skarv)."""
    img = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(img)

    r = size * 0.28
    cy = size * 0.35
    left_center = (size * 0.32, cy)
    right_center = (size * 0.68, cy)

    draw.ellipse(
        [left_center[0] - r, left_center[1] - r, left_center[0] + r, left_center[1] + r],
        fill=255,
    )
    draw.ellipse(
        [right_center[0] - r, right_center[1] - r, right_center[0] + r, right_center[1] + r],
        fill=255,
    )

    points = [
        (size * 0.055, cy),
        (size * 0.5, size * 0.95),
        (size * 0.945, cy),
    ]
    draw.polygon(points, fill=255)

    return img


def build_heart_image(size, fill_rgb, outline_rgb):
    mask = heart_mask(size)

    stroke = max(3, size // 24)
    if stroke % 2 == 0:
        stroke += 1

    dilated = mask.filter(ImageFilter.MaxFilter(stroke))
    outline_mask = ImageChops.subtract(dilated, mask)

    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    outline_layer = Image.new("RGBA", (size, size), outline_rgb + (255,))
    fill_layer = Image.new("RGBA", (size, size), fill_rgb + (255,))

    img = Image.composite(outline_layer, img, outline_mask)
    img = Image.composite(fill_layer, img, mask)

    return img


def main():
    fill = (226, 130, 158)      # rosa, samma som GOLD/ACCENT_PINK i appen
    outline = (144, 87, 115)    # mullbär

    # Rita i hög upplösning och skala ner -> mjuka, fina kanter.
    HIRES = 1024
    base = build_heart_image(HIRES, fill, outline)

    png_export = base.resize((256, 256), Image.LANCZOS)
    png_export.save("heart_icon.png")

    sizes = [16, 24, 32, 48, 64, 128, 256]
    images = [base.resize((s, s), Image.LANCZOS) for s in sizes]
    images[-1].save("heart_icon.ico", format="ICO", sizes=[(s, s) for s in sizes])

    print("Sparade heart_icon.png och heart_icon.ico")


if __name__ == "__main__":
    main()