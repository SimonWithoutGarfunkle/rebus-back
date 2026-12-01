import functools
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from rebus.plan import ImageSegment, TextSegment

FONT_PATH = Path(__file__).parent / "fonts" / "DejaVuSans-Bold.ttf"
FONT_SIZE = 96
IMAGE_HEIGHT = 160
IMAGE_MAX_WIDTH = 240
MARGIN = 32
GAP = 24
LINE_GAP = 32
MAX_WIDTH = 1200
MAX_LINE_WIDTH = MAX_WIDTH - 2 * MARGIN
BACKGROUND = (18, 10, 38)
TEXT_COLOR = (0, 240, 255)


class CompositionError(Exception):
    pass


def compose(plan: list[TextSegment | ImageSegment]) -> Image.Image:
    if not plan:
        raise CompositionError("Le plan de rébus est vide.")
    tiles = [
        _image_tile(segment)
        if isinstance(segment, ImageSegment)
        else _text_tile(segment)
        for segment in plan
    ]
    lines = _lines(tiles)
    line_widths = [
        sum(tile.width for tile in line) + GAP * (len(line) - 1) for line in lines
    ]
    content_width = max(line_widths)
    height = len(lines) * IMAGE_HEIGHT + (len(lines) - 1) * LINE_GAP + 2 * MARGIN
    canvas = Image.new("RGB", (content_width + 2 * MARGIN, height), BACKGROUND)
    top = MARGIN
    for line, line_width in zip(lines, line_widths, strict=True):
        x = MARGIN + (content_width - line_width) // 2
        for tile in line:
            canvas.paste(tile, (x, top + (IMAGE_HEIGHT - tile.height) // 2))
            x += tile.width + GAP
        top += IMAGE_HEIGHT + LINE_GAP
    return canvas


def _lines(tiles: list[Image.Image]) -> list[list[Image.Image]]:
    lines = [[tiles[0]]]
    width = tiles[0].width
    for tile in tiles[1:]:
        if width + GAP + tile.width <= MAX_LINE_WIDTH:
            lines[-1].append(tile)
            width += GAP + tile.width
        else:
            lines.append([tile])
            width = tile.width
    return lines


@functools.cache
def _font() -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_PATH, FONT_SIZE)


def _image_tile(segment: ImageSegment) -> Image.Image:
    try:
        with Image.open(segment.path) as image:
            image.load()
            rgba = image.convert("RGBA")
    except FileNotFoundError as error:
        raise CompositionError(f"Image introuvable : {segment.path}") from error
    except OSError as error:
        raise CompositionError(f"Image illisible : {segment.path}") from error
    box = rgba.getchannel("A").getbbox()
    if box is None:
        # A fully transparent image has no content to crop or scale: it keeps
        # an empty square so that its place in the plan still shows.
        return Image.new("RGB", (IMAGE_HEIGHT, IMAGE_HEIGHT), BACKGROUND)
    content = rgba.crop(box)
    scale = min(IMAGE_HEIGHT / content.height, IMAGE_MAX_WIDTH / content.width)
    resized = content.resize(
        (round(content.width * scale), round(content.height * scale))
    )
    tile = Image.new("RGB", resized.size, BACKGROUND)
    tile.paste(resized, mask=resized)
    return tile


def _text_tile(segment: TextSegment) -> Image.Image:
    # The ink box rather than the advance width: the hook of "j" starts left of
    # the origin and would be cut off.
    left, _, right, _ = _font().getbbox(segment.text, anchor="lm")
    tile = Image.new("RGB", (right - left, IMAGE_HEIGHT), BACKGROUND)
    ImageDraw.Draw(tile).text(
        (-left, IMAGE_HEIGHT // 2),
        segment.text,
        fill=TEXT_COLOR,
        font=_font(),
        anchor="lm",
    )
    if tile.width > MAX_LINE_WIDTH:
        height = round(tile.height * MAX_LINE_WIDTH / tile.width)
        tile = tile.resize((MAX_LINE_WIDTH, height))
    return tile
