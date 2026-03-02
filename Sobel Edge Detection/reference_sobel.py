import sys
import numpy as np
from PIL import Image, ImageOps

W = 256
H = 256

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

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 reference_sobel.py <input_image>")
        sys.exit(1)

    img = Image.open(sys.argv[1])
    gray = ImageOps.grayscale(img)

    # Center-crop to square then resize (keeps test deterministic and small)
    w, h = gray.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    gray = gray.crop((left, top, left + side, top + side)).resize((W, H), Image.Resampling.LANCZOS)

    arr = np.array(gray, dtype=np.uint8)

    gx_k = np.array([[-1,0,1],[-2,0,2],[-1,0,1]], dtype=np.int32)
    gy_k = np.array([[ 1,2,1],[ 0,0,0],[-1,-2,-1]], dtype=np.int32)

    pad = np.pad(arr, ((1,1),(1,1)), mode="edge").astype(np.int32)
    out = np.zeros_like(arr, dtype=np.uint8)

    for y in range(H):
        for x in range(W):
            win = pad[y:y+3, x:x+3]
            gx = int(np.sum(win * gx_k))
            gy = int(np.sum(win * gy_k))
            mag = abs(gx) + abs(gy)
            if mag > 255:
                mag = 255
            out[y, x] = mag

    gray.save("test_image_grayscale.png")
    Image.fromarray(out).save("reference_output.png")
    write_pgm_ascii("test_image.pgm", arr)
    write_pgm_ascii("reference_output.pgm", out)
    write_hex("test_image.hex", arr)
    write_hex("reference_output.hex", out)

    print("Generated reference files.")

if __name__ == "__main__":
    main()
