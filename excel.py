import PIL.Image
import xlwt as exc


def addToHex(hx, it):
  return int(str(int(hx) + it), 16)


def IID(img):
    img = PIL.Image.open(img).convert('P', palette=PIL.Image.ADAPTIVE, colors=48)
    return img.convert("RGB"), img.size


img = IID("img.png")
book = exc.Workbook(style_compression=0)
sheet = book.add_sheet("Pixel Art")

colors = {}
i = 1
for y in range(img[1][0]): 
    sheet.col(y).width = round(640 + i)
    i *= 1.16

for x in range(img[1][1]):
    for y in range(img[1][0]):
        rgb = img[0].getpixel((y, x))
        if rgb not in colors:
            exc.add_palette_colour(f'color_{8+len(colors)}', 8 + len(colors))
            book.set_colour_RGB(8 + len(colors), rgb[0], rgb[1], rgb[2])
            colors[rgb] = exc.easyxf(f'pattern: pattern solid, fore_colour color_{8+len(colors)}')
        sheet.write(x, y, '', colors[rgb])
book.save('PixArt.xls')
