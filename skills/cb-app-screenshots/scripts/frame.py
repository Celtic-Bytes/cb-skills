"""Frame a private screenshot without resampling any product pixels."""

import argparse
import warnings
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps


STYLES = {
    # Background gradient, upper-left glow, rim
    "aurora": ("#091223", "#242055", "#165763", "#899fae"),
    "graphite": ("#141518", "#090a0d", "#42474d", "#747980"),
    "paper": ("#eff3fa", "#cad7e6", "#ffffff", "#ffffff"),
    "dusk": ("#251e48", "#45203e", "#ae564b", "#dfa9a3"),
}
MASK = (48, 48, 48)
SRGB = (0.3127, 0.329, 0.64, 0.33, 0.3, 0.6, 0.15, 0.06)


def load_capture(path):
    with path.open("rb") as stream:
        header = stream.read(26)
        if (header[:8] != b"\x89PNG\r\n\x1a\n" or header[24:26] not in
                (b"\x08\x02", b"\x08\x06")):
            raise ValueError("Provide an 8-bit RGB or RGBA PNG.")
        stream.seek(0)
        with Image.open(stream, formats=["PNG"]) as image:
            if image.n_frames != 1 or image.width * image.height > 32_000_000:
                raise ValueError("Use a single static capture up to 32 megapixels.")
            image.load()
            info = image.info
            if ("icc_profile" in info or image.getexif().get(274, 1) != 1
                    or info.get("gamma", 0.45455) != 0.45455
                    or info.get("chromaticity", SRGB) != SRGB
                    or any(chunk[0] == b"cICP" for chunk in image.private_chunks)):
                raise ValueError("Check color space and orientation; use standard sRGB.")
            if image.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                raise ValueError("Capture on the actual opaque product background.")
            clean = image.convert("RGB")
            clean.info.clear()
            return clean


def sanitize(original, masks):
    safe = original.copy()
    for x, y, w, h in masks:
        if (min(x, y) < 0 or min(w, h) <= 0 or x + w > safe.width
                or y + h > safe.height):
            raise ValueError("Mask is empty or outside the image.")
        safe.paste(MASK, (x, y, x + w, y + h))
    return safe


def frame(source, style, pad):
    top, bottom, glow, rim = STYLES[style]
    size = (source.width + 2 * pad, source.height + 2 * pad)
    base = ImageOps.colorize(Image.linear_gradient("L"), top, bottom)
    light = ImageOps.invert(Image.radial_gradient("L").crop((96, 114, 256, 256)))
    base.paste(glow, (0, 0, *base.size), light.resize(base.size))
    canvas = base.resize(size)
    box = (pad, pad, pad + source.width, pad + source.height)
    shadow = Image.new("L", size)
    offset = pad // 6
    shadow.paste(112, (pad, pad + offset, box[2], box[3] + offset))
    canvas.paste("black", (0, 0, *size), shadow.filter(ImageFilter.GaussianBlur(pad / 3)))
    edge = max(1, pad // 32)
    ImageDraw.Draw(canvas).rounded_rectangle(
        (pad - edge, pad - edge, box[2] + edge - 1, box[3] + edge - 1),
        radius=edge, fill=rim,
    )
    canvas.paste(source, box)
    return canvas


def verify(path, original, masks, pad):
    with Image.open(path) as output:
        expected = (original.width + pad * 2, original.height + pad * 2)
        output.load()
        if (output.size != expected or output.mode != "RGB" or output.info
                or output.n_frames != 1 or output.private_chunks):
            raise ValueError("Unexpected export dimensions, channels or metadata.")
        inner = output.crop((pad, pad, pad + original.width, pad + original.height))
        for x, y, w, h in masks:
            box = (x, y, x + w, y + h)
            if inner.crop(box).getcolors(1) != [(w * h, MASK)]:
                raise ValueError("Mask verification failed.")
        for x, y, w, h in masks:
            box = (x, y, x + w, y + h)
            inner.paste(original.crop(box), box)
        if ImageChops.difference(inner, original).getbbox():
            raise ValueError("Product pixels changed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--style", choices=[*STYLES, "all"], default="aurora")
    parser.add_argument("--mask", type=int, nargs=4, action="append", default=[],
                        metavar=("X", "Y", "WIDTH", "HEIGHT"))
    args = parser.parse_args()
    warnings.simplefilter("error", Image.DecompressionBombWarning)
    original = load_capture(args.input)
    safe = sanitize(original, args.mask)
    styles = list(STYLES) if args.style == "all" else [args.style]
    pad = max(16, min(160, round(max(safe.size) / 22)))
    args.output.mkdir(mode=0o700)
    for name in ["source", *styles]:
        margin = 0 if name == "source" else pad
        image = safe if not margin else frame(safe, name, margin)
        path = args.output / f"{name}.png"
        image.save(path)
        verify(path, original, args.mask, margin)
        print(f"{path.name}: {image.width}x{image.height}, margin {margin}, verified")


if __name__ == "__main__":
    main()
