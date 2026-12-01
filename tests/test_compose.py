import itertools
import string

import pytest
from PIL import Image, ImageChops, ImageFont

from rebus.compose import (
    BACKGROUND,
    FONT_PATH,
    FONT_SIZE,
    GAP,
    IMAGE_HEIGHT,
    LINE_GAP,
    MARGIN,
    MAX_LINE_WIDTH,
    MAX_WIDTH,
    CompositionError,
    _font,
    compose,
)
from rebus.plan import ImageSegment, TextSegment

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
MAGENTA = (255, 0, 255)
CYAN = (0, 255, 255)
# A private-use code point of plane 16, which no Latin font covers.
MISSING_GLYPH = "\U0010fffd"
# Wider than a line once drawn with the font.
LONG_TEXT = "anticonstitutionnellement"


def opaque_segment(path, size, color):
    Image.new("RGB", size, color).save(path)
    return ImageSegment(path)


def ink(image):
    return ImageChops.difference(image, Image.new("RGB", image.size, BACKGROUND))


def runs(projection):
    """Start and end (excluded) of each run of non-zero values."""
    bounds, start = [], 0
    for value, group in itertools.groupby(projection):
        length = len(list(group))
        if value:
            bounds.append((start, start + length))
        start += length
    return bounds


def layout(image):
    """Rows of each line of ink, with the columns of each tile of the line."""
    lines = []
    for top, bottom in runs(ink(image).getprojection()[1]):
        line = ink(image.crop((0, top, image.width, bottom)))
        lines.append(((top, bottom), runs(line.getprojection()[0])))
    return lines


def test_text_plan_is_rendered_on_theme_background():
    image = compose([TextSegment("jé"), TextSegment("lu")])

    assert image.mode == "RGB"
    right, bottom = image.width - 1, image.height - 1
    for corner in [(0, 0), (right, 0), (0, bottom), (right, bottom)]:
        assert image.getpixel(corner) == BACKGROUND
    assert ink(image).getbbox() is not None


def test_images_are_cropped_and_scaled_on_theme_background(tmp_path):
    red_path = tmp_path / "red.png"
    Image.new("RGB", (256, 256), RED).save(red_path)
    blue_path = tmp_path / "blue.png"
    blue = Image.new("RGBA", (100, 50), (0, 0, 0, 0))
    blue.paste((*BLUE, 255), (25, 10, 75, 40))
    blue.save(blue_path)

    image = compose(
        [ImageSegment(red_path), TextSegment("lu"), ImageSegment(blue_path)]
    )

    assert image.height == IMAGE_HEIGHT + 2 * MARGIN
    top, bottom = MARGIN, MARGIN + IMAGE_HEIGHT - 1
    middle = MARGIN + IMAGE_HEIGHT // 2
    for x, y in [(MARGIN, top), (MARGIN + 159, top), (MARGIN, bottom)]:
        assert image.getpixel((x, y)) == RED
    assert image.getpixel((MARGIN + 159, bottom)) == RED
    assert image.getpixel((MARGIN - 1, middle)) == BACKGROUND
    assert image.getpixel((MARGIN + 160, middle)) == BACKGROUND
    assert image.getpixel((MARGIN + 80, top - 1)) == BACKGROUND
    assert image.getpixel((MARGIN + 80, bottom + 1)) == BACKGROUND
    # The blue rectangle of 50x30 loses its transparent margins and is scaled
    # to 240x144, centred 8 px below the top of the line.
    blue_left, blue_top = image.width - MARGIN - 240, MARGIN + 8
    for x, y in [(0, 0), (239, 0), (0, 143), (239, 143), (120, 72)]:
        assert image.getpixel((blue_left + x, blue_top + y)) == BLUE
    for x, y in [(-1, 72), (240, 72), (120, -1), (120, 144)]:
        assert image.getpixel((blue_left + x, blue_top + y)) == BACKGROUND
    assert image.getpixel((image.width - MARGIN // 2, middle)) == BACKGROUND


def test_plan_fitting_in_a_line_gives_one_line(tmp_path):
    red = opaque_segment(tmp_path / "red.png", (256, 256), RED)
    blue = opaque_segment(tmp_path / "blue.png", (600, 200), BLUE)
    left, _, right, _ = _font().getbbox("lu", anchor="lm")

    image = compose([red, TextSegment("lu"), blue])

    assert image.height == IMAGE_HEIGHT + 2 * MARGIN
    assert image.width == 160 + (right - left) + 240 + 2 * GAP + 2 * MARGIN


def test_plan_wider_than_a_line_is_wrapped_greedily(tmp_path):
    # Tiles of 240 and 160 px: the first five and their gaps fill exactly the
    # 1136 px of a line.
    plan = [
        opaque_segment(
            tmp_path / f"{index}.png", (600, 400) if index % 2 == 0 else (100, 100), RED
        )
        for index in range(12)
    ]

    image = compose(plan)

    lines = layout(image)
    assert [len(tiles) for _, tiles in lines] == [5, 5, 2]
    assert image.width <= MAX_WIDTH
    assert image.height == 3 * IMAGE_HEIGHT + 2 * LINE_GAP + 2 * MARGIN
    for (_, tiles), (_, next_tiles) in itertools.pairwise(lines):
        next_left, next_right = next_tiles[0]
        width = tiles[-1][1] - tiles[0][0]
        assert width + GAP + (next_right - next_left) > MAX_LINE_WIDTH


def test_lines_are_read_left_to_right_then_top_to_bottom(tmp_path):
    colors = [RED, GREEN, BLUE, YELLOW, MAGENTA, CYAN]
    plan = [
        opaque_segment(tmp_path / f"{index}.png", (600, 400), color)
        for index, color in enumerate(colors)
    ]

    image = compose(plan)

    lines = layout(image)
    assert len(lines) == 2
    assert [
        image.getpixel(((left + right) // 2, (top + bottom) // 2))
        for (top, bottom), tiles in lines
        for left, right in tiles
    ] == colors


def test_lines_are_centred_with_regular_gaps(tmp_path):
    # Four tiles of 240 px make a line of 1032 px; the last tile, 161 px wide,
    # leaves an odd space to share on its own line.
    plan = [
        opaque_segment(tmp_path / f"{index}.png", (600, 400), RED) for index in range(4)
    ]
    plan.append(opaque_segment(tmp_path / "last.png", (161, 160), BLUE))

    image = compose(plan)

    lines = layout(image)
    assert [len(tiles) for _, tiles in lines] == [4, 1]
    for _, tiles in lines:
        assert abs(tiles[0][0] - (image.width - tiles[-1][1])) <= 1
        for (_, right), (left, _) in itertools.pairwise(tiles):
            assert left - right == GAP
    ((_, first_bottom), _), ((second_top, _), _) = lines
    assert second_top - first_bottom == LINE_GAP


def test_transparent_margins_are_cropped(tmp_path):
    content = Image.new("RGBA", (60, 40), (*RED, 255))
    content.paste((*BLUE, 255), (30, 0, 60, 40))
    cropped_path = tmp_path / "cropped.png"
    content.save(cropped_path)
    padded = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    padded.paste(content, (100, 50))
    padded_path = tmp_path / "padded.png"
    padded.save(padded_path)
    expected = compose([ImageSegment(cropped_path)])

    image = compose([ImageSegment(padded_path)])

    assert image.size == expected.size
    assert image.tobytes() == expected.tobytes()


@pytest.mark.parametrize(
    ("source", "rendered"),
    [
        ((100, 100), (160, 160)),
        ((512, 512), (160, 160)),
        ((600, 200), (240, 80)),
        ((100, 400), (40, 160)),
    ],
)
def test_image_is_scaled_into_its_box_and_centred_vertically(
    tmp_path, source, rendered
):
    segment = opaque_segment(tmp_path / "image.png", source, RED)
    width, height = rendered
    top = MARGIN + (IMAGE_HEIGHT - height) // 2

    image = compose([segment])

    assert image.size == (width + 2 * MARGIN, IMAGE_HEIGHT + 2 * MARGIN)
    assert ink(image).getbbox() == (MARGIN, top, MARGIN + width, top + height)


def test_fully_transparent_image_takes_an_empty_square(tmp_path):
    path = tmp_path / "empty.png"
    Image.new("RGBA", (100, 50), (0, 0, 0, 0)).save(path)

    image = compose([ImageSegment(path)])

    assert image.size == (IMAGE_HEIGHT + 2 * MARGIN, IMAGE_HEIGHT + 2 * MARGIN)
    assert ink(image).getbbox() is None


def test_text_wider_than_a_line_takes_a_line_of_its_own():
    left, _, right, _ = _font().getbbox(LONG_TEXT, anchor="lm")
    assert right - left > MAX_LINE_WIDTH

    image = compose([TextSegment("lu"), TextSegment(LONG_TEXT), TextSegment("lu")])

    assert image.width <= MAX_WIDTH
    assert image.height == 3 * IMAGE_HEIGHT + 2 * LINE_GAP + 2 * MARGIN


def test_text_wider_than_a_line_is_scaled_down_with_its_proportions():
    left, top, right, bottom = _font().getbbox(LONG_TEXT, anchor="lm")
    expected_height = (bottom - top) * MAX_LINE_WIDTH / (right - left)

    image = compose([TextSegment(LONG_TEXT)])

    ink_left, ink_top, ink_right, ink_bottom = ink(image).getbbox()
    assert image.width <= MAX_WIDTH
    assert ink_right - ink_left <= MAX_LINE_WIDTH
    assert abs(ink_bottom - ink_top - expected_height) <= 2


def test_extra_text_segment_makes_image_wider_with_same_height():
    shorter = compose([TextSegment("jé"), TextSegment("lu")])
    longer = compose([TextSegment("jé"), TextSegment("lu"), TextSegment("pa")])

    assert longer.width > shorter.width
    assert longer.height == shorter.height


@pytest.mark.parametrize("letter", [*string.ascii_lowercase, "é", "è"])
def test_font_has_own_glyph_for_letter(letter):
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    missing = font.getmask(MISSING_GLYPH)

    mask = font.getmask(letter)

    assert (mask.size, bytes(mask)) != (missing.size, bytes(missing))


def test_empty_plan_is_refused():
    with pytest.raises(CompositionError, match="vide"):
        compose([])


def test_missing_image_error_names_the_file(tmp_path):
    path = tmp_path / "missing.png"

    with pytest.raises(CompositionError) as error:
        compose([ImageSegment(path)])

    assert str(path) in str(error.value)


def test_unreadable_image_error_names_the_file(tmp_path):
    path = tmp_path / "broken.png"
    path.write_bytes(b"not an image")

    with pytest.raises(CompositionError, match="illisible") as error:
        compose([ImageSegment(path)])

    assert str(path) in str(error.value)


def test_font_is_found_from_another_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    _font.cache_clear()

    image = compose([TextSegment("lu")])

    assert FONT_PATH.is_file()
    assert ink(image).getbbox() is not None
