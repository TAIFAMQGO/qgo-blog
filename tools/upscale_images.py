#!/usr/bin/env python3
"""Upscale cover images in img/ to 2x (3072x2048) with Real-ESRGAN for high-quality display.

Soro delivers 1536x1024 WebP covers with visible compression artifacts. This replaces each
cover that is still below 3000 px wide with a clean 2x AI-upscaled WebP (quality 90), keeping
the same file name so index.json and the website need no change. Already-upscaled images are
skipped, so it is safe to run every day.

Needs: pip install torch spandrel pillow numpy  (CPU is fine, ~80 s per image on 2 cores)
Weights are downloaded once from the official Real-ESRGAN GitHub release into ~/.cache/qgo-blog.

Usage: python3 tools/upscale_images.py [slug ...]   (no args = every image that needs it)
"""
import os, sys, time, urllib.request
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEIGHTS_URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth"
WEIGHTS = os.path.expanduser("~/.cache/qgo-blog/RealESRGAN_x2plus.pth")
HD_MIN_WIDTH = 3000


def load_model():
    import torch
    from spandrel import ModelLoader
    if not os.path.exists(WEIGHTS):
        os.makedirs(os.path.dirname(WEIGHTS), exist_ok=True)
        urllib.request.urlretrieve(WEIGHTS_URL, WEIGHTS + ".part")
        os.replace(WEIGHTS + ".part", WEIGHTS)
    torch.set_num_threads(max(1, os.cpu_count() or 1))
    return ModelLoader().load_from_file(WEIGHTS).model.eval()


def upscale(model, src, dst, tile=256, pad=16):
    import torch
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255
    H, W, _ = im.shape
    out = np.zeros((H * 2, W * 2, 3), np.float32)
    t = torch.from_numpy(im).permute(2, 0, 1)[None]
    with torch.inference_mode():
        for y in range(0, H, tile):
            for x in range(0, W, tile):
                y0, x0 = max(y - pad, 0), max(x - pad, 0)
                y1, x1 = min(y + tile + pad, H), min(x + tile + pad, W)
                o = model(t[:, :, y0:y1, x0:x1])[0].permute(1, 2, 0).clamp(0, 1).numpy()
                th, tw = min(tile, H - y), min(tile, W - x)
                out[2 * y:2 * (y + th), 2 * x:2 * (x + tw)] = \
                    o[2 * (y - y0):2 * (y - y0 + th), 2 * (x - x0):2 * (x - x0 + tw)]
    ext = os.path.splitext(dst)[1].lower()
    tmp = dst + ".tmp" + ext
    img = Image.fromarray((out * 255 + 0.5).astype(np.uint8))
    if ext in (".jpg", ".jpeg"):
        img.save(tmp, "JPEG", quality=92, optimize=True)
    elif ext == ".png":
        img.save(tmp, "PNG", optimize=True)
    else:
        img.save(tmp, "WEBP", quality=90, method=6)
    os.replace(tmp, dst)


def main():
    d = os.path.join(ROOT, "img")
    files = sorted(f for f in os.listdir(d) if ".tmp" not in f)
    if len(sys.argv) > 1:
        want = set(sys.argv[1:])
        files = [f for f in files if os.path.splitext(f)[0] in want]
    todo = [f for f in files if Image.open(os.path.join(d, f)).size[0] < HD_MIN_WIDTH]
    print(len(todo), "image(s) to upscale")
    if not todo:
        return
    model = load_model()
    for f in todo:
        t0 = time.time()
        p = os.path.join(d, f)
        upscale(model, p, p)
        print("HD", f, Image.open(p).size, os.path.getsize(p), f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
