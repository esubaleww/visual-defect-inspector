# Visual Defect Inspector

A computer-vision learning project for visual defect inspection.

## Completed: image fundamentals

The current script can:

- Open an image and convert it to RGB.
- Inspect its dimensions, array shape, and pixel values.
- Save a center crop.
- Resize the full image while preserving its proportions.
- Convert pixel values to float32 and rescale them to 0–1.

## Environment

- Python 3.14
- Dependencies listed in requirements.txt

## Setup — Windows PowerShell

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the image exercise

Create a data folder and place a JPG image at data/sample.jpg.
Input images are supplied locally and are excluded from Git.

```powershell
.\.venv\Scripts\python.exe .\image_basics.py ".\data\sample.jpg"
```

## Generated images

- outputs/center_crop.png
- outputs/resized_full.png

The script also prints image information and rescaled pixel values.
