"""Makes a 1200x630 share card (LinkedIn, WhatsApp, X) for each essay without a cover image.

Run after scripts/build.mjs, which writes the job list to _site/essays/_og.json.
Needs Pillow:  pip install pillow
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_site')
FONTS = os.path.join(ROOT, '_templates', 'fonts')
W, H, PAD = 1200, 630, 80
INK, BODY, MUTED, PAPER, ACCENT, LINE = '#0F1B2D', '#3F4B5E', '#5A667A', '#F7F9FC', '#2457D6', '#D5DFEF'
LABELS = {'MBA Experience': 'MBA life', 'Book Summary': 'Books'}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if draw.textlength(test, font=fnt) <= width or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def portrait(size):
    src = Image.open(os.path.join(ROOT, 'assets', 'gc-portrait.jpg')).convert('RGB')
    # Head-and-shoulders crop of the portrait (face sits around x=448, y=600 in the 896x1120 photo)
    src = src.crop((318, 495, 578, 755)).resize((size, size), Image.LANCZOS)
    big = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    return src, big.resize((size, size), Image.LANCZOS)


def card(job, face):
    img = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 12), fill=ACCENT)

    label = font('HankenGrotesk-SemiBold.ttf', 24)
    tags = ' · '.join(LABELS.get(t, t) for t in job['tags']).upper() or 'ESSAY'
    d.text((PAD, 74), 'ESSAY  ·  ' + tags, font=label, fill=ACCENT)

    # Largest title size that fits in 3 lines
    for size in (80, 72, 64, 58, 52, 46):
        tf = font('Newsreader-Medium.ttf', size)
        lines = wrap(d, job['title'], tf, W - 2 * PAD)
        if len(lines) <= 3:
            break
    if len(lines) > 3:
        lines = lines[:3]
        while d.textlength(lines[2] + '…', font=tf) > W - 2 * PAD and ' ' in lines[2]:
            lines[2] = lines[2].rsplit(' ', 1)[0]
        lines[2] += '…'
    y, lh = 140, int(size * 1.12)
    for ln in lines:
        d.text((PAD, y), ln, font=tf, fill=INK)
        y += lh

    # Summary under short titles, if there's room above the divider
    if job.get('excerpt') and len(lines) <= 2:
        ef = font('HankenGrotesk-Regular.ttf', 30)
        ex = wrap(d, job['excerpt'], ef, W - 2 * PAD - 80)[:2]
        y += 18
        for ln in ex:
            if y + 40 > 450:
                break
            d.text((PAD, y), ln, font=ef, fill=BODY)
            y += 44

    d.line((PAD, 470, W - PAD, 470), fill=LINE, width=2)
    face_img, mask = face
    img.paste(face_img, (PAD, 500), mask)
    d.text((PAD + 104, 508), 'Gangesh Chawla', font=font('HankenGrotesk-SemiBold.ttf', 30), fill=INK)
    d.text((PAD + 104, 550), 'gangeshchawla.com', font=font('HankenGrotesk-Regular.ttf', 24), fill=MUTED)
    rt = f"{job['readTime']} min read"
    rf = font('HankenGrotesk-Regular.ttf', 24)
    d.text((W - PAD - d.textlength(rt, font=rf), 550), rt, font=rf, fill=BODY)
    return img


def main():
    jobs_file = os.path.join(OUT, 'essays', '_og.json')
    if not os.path.exists(jobs_file):
        sys.exit('Run scripts/build.mjs first')
    jobs = json.load(open(jobs_file))
    face = portrait(84)
    for job in jobs:
        dest = os.path.join(OUT, 'essays', job['slug'], 'og.png')
        card(job, face).save(dest)
        print('Share card:', os.path.relpath(dest, OUT))
    os.remove(jobs_file)


if __name__ == '__main__':
    main()
