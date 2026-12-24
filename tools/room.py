from PIL import Image, ImageChops

from cutout import lift, remove_green, rounded
from kit import data_uri

FRAME = (226, 18, 1546, 516)
CORNER = 200


def stretch_frame(image, width, height):
    corner = round(CORNER * height / image.height)
    small = image.resize((round(image.width * height / image.height), height), Image.LANCZOS)
    left = small.crop((0, 0, corner, height))
    right = small.crop((small.width - corner, 0, small.width, height))
    middle = small.crop((corner, 0, small.width - corner, height)).resize((width - 2 * corner, height), Image.LANCZOS)
    result = Image.new("RGBA", (width, height))
    result.paste(left, (0, 0))
    result.paste(middle, (corner, 0))
    result.paste(right, (width - corner, 0))
    return result


def framed_room(art, size, box, seat=None, quality=80):
    left, top, width, height = box
    source = Image.open(art / "train/carriage.png").convert("RGB")
    room = Image.new("RGBA", size)
    room.paste(source.crop((0, 0, 800, 530)).resize(size if seat is None else (size[0], seat + 7), Image.LANCZOS), (0, 0))
    if seat is not None:
        room.paste(source.crop((330, 540, 330 + size[0], 887)), (0, seat))
    frame = remove_green(Image.open(art / "train/carriage-night.png")).crop(FRAME)
    shape = rounded(frame.size, 138, 7)
    solid = lift(Image.new("RGBA", frame.size, (0, 0, 0, 255)), shape)
    frame, solid = (stretch_frame(part, width, height) for part in (lift(frame, shape), solid))
    hole = Image.new("L", size, 0)
    hole.paste(solid.getchannel("A"), (left, top))
    room.putalpha(ImageChops.subtract(room.getchannel("A"), hole))
    room.alpha_composite(frame, (left, top))
    return f'<image width="{size[0]}" height="{size[1]}" href="{data_uri(room, quality)}"/>'
