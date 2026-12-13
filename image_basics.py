

from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps


# Read the image path supplied after the script name.
if len(sys.argv) != 2:
    raise SystemExit('Usage: python image_basics.py "path/to/sample.jpg"')

image_path = Path(sys.argv[1])
if not image_path.is_file():
    raise SystemExit(f"Image not found: {image_path.resolve()}")

# Respect the photo's orientation metadata, then use three RGB channels.
with Image.open(image_path) as source:
    image = ImageOps.exif_transpose(source).convert("RGB")

# Pillow uses (width, height); this NumPy array uses (height, width, channels).
width, height = image.size
pixels = np.array(image)

print("Pixel at x=50, y=100:", pixels[100, 50])
print("Its red value:", pixels[100, 50, 0])

print("Image mode:", image.mode)
print("Pillow size (width, height):", image.size)
print("NumPy shape (height, width, channels):", pixels.shape)
print("Pixel data type:", pixels.dtype)

# Array indexing is [row, column], or [y, x].
x = width // 2
y = height // 2
print(f"Center pixel at x={x}, y={y} (RGB):", pixels[y, x].tolist())

# Keep approximately the middle half of the width and of the height.
crop_width = max(1, width // 2)
crop_height = max(1, height // 2)
left = (width - crop_width) // 2
top = (height - crop_height) // 2
right = left + crop_width
bottom = top + crop_height

crop_box = (left, top, right, bottom)
cropped = image.crop(crop_box)

# Save beside this script in an outputs folder, preserving the input file.
output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(exist_ok=True)
output_path = output_dir / "center_crop.png"
cropped.save(output_path)

print("Crop box (left, top, right, bottom):", crop_box)
print("Crop size (width, height):", cropped.size)
print("Saved crop:", output_path) 

# Resize the full image while keeping its proportions.
target_width = 200
target_height = max(1, round(height * target_width / width))

resized = image.resize(
    (target_width, target_height),
    resample=Image.Resampling.LANCZOS,
)

resized_path = output_dir / "resized_full.png"
resized.save(resized_path)

print("Resized size (width, height):", resized.size)
print("Resized array shape:", np.array(resized).shape)
print("Saved resized image:", resized_path)

# Convert the original image's pixel values to float32 and scale to 0-1.
scaled_pixels = pixels.astype(np.float32) / 255.0

print("Original pixel:", pixels[100, 50])
print("Scaled pixel:", scaled_pixels[100, 50])

print("Original data type:", pixels.dtype)
print("Scaled data type:", scaled_pixels.dtype)

print("Scaled array shape:", scaled_pixels.shape)
print("Smallest scaled value:", scaled_pixels.min())
print("Largest scaled value:", scaled_pixels.max())