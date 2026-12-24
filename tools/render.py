import argparse
import asyncio
import glob
import io
import os
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

BROWSER = sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")))[-1]
FREEZE = "time => { document.documentElement.pauseAnimations(); document.documentElement.setCurrentTime(time / 1000); document.getAnimations().forEach(item => { item.pause(); item.currentTime = time; }); }"


PAINTED = "() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))"


async def capture(svg, times, scale, reduce=False, crop=None, settle=0):
    async with async_playwright() as play:
        browser = await play.chromium.launch(executable_path=BROWSER)
        page = await browser.new_page(device_scale_factor=scale, reduced_motion="reduce" if reduce else "no-preference")
        await page.goto(Path(svg).resolve().as_uri())
        size = await page.evaluate("[document.documentElement.viewBox.baseVal.width, document.documentElement.viewBox.baseVal.height]")
        await page.set_viewport_size({"width": int(size[0]), "height": int(size[1])})
        await page.wait_for_timeout(300)
        frames = []
        for time in times:
            if not reduce:
                await page.evaluate(FREEZE, time)
                await page.evaluate(PAINTED)
                await page.wait_for_timeout(settle)
            shot = await page.screenshot(omit_background=True, **({"clip": crop} if crop else {}))
            frames.append(Image.open(io.BytesIO(shot)).convert("RGBA"))
        await browser.close()
        return frames


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("svg")
    parser.add_argument("out")
    parser.add_argument("--duration", type=int, default=4000)
    parser.add_argument("--fps", type=float, default=15)
    parser.add_argument("--scale", type=float, default=1)
    parser.add_argument("--quality", type=int, default=80)
    parser.add_argument("--still", type=int)
    parser.add_argument("--sheet", type=str)
    args = parser.parse_args()
    if args.still is not None:
        frame = asyncio.run(capture(args.svg, [args.still], args.scale, settle=900))[0]
        frame.save(args.out, quality=args.quality)
        return
    if args.sheet:
        times = [int(value) for value in args.sheet.split(",")]
        frames = asyncio.run(capture(args.svg, times, args.scale, settle=700))
        columns = 2 if len(frames) > 3 else 1
        rows = -(-len(frames) // columns)
        width, height = frames[0].size
        sheet = Image.new("RGB", (width * columns, height * rows), "white")
        for index, frame in enumerate(frames):
            sheet.paste(frame, (index % columns * width, index // columns * height), frame)
        sheet.save(args.out)
        return
    step = 1000 / args.fps
    frames = asyncio.run(capture(args.svg, [round(index * step) for index in range(round(args.duration / step))], args.scale))
    if args.out.endswith(".gif"):
        palette = frames[0].convert("RGB").quantize(256)
        frames = [frame.convert("RGB").quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG) for frame in frames]
        frames[0].save(args.out, save_all=True, append_images=frames[1:], duration=round(step), loop=0, optimize=True)
        return
    frames[0].save(args.out, save_all=True, append_images=frames[1:], duration=round(step), loop=0, quality=args.quality, method=4)


if __name__ == "__main__":
    main()
