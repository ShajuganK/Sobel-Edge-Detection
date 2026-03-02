import numpy as np
from PIL import Image, ImageOps

# ================================
# USER SETTINGS
# ================================

INPUT_IMAGE_PATH = "tiger.jpg"   # <-- Set your image path here
W = 256                          # Output width
H = 256                          # Output height

# ================================
# FILE WRITING FUNCTIONS
# ================================

def write_pgm_ascii(path, data):
    h, w = data.shape
    with open(path, "w") as f:
        f.write("P2\n")
        f.write(f"{w} {h}\n")
        f.write("255\n")
        for y in range(h):
            f.write(" ".join(str(int(v)) for v in data[y]) + "\n")

def write_hex(path, data):
    with open(path, "w") as f:
        for v in data.flatten():
            f.write(f"{int(v):02x}\n")

# ================================
# MAIN PROCESS
# ================================

def main():

    print("Loading image from:", INPUT_IMAGE_PATH)

    # Load image
    img = Image.open(INPUT_IMAGE_PATH)

    # Convert to grayscale
    gray = ImageOps.grayscale(img)

    # Center crop to square
    w, h = gray.size
    side = min(w, h)

    left = (w - side) // 2
    top = (h - side) // 2

    gray = gray.crop((left, top, left + side, top + side))

    # Resize to fixed size
    gray = gray.resize((W, H), Image.Resampling.LANCZOS)

    # Convert to numpy array
    arr = np.array(gray, dtype=np.uint8)

    # Sobel kernels
    gx_k = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=np.int32)

    gy_k = np.array([
        [ 1, 2, 1],
        [ 0, 0, 0],
        [-1,-2,-1]
    ], dtype=np.int32)

    # Pad image
    pad = np.pad(arr, ((1,1),(1,1)), mode="edge").astype(np.int32)

    # Output array
    out = np.zeros_like(arr, dtype=np.uint8)

    # Sobel calculation
    for y in range(H):
        for x in range(W):

            window = pad[y:y+3, x:x+3]

            gx = int(np.sum(window * gx_k))
            gy = int(np.sum(window * gy_k))

            mag = abs(gx) + abs(gy)

            if mag > 255:
                mag = 255

            out[y, x] = mag

    # Save outputs
    gray.save("test_image_grayscale.png")
    Image.fromarray(out).save("reference_output.png")

    write_pgm_ascii("test_image.pgm", arr)
    write_pgm_ascii("reference_output.pgm", out)

    write_hex("test_image.hex", arr)
    write_hex("reference_output.hex", out)

    print("Reference files generated successfully!")
    print("Files created:")
    print("- test_image.hex")
    print("- reference_output.hex")
    print("- test_image.pgm")
    print("- reference_output.pgm")
    print("- reference_output.png")


# ================================
# RUN
# ================================

if __name__ == "__main__":
    main()
