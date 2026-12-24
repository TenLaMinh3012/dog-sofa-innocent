"""Draw a dog pretending it never touched the sofa cushion. PIL only."""
import os
from PIL import Image, ImageDraw
W, H = 1024, 1024
img = Image.new("RGB", (W, H), (245, 238, 225))
d = ImageDraw.Draw(img)
# wall + floor
d.rectangle([0, 700, W, H], fill=(210, 180, 145))
# sofa
d.rounded_rectangle([120, 430, 900, 760], 40, fill=(90, 130, 170))
d.rounded_rectangle([120, 360, 900, 560], 40, fill=(105, 145, 185))
# torn cushion with stuffing escaping
d.rounded_rectangle([520, 470, 860, 700], 30, fill=(120, 160, 200))
for x, y, r in [(640,560,46),(700,600,38),(600,620,34),(740,550,30),(670,520,28)]:
    d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 252, 245))
# dog sitting far left, looking away innocently
d.ellipse([170, 560, 380, 800], fill=(196, 140, 80))          # body
d.ellipse([205, 400, 375, 575], fill=(210, 155, 95))          # head
d.polygon([(225,430),(185,330),(275,395)], fill=(150, 100, 55))  # ear
d.polygon([(350,430),(390,330),(300,395)], fill=(150, 100, 55))
d.ellipse([255, 465, 285, 495], fill=(40, 30, 25))            # eye glancing away
d.ellipse([205, 520, 245, 550], fill=(60, 40, 35))            # nose pointed away
d.arc([240, 500, 330, 575], 20, 130, fill=(90, 60, 40), width=6)  # innocent mouth
# one white stuffing tuft stuck on the dog's head: the evidence
d.ellipse([285, 375, 345, 420], fill=(255, 252, 245))
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")

# Revised: tightened wording/logic after a second read.
