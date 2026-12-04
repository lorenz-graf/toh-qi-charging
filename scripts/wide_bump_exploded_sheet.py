# Labels for the exploded view (wide_bump_exploded.py's render): title, the two fitting steps, file names, the arrow.
# Usage (from this project's folder): python3 scripts/wide_bump_exploded_sheet.py <render.png> renders/wide-bump-exploded.png
import sys, math
from PIL import Image, ImageDraw, ImageFont
fin, res = sys.argv[1:3]
FB = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
b30, b23 = ImageFont.truetype(FB, 30), ImageFont.truetype(FB, 23)
RED, INK, GREY = (210, 30, 80), (25, 25, 30), (110, 110, 120)
im = Image.open(fin).convert("RGB"); d = ImageDraw.Draw(im)
d.text((40, 42), "Wide bump (orange) into the cover (grey), INSIDE of the cover facing up", fill=INK, font=b30)
for i, l in enumerate(["1. put the bump into the cover's cutout from the inside, roof first",
                       "   (snap beads hold it in the cover, no glue)", "2. put the cover on the phone: it presses the bump's ledge flat"]):
    d.text((40, 94 + 35 * i), l, fill=RED, font=b23)
d.text((40, 199), "model/wide-bump/qi-cover-wide-bump.stl + model/wide-bump/wide-bump.stl", fill=GREY, font=b23)
x, y0, y1 = 700, 560, 720                     # arrow from under the bump down to the cutout
d.line([(x, y0), (x, y1 - 12)], fill=RED, width=4)
d.polygon([(x, y1), (x - 10, y1 - 18), (x + 10, y1 - 18)], fill=RED)
im.save(res)
