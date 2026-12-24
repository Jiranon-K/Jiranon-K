import cv2
import numpy as np
from PIL import Image, ImageDraw


def remove_green(image, foliage=False):
    pixels = np.asarray(image.convert("RGB")).astype(np.float32)
    red, green, blue = pixels[..., 0], pixels[..., 1], pixels[..., 2]
    alpha = np.clip(1 - (green - np.maximum(red, blue) - 70) / 110, 0, 1)
    excess = green - np.maximum(red, blue)
    rim = cv2.dilate((alpha < 0.5).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0
    spill = np.zeros_like(rim) if foliage else rim & (excess > -14) & (green < 175) & (blue < green * 0.8)
    inner = cv2.erode(((alpha > 0.97) & ~spill).astype(np.uint8), np.ones((3, 3), np.uint8))
    _, labels = cv2.distanceTransformWithLabels(1 - inner, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    nearest = np.zeros((labels.max() + 1, 3), np.float32)
    nearest[labels[inner > 0]] = pixels[inner > 0]
    colour = np.where((inner > 0)[..., None], pixels, nearest[labels])
    body = cv2.erode((alpha > 0.97).astype(np.uint8), np.ones((3, 3), np.uint8))
    soft = np.minimum(alpha, cv2.GaussianBlur(body.astype(np.float32), (0, 0), 0.9) * 1.6)
    return Image.fromarray(np.dstack([colour, np.clip(soft, 0, 1) * 255]).astype(np.uint8), "RGBA")


def rounded(size, radius, inset=6):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((inset, inset, size[0] - inset - 1, size[1] - inset - 1), radius, fill=255)
    return np.asarray(mask)


def pieces(image, smallest=2500):
    pixels = np.asarray(image)
    mask = cv2.dilate((pixels[..., 3] > 40).astype(np.uint8), np.ones((3, 3), np.uint8))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    found = []
    for index in range(1, count):
        left, top, width, height, area = (int(value) for value in stats[index])
        if area < smallest:
            continue
        window = np.s_[top:top + height, left:left + width]
        crop = pixels[window].copy()
        crop[..., 3] = np.where(labels[window] == index, crop[..., 3], 0)
        found.append((left, top, Image.fromarray(crop, "RGBA")))
    return found


def polygon(size, points, feather=1.0):
    mask = np.zeros((size[1], size[0]), np.uint8)
    cv2.fillPoly(mask, [np.array(points, np.int32)], 255, cv2.LINE_AA)
    return cv2.GaussianBlur(mask, (0, 0), feather)


def oval(size, centre, radii, angle=0, feather=1.0):
    mask = np.zeros((size[1], size[0]), np.uint8)
    cv2.ellipse(mask, centre, radii, angle, 0, 360, 255, -1, cv2.LINE_AA)
    return cv2.GaussianBlur(mask, (0, 0), feather)


def lift(image, mask):
    pixels = np.asarray(image).copy()
    pixels[..., 3] = (pixels[..., 3].astype(np.float32) * mask / 255).astype(np.uint8)
    return Image.fromarray(pixels, "RGBA")


def heal(image, mask, radius=6):
    pixels = np.asarray(image).copy()
    hole = cv2.dilate((mask > 12).astype(np.uint8), np.ones((3, 3), np.uint8))
    pixels[..., :3] = cv2.inpaint(pixels[..., :3], hole, radius, cv2.INPAINT_TELEA)
    return Image.fromarray(pixels, "RGBA")


def cut_away(image, mask, keep=None):
    pixels = np.asarray(image).copy()
    inside = mask.astype(np.float32) / 255
    if keep is not None:
        filled = heal(image, mask)
        band = keep.astype(np.float32) / 255
        pixels[..., :3] = np.where((inside > 0.05)[..., None], np.asarray(filled)[..., :3], pixels[..., :3])
        inside = inside * (1 - band)
    pixels[..., 3] = (pixels[..., 3] * (1 - inside)).astype(np.uint8)
    return Image.fromarray(pixels, "RGBA")


def repaint(image, points, sample, feather=1.0):
    pixels = np.asarray(image).copy().astype(np.float32)
    left, top, right, bottom = sample
    colour = np.median(pixels[top:bottom, left:right, :3].reshape(-1, 3), axis=0)
    grain = np.random.default_rng(3).normal(0, 1, pixels.shape[:2]).astype(np.float32)
    grain = cv2.GaussianBlur(grain, (0, 0), sigmaX=5, sigmaY=1.4)
    grain *= 3.2 / grain.std()
    amount = (polygon(image.size, points, feather).astype(np.float32) / 255)[..., None]
    pixels[..., :3] = pixels[..., :3] * (1 - amount) + np.clip(colour + grain[..., None], 0, 255) * amount
    return Image.fromarray(pixels.astype(np.uint8), "RGBA")
