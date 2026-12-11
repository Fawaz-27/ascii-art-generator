# Image to ASCII Art Converter

A Python project that converts images into **coloured ASCII art** and
saves the result as an HTML file.

The project was built as a learning exercise to explore image processing
with Pillow, NumPy and OpenCV.

## Features

-   Converts images into grayscale for brightness analysis.
-   Adjusts contrast using Pillow.
-   Applies CLAHE to improve local contrast.
-   Uses Gaussian blur to reduce image noise.
-   Detects edges with the Sobel operator.
-   Blends edge information with image brightness.
-   Applies gamma correction.
-   Measures character density and sorts characters from least dense to
    most dense.
-   Maps image brightness to ASCII characters.
-   Preserves the original image colours in the HTML output.
-   Groups consecutive characters with identical RGB values to reduce
    the number of HTML elements.
-   Resizes images while maintaining their aspect ratio.

## Technologies Used

-   **Python**
-   **Pillow** --- image loading, resizing, enhancement and drawing.
-   **NumPy** --- pixel arrays and image calculations.
-   **OpenCV** --- CLAHE (Contrast Limited Adaptive Histogram
    Equalization).

## Requirements

-   Python 3
-   The Python packages listed below
-   A TrueType font file named `consola.ttf` if your character-density
    function loads that font by filename.

Install the packages:

``` bash
pip install pillow numpy opencv-python
```

Make sure `consola.ttf` is available at the path used by
`ImageFont.truetype()` in your code. You can also change that path to
another TrueType font.

## How to Run

1.  Clone or download this repository.
2.  Install the required packages.
3.  Place the image you want to convert in the project directory, or
    update the image path in `main()`.
4.  Run the Python script:

``` bash
python main.py
```

The script will generate `ascii_art.html` in the working directory. Open
that file in a web browser to view the coloured ASCII art.

> If your Python file has a different name, replace `main.py` with its
> filename.

## How It Works

The conversion happens in several stages:

1.  **Load and resize:** The image is opened and resized to the target
    width while preserving its aspect ratio.
2.  **Image processing:** A grayscale copy is enhanced using contrast
    adjustment, CLAHE and Gaussian blur.
3.  **Edge detection:** The Sobel operator calculates horizontal and
    vertical image gradients. Their magnitude is used to identify edges.
4.  **Brightness adjustment:** Detected edges are blended with the
    grayscale image, followed by gamma correction.
5.  **Character mapping:** Each pixel's brightness is mapped to a
    character from a density-sorted character set.
6.  **Colour output:** The original RGB values are used to colour the
    corresponding ASCII characters.
7.  **HTML generation:** Consecutive characters with the same RGB colour
    are grouped into spans, and the result is written to an HTML file.

## Project Settings

The script currently uses several configurable values, including:

  Setting                Purpose
  ---------------------- -----------------------------------------------------
  `target_width`         Width of the resized image
  Contrast factor        Controls grayscale contrast
  CLAHE `clipLimit`      Controls local contrast enhancement
  CLAHE `tileGridSize`   Sets the size of CLAHE regions
  Gaussian blur radius   Controls noise reduction
  Edge threshold         Removes weaker Sobel responses
  `alpha`                Controls the influence of detected edges
  `gamma`                Adjusts the final brightness mapping
  Character set          Defines the characters used to represent brightness

You can experiment with these values to change the appearance of the
output.

## Notes

-   The output appearance depends on the image, selected font, browser
    and HTML font settings.
-   The character-density measurements are based on the font configured
    in the script. Different fonts may produce different results.
-   This project is intended as a learning project and is not designed
    as a full-featured image-editing application.

## Future Improvements

Possible extensions include:

-   Adding command-line arguments for the input image and processing
    settings.
-   Supporting more output formats.
-   Improving colour grouping by combining similar rather than only
    identical RGB colours.
-   Adding a simple graphical interface.

------------------------------------------------------------------------

Made as a Python learning project.
