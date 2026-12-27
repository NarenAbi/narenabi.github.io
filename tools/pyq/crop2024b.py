# Crops the figures of q2024b.py from the 300-dpi scans into fig2024b/qNNN.png.
import sys
from PIL import Image
exec(open('q2024b.py').read())
P = sys.argv[1]; s = Image.open(P+'hi-01.png').width/826.7
for i, q in enumerate(Q, 1):
    if not q['fig']: continue
    pg, x0, y0, x1, y1 = q['fig']
    c = Image.open(P + 'hi-%02d.png' % pg).convert('L').crop((int(x0*s), int(y0*s), int(x1*s), int(y1*s)))
    c = c.resize((c.width//2, c.height//2), Image.LANCZOS).point(lambda v: 255 if v > 170 else v)
    c.save('fig2024b/q%03d.png' % i, optimize=True)
