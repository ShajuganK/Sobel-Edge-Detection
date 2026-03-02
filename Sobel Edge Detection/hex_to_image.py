import numpy as np
from PIL import Image

# ==========================
# USER SETTINGS
# ==========================

INPUT_HEX_FILE = "output.hex"     # your Verilog output file
OUTPUT_IMAGE = "output_image12.png" # generated image
WIDTH = 256
HEIGHT = 256

# ==========================
# READ HEX FILE
# ==========================

def read_hex_file(path, width, height):

    with open(path, "r") as f:
        lines = f.readlines()

    # convert hex strings to integers
    pixels = []

    for line in lines:
        line = line.strip()
        if line != "":
            pixels.append(int(line, 16))

    pixels = np.array(pixels, dtype=np.uint8)

    # reshape to image
    image = pixels.reshape((height, width))

    return image


# ==========================
# MAIN
# ==========================

def main():

    print("Reading HEX file:", INPUT_HEX_FILE)

    img_array = read_hex_file(INPUT_HEX_FILE, WIDTH, HEIGHT)

    # create image
    img = Image.fromarray(img_array)

    # save image
    img.save(OUTPUT_IMAGE)

    print("Image generated:", OUTPUT_IMAGE)


# ==========================
# RUN
# ==========================

if __name__ == "__main__":
    main()
