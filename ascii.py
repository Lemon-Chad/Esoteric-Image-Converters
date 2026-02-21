from PIL import Image, ImageDraw, ImageFont

img = Image.open('img.png')
bw = img.convert('LA')

classic = ' .:-=+*#%@'
braille = '⠀⠂⠅⠋⠝⠏⠟⠯⠷⠻⠽⠿'

depth = list(reversed([
  char for char in classic
]))

rgb = bw.convert('RGB')

out = ''
from math import floor
print(img.height)
for y in range(img.height):
  for x in range(img.width):
    ind = floor((rgb.getpixel((x, y))[0] / 255) * (len(depth) - 1))
    char = depth[ind]
    out += char + char
  out += '\n'
open('out', 'w+').write(out)
image = Image.new('RGB', (img.width, img.height), (255, 255, 255))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype('AGENCYR.TTF', 25)
draw.text((28, 36), "Hello world", fill=(255, 0, 0))
image.show()
image.save("out.png")
