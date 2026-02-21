import ansel
import numpy as np
import random
import colors
import math
ansel.initialize()


def neg(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            new_pix = ansel.Pixel((255 - pix.get_red(), 255 - pix.get_green(), 255 - pix.get_blue()))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def remove_red(img):
    # Pull the width and height from img.
    # The new image will have the same dimensions.
    w, h = img.width, img.height
    # Now create a new image.
    # In the for loops that follow,
    # we will place pixels in this new image.
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)  # Pull a pixel from img.
            new_pix = ansel.Pixel((0, pix.get_green(), pix.get_blue()))  # Create a new pixel.
            new_img.set_pixel(new_pix, col, row)  # Insert the new pixel in new_img.
    return new_img


def remove_green(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            new_pix = ansel.Pixel((pix.get_red(), 0, pix.get_blue()))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def remove_blue(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            new_pix = ansel.Pixel((pix.get_red(), pix.get_green(), 0))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def grayscale(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            avg = (int(pix.get_blue()) + int(pix.get_green()) + int(pix.get_red())) / 3
            new_pix = ansel.Pixel((avg, avg, avg))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def bw(ig):
    img = grayscale(ig)
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            white = int(pix.get_red() > 122) * 255
            new_pix = ansel.Pixel((white, white, white))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def sepia(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            r, g, b = pix.get_red(), pix.get_green(), pix.get_blue()
            newred = min(255, r * 0.393 + g * 0.769 + b * 0.189)
            newgreen = min(255, r * 0.349 + g * 0.686 + b * 0.168)
            newblue = min(255, r * 0.272 + g * 0.534 + b * 0.131)
            new_pix = ansel.Pixel((newred, newgreen, newblue))
            new_img.set_pixel(new_pix, col, row)
    return new_img


def noise(img):
    w, h = img.width, img.height
    new_img = ansel.Image(img.name, load = False, width = w, height = h)
    for x in range(w):
        for y in range(h):
            color = random.random() * 255
            new_img.set_pixel(ansel.Pixel((color, color, color)), x, y)
    return new_img


def dbl(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w * 2, height = h * 2, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            r, g, b = pix.get_red(), pix.get_green(), pix.get_blue()
            new_pix = ansel.Pixel((r, g, b))
            new_img.set_pixel(new_pix, col * 2, row * 2)
            new_img.set_pixel(new_pix, col * 2, row * 2 + 1)
            new_img.set_pixel(new_pix, col * 2 + 1, row * 2)
            new_img.set_pixel(new_pix, col * 2 + 1, row * 2 + 1)
    return new_img


SOBEL_HORIZONTAL = np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1]])
SOBEL_VERTICAL = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]])
def sobel_edge(img):
    gimg = ansel.Image(img.name, color = colors.BLACK, width = img.width, height = img.height)
    gimg.pix_array = img.pix_array.copy()
    img = grayscale(img)

    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    pix_arr = img.pix_array

    for i in range(w - 2):
        for j in range(h - 2):
            slice_ = pix_arr[i:i + 3, j:j + 3, 0]
            X = np.sum(np.multiply(SOBEL_HORIZONTAL, slice_))
            Y = np.sum(np.multiply(SOBEL_VERTICAL, slice_))
            hypotenuse = (X ** 2 + Y ** 2) ** 0.5
            color = hypotenuse

            opacity = color / 255
            curr = gimg.get_pixel(i + 1, j + 1)
            gimg.set_pixel(ansel.Pixel((
                255 * opacity + (1 - opacity) * curr.get_red(), 
                255 * opacity + (1 - opacity) * curr.get_green(), 
                255 * opacity + (1 - opacity) * curr.get_blue()
            )), i + 1, j + 1)

            pix = ansel.Pixel((color, color, color))
            new_img.set_pixel(pix, i + 1, j + 1)
        gimg.draw()

    return new_img


def tile(img):
    img = halv(img)
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False,width = 2 * w, height = 2 * h, color = colors.BLACK)

    for x in range(w):
        for y in range(h):
            pix = img.get_pixel(x, y)
            new_img.set_pixel(pix, x, y)
            new_img.set_pixel(pix, x + w, y)
            new_img.set_pixel(pix, x + w, y + h)
            new_img.set_pixel(pix, x, y + h)
    return new_img


def bit8(img):
    w, h = img.width, img.height
    rg8 = 256 // 7
    b8  = 256 // 3
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    s = 8
    for col in range(w // s):
        for row in range(h // s):
            pix = img.get_pixel(col * s, row * s)
            r = pix.get_red() // rg8 * rg8
            g = pix.get_green() // rg8 * rg8
            b = pix.get_blue() // b8 * b8
            new_pix = ansel.Pixel((r, g, b))
            for i in range(s):
                for j in range(s):
                    new_img.set_pixel(new_pix, col * s + i, row * s + j)
    return new_img


GAUSS_SIZE = 6
GAUSS_HALF = GAUSS_SIZE // 2
GAUSS_CENTER = (GAUSS_SIZE / 2, GAUSS_SIZE / 2)
GAUSS_KERNEL = np.array([
    np.array([
        (((x - GAUSS_CENTER[0]) ** 2 + (y - GAUSS_CENTER[1]) ** 2) ** 0.5) / GAUSS_SIZE * 2
        for x in range(GAUSS_SIZE)
    ])
    for y in range(GAUSS_SIZE)
])
GAUSS_SQUARE = GAUSS_SIZE * GAUSS_SIZE
def gauss(img):
    gimg = ansel.Image(img.name, color = colors.BLACK, width = img.width, height = img.height)
    gimg.pix_array = img.pix_array.copy()

    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    pix_arr = img.pix_array
    
    for i in range(w + 1 - GAUSS_SIZE):
        for j in range(h + 1 - GAUSS_SIZE):
            slice_ = pix_arr[i:i + GAUSS_SIZE, j:j + GAUSS_SIZE]
            
            red = np.sum(np.multiply(slice_[:, :, 0], GAUSS_KERNEL)) / GAUSS_SQUARE
            green = np.sum(np.multiply(slice_[:, :, 1], GAUSS_KERNEL)) / GAUSS_SQUARE
            blue = np.sum(np.multiply(slice_[:, :, 2], GAUSS_KERNEL)) / GAUSS_SQUARE

            new_img.set_pixel(ansel.Pixel((red, green, blue)), i + GAUSS_HALF, j + GAUSS_HALF)

            gimg.set_pixel(ansel.Pixel((red, green, blue)), i + GAUSS_HALF, j + GAUSS_HALF)
        gimg.draw()

    return new_img


def resize(img, scale):
    w, h = img.width, img.height
    nw, nh = math.floor(w * scale), math.floor(h * scale)
    new_img = ansel.Image(name = img.name, load = False, width = nw, height = nh, color = colors.BLACK)
    for x in range(nw):
        approxx = int(x // scale)
        for y in range(nh):
            approxy = int(y // scale)
            new_img.set_pixel(img.get_pixel(approxx, approxy), x, y)
    return new_img


def aa(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w, height = h, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            surr = 0
            cor = [
                (1, 0),
                (1, 1),
                (0, 1),
                (-1, 1),
                (-1, 0),
                (-1, -1),
                (0, -1),
                (1, -1),
                (0, 0)
            ]

            r = 0
            g = 0
            b = 0

            for p in cor:
                if not (0 <= p[0] + col < w and 0 <= p[1] + row < h):
                    continue
                pix = img.get_pixel(col + p[0], row + p[1])

                r += pix.get_red()
                g += pix.get_green()
                b += pix.get_blue()

                surr += 1

            r /= surr
            g /= surr
            b /= surr
            new_pix = ansel.Pixel((r, g, b))
            new_img.set_pixel(new_pix, col, row)
    return new_img



def halv(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = w // 2, height = h // 2, color = colors.BLACK)
    for col in range(w // 2):
        for row in range(h // 2):
            r, g, b = 0, 0, 0
            for i in range(4):
                pix = img.get_pixel(col * 2 + i % 2, row * 2 + int(i >= 2))
                r += pix.get_red()
                g += pix.get_green()
                b += pix.get_blue()
            r /= 4
            g /= 4
            b /= 4
            new_pix = ansel.Pixel((r, g, b))
            new_img.set_pixel(new_pix, col, row)
    return new_img



# Insert a function for each filter described in the
# Instructions for the Image Filter Project.
# remove_green and remove_blue should take you only a few seconds: copy, paste, make a few small changes.


def cw(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = h, height = w, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            new_pix = ansel.Pixel((pix.get_red(), pix.get_green(), pix.get_blue()))
            new_img.set_pixel(new_pix, row, w - col - 1)
    return new_img


def ccw(img):
    w, h = img.width, img.height
    new_img = ansel.Image(name = img.name, load = False, width = h, height = w, color = colors.BLACK)
    for col in range(w):
        for row in range(h):
            pix = img.get_pixel(col, row)
            new_pix = ansel.Pixel((pix.get_red(), pix.get_green(), pix.get_blue()))
            new_img.set_pixel(new_pix, h - row - 1, col)
    return new_img


"""

123
456
789

741
852
963

147
258
369

"""

def CLI(init=None):
    while init == None:
        # load initial image
        img_name = input("Name of image to load (include extension): ")
        try:
            img = ansel.Image(name = img_name, load = True)
            break
        except:
            print('Image cannot be loaded.')
    if init != None:
        img = ansel.Image(name = init, load = True)
    img.draw()
    history = [img]
    undo_history = [img]
    lastsave = img

    while True:
        # solicit commands from user
        command = input("Give me your command, oh my master: ")
        if command == 'load':
            img_name = input("Name of image to load (include extension): ")
            try:
                img = ansel.Image(name = img_name, load = True)
                img.draw()
            except:
                print('Image cannot be loaded.')
        elif command == 'save':
            yn = input("Are you sure? y/n: ").lower()
            if yn == "y":
                img.save()
                lastsave = img
        elif command == 'saveas':
            yn = input("Are you sure? y/n: ").lower()
            if yn == "y":
                newname = input("Name me (include extension): ")
                img.save_as(newname)
                lastsave = img
        elif command == 'rr':
            img = remove_red(img)
            img.draw()
        elif command == 'rg':
            img = remove_green(img)
            img.draw()
        elif command.startswith('resize '):
            args = command[7:]
            try:
                scale = int(args) / 100
                img = resize(img, scale)
                img.draw()
            except ValueError:
                print("Invalid number!")
        elif command == 'rb':
            img = remove_blue(img)
            img.draw()
        elif command == 'cw':
            img = cw(img)
            img.draw()
        elif command == 'ccw':
            img = ccw(img)
            img.draw()
        elif command == 'undo':
            if len(history) >= 2:
                undo_history.append(img)
                img = history[-2]
                img.draw()
                history = history[:-2]
        elif command == 'grey':
            img = grayscale(img)
            img.draw()
        elif command == 'bw':
            img = bw(img)
            img.draw()
        elif command == 'sepia':
            img = sepia(img)
            img.draw()
        elif command == 'redo':
            if len(undo_history):
                img = undo_history[-1]
                img.draw()
                undo_history = undo_history[:-1]
        elif command == 'double':
            img = dbl(img)
            img.draw()
        elif command == 'half':
            img = halv(img)
            img.draw()
        elif command == '8-bit':
            img = bit8(img)
            img.draw()
        elif command == 'gauss':
            img = gauss(img)
            img.draw()
        elif command == 'aa':
            img = aa(img)
            img.draw()
        elif command == 'sobel':
            img = sobel_edge(img)
            img.draw()
        elif command == 'noise':
            img = noise(img)
            img.draw()
        elif command == 'tile':
            img = tile(img)
            img.draw()
        elif command == 'curl':
            for _ in range(5):
                img = sobel_edge(img)
            for _ in range(10):
                img = gauss(img)
            img.draw()
        elif command == 'neg':
            img = neg(img)
            img.draw()
        elif command == 'help':
            print("""
Interactions:
    help - Displays this!
    undo - Goes back 1 move in history
    redo - Goes back 1 undo
    save - Saves the image
    saveas - Saves the image under a new name
    quit - Exits the program safely


Filters:
    tile - Tiles the image 4 times
    double - Doubles the image size
    half - Halves the image size
    8-bit - Converts the image to an 8-bit image
    sepia - Applies the sepia filter to the image
    bw - Makes the image black and white
    grey - Makes the image grAyscale
    rr - Removes all red   from the image
    g -             green
    b -             blue
    aa - Apply anti-aliasing to the image
    cw - Rotate the image clockwise
    ccw - Rotate the image counter-clockwise
    gauss - Gaussian blur (creative)
    sobel - Applies sobel edge detection
    neg - Photonegative
        """)
        # Insert all the other commands - "rg", "rb", "grey", "bw", etc.
        elif command == 'quit':
            if img != lastsave:
                y = input("you haven't saved dum dum. are you sure? y/n: ").lower()
                if y == "y":
                    break
            else:
                break
        else:
            print("I don't recognize that command.")
        history.append(img)

CLI()

ansel.quit()