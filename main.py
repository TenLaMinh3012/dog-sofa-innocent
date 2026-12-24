"""Draw a dog pretending it never touched the sofa cushion. PIL only.

Scene: a torn sofa cushion spills white stuffing on the right, while
the dog sits as far left as possible, nose pointed away, wearing its
most innocent expression. One tuft of stuffing on its head gives the
whole performance away.
"""

import os

from PIL import Image, ImageDraw

W, H = 1024, 1024
img = Image.new("RGB", (W, H), (245, 238, 225))
d = ImageDraw.Draw(img)

# Wall and floor: warm room tones so the blue sofa pops.
d.rectangle([0, 700, W, H], fill=(210, 180, 145))

# Sofa base and backrest.
d.rounded_rectangle([120, 430, 900, 760], 40, fill=(90, 130, 170))
d.rounded_rectangle([120, 360, 900, 560], 40, fill=(105, 145, 185))

# The victim: a torn cushion with stuffing escaping in soft blobs.
d.rounded_rectangle([520, 470, 860, 700], 30, fill=(120, 160, 200))
for x, y, r in [(640, 560, 46), (700, 600, 38), (600, 620, 34),
                (740, 550, 30), (670, 520, 28)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 245))

# A trail of smaller tufts leading from the cushion toward the dog.
for x, y, r in [(500, 690, 20), (450, 720, 16), (405, 700, 13)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 245))

# The suspect: sitting far left, looking away with great commitment.
d.ellipse([170, 560, 380, 800], fill=(196, 140, 80))           # body
d.ellipse([205, 400, 375, 575], fill=(210, 155, 95))           # head
d.polygon([(225, 430), (185, 330), (275, 395)], fill=(150, 100, 55))  # ear
d.polygon([(350, 430), (390, 330), (300, 395)], fill=(150, 100, 55))  # ear
d.ellipse([255, 465, 285, 495], fill=(40, 30, 25))             # eye, glancing away
d.ellipse([205, 520, 245, 550], fill=(60, 40, 35))             # nose pointed away
d.arc([240, 500, 330, 575], 20, 130, fill=(90, 60, 40), width=6)  # innocent mouth

# Front paw tucked neatly under the body, as if it never moved.
d.ellipse([210, 770, 320, 825], fill=(180, 125, 70))

# The evidence: one white stuffing tuft stuck right on the dog's head.
d.ellipse([285, 375, 345, 420], fill=(255, 252, 245))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
