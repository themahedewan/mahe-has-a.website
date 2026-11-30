"""Pure-HTML pixel mosaics, after pinguluk/img-to-html.

Used by site.py for the "pixel pulse" on the project cards: when you hover a
card, its still dissolves into a fine mosaic, then a coarse one, then back.
Those mosaics are real HTML (a CSS grid of tiny <i> cells), not images, so
they scale crisply and the whole effect is just opacity changes.

Same idea as the original (one HTML element per pixel), plus the two
improvements its README lists as TODOs:
  - colors live in shared CSS classes instead of inline styles
  - horizontal runs of the same color merge into one element (grid-column span)
Images are center-cropped to the card ratio and downsampled first, so each
mosaic stays far smaller than one element per source pixel.
"""
from PIL import Image


def mosaic(path, uid, cols=160, ratio=(16, 10), colors=64, merge=True, focus=(0.5, 0.5)):
    """Turn the image at `path` into (css, html) for a cols-wide mosaic.

    uid     id for the mosaic's <div>; its color classes are scoped to it
            (#uid .c3 {...}) so many mosaics can share one page.
    cols    cells across; rows follow from `ratio` (16:10, the card shape).
    colors  palette size. Fewer colors = more same-color runs to merge =
            smaller HTML, and a chunkier, more "digital" look.
    focus   where to keep when cropping to the ratio: (x, y) from 0 to 1,
            (0.5, 0.5) = center. Matches the still's object-position.
    """
    rows = round(cols * ratio[1] / ratio[0])
    im = Image.open(path).convert('RGB')

    # Crop to the card's aspect ratio (the same crop the still gets on the card),
    # so the mosaic lines up exactly with the photo underneath it.
    w, h = im.size
    target = ratio[0] / ratio[1]
    if w / h > target:
        nw = round(h * target); x0 = round((w - nw) * focus[0]); im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = round(w / target); y0 = round((h - nh) * focus[1]); im = im.crop((0, y0, w, y0 + nh))

    # One pixel per cell, then reduce to a small palette (no dithering, so
    # neighboring cells of the same color can merge into one element).
    im = im.resize((cols, rows), Image.LANCZOS)
    q = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = q.getpalette()[:colors * 3]
    px = q.load()

    # Short class names (.c0, .c1, ... in hex) for the colors actually used
    used = sorted({px[x, y] for y in range(rows) for x in range(cols)})
    name = {c: format(i, 'x') for i, c in enumerate(used)}
    css = ''.join(
        f'#{uid} .c{name[c]}{{background:#{pal[c*3]:02x}{pal[c*3+1]:02x}{pal[c*3+2]:02x}}}'
        for c in used)

    # Walk each row left to right; a run of n same-colored cells becomes one
    # <i> that spans n grid columns (--s:n).
    cells = []
    for y in range(rows):
        x = 0
        while x < cols:
            c = px[x, y]; n = 1
            while merge and x + n < cols and px[x + n, y] == c:
                n += 1
            cells.append(f'<i class="c{name[c]}"{f" style=--s:{n}" if n > 1 else ""}></i>')
            x += n
    html = (f'<div class="mosaic" id="{uid}" role="img" style="--cols:{cols};--rows:{rows}">'
            + ''.join(cells) + '</div>')
    return css, html


# Shared layout for every mosaic: a cols x rows grid laid over the card.
# contain:strict tells the browser the grid never affects layout outside
# itself, which keeps thousands of cells cheap.
BASE_CSS = ('.mosaic{display:grid;grid-template-columns:repeat(var(--cols),1fr);'
            'grid-template-rows:repeat(var(--rows),1fr);'
            'position:absolute;inset:0;width:100%;height:100%;contain:strict}'

            '.mosaic i{display:block;grid-column:span var(--s,1)}')


# Try it on its own:  python3 img2html.py photo.jpg out.html [cols]
if __name__ == '__main__':
    import sys
    css, html = mosaic(sys.argv[1], 'demo', cols=int(sys.argv[3]) if len(sys.argv) > 3 else 80)
    open(sys.argv[2], 'w').write(
        f'<!doctype html><meta charset=utf-8><style>{BASE_CSS}{css}'
        '.box{position:relative;width:720px;aspect-ratio:16/10}</style>'
        f'<div class=box>{html}</div>')
    print(len(css) + len(html), 'bytes')
