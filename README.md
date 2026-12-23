# ASCII Vision — Video to ASCII Art in CMD

Convert a real video into animated ASCII characters and play it directly in the Windows Command Prompt using Python.

## Preview

The program reads a video frame by frame, converts its pixels into grayscale values, maps brightness to ASCII characters, and redraws the result in the terminal to create animation.

## Features

- Plays video as ASCII art in the Windows CMD terminal
- Converts video frames to grayscale
- Maps pixel brightness to character density
- Uses terminal cursor control to update frames
- Adjustable output width and playback timing
- Simple Python implementation using OpenCV

## Requirements

- Python 3
- Windows Command Prompt or a compatible ANSI terminal
- OpenCV

Install OpenCV:

```bash
pip install opencv-python
```

If your script uses NumPy for image enhancement, install it too:

```bash
pip install numpy
```

## Setup

1. Clone or download this project.
2. Place your video in the project folder.
3. Rename it to `video.mp4`, or update the filename in the Python script.
4. Install the required packages.

## Run

```bash
python ascii_video.py
```

## How It Works

1. **Read video:** OpenCV loads the video and retrieves it frame by frame.
2. **Convert to grayscale:** Each frame is converted to grayscale intensity values.
3. **Resize:** The frame is scaled to fit the terminal's character width.
4. **Map pixels to characters:** Each pixel's brightness is mapped to a character in an ASCII density palette.
5. **Render:** The program prints the character frame in the terminal and repeats the process to create motion.

## Customization

Inside the Python script, adjust:

- `WIDTH` — ASCII output width. Larger values can reveal more detail but may render more slowly.
- `CHARS` — Character palette, ordered from low brightness/density to high density.
- `delay` — Frame display delay. This affects playback speed and smoothness.
- Contrast enhancement and sharpening — Optional image-processing steps can help preserve details, especially around faces.

## Tips for Better Output

- Use a high-quality source video with good lighting and clear subjects.
- Increase terminal window size and use a smaller terminal font to fit more characters.
- Crop around the subject if they appear small in the frame.
- Experiment with character palettes and contrast settings.
- Use a compatible terminal with ANSI escape-sequence support for smoother screen updates.

## Project

**ASCII Vision: Real-Time Video in the Command Prompt**

Created as a Python coding project by **DevDynamo**.

## License

Choose a license before publishing or reusing this project. For example, MIT License.
