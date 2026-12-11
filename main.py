from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageFont, ImageFilter
import numpy as np
import html
import cv2

def load_image(image_path,target_width=400):
  img = Image.open(image_path)

  target_width = 400
  original_width, original_height = img.size
  aspect_ratio = original_height / original_width
  char_ratio = 1.0  # Adjust this value based on the font's aspect ratio
  new_height = int(target_width * aspect_ratio * char_ratio)

  img = img.resize((target_width, new_height))
  color_img = img.copy()

  return img, color_img

def process_image(img):

  # Grayscale and contrast
  gray = img.convert("L")
  enhancer = ImageEnhance.Contrast(gray)
  gray = enhancer.enhance(1.5)
  
  # CLAHE
  gray_array = np.array(gray)
  clahe = cv2.createCLAHE(
      clipLimit=3.0,
      tileGridSize=(8, 8)
  )
  enhanced = clahe.apply(gray_array)
  gray = Image.fromarray(enhanced)
  
  # Gaussian blur
  gray = gray.filter(ImageFilter.GaussianBlur(radius=2))

  pixels_array = np.array(gray, dtype=float)
  height, width = pixels_array.shape
  padded = np.pad(pixels_array, 1, mode="edge")
  
  # Sobel edge detection
  sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
])
  sobel_y = np.array([
      [-1, -2, -1],
      [0, 0, 0],
      [1, 2, 1]
  ])

  gradient_x = np.zeros_like(pixels_array)
  gradient_y = np.zeros_like(pixels_array)

  for y in range(3):
    for x in range(3):
      region = padded[y:y + height, x:x + width]
      gradient_x += sobel_x[y, x] * region
      gradient_y += sobel_y[y, x] * region

  edges = np.sqrt(gradient_x**2 + gradient_y**2)

  # Edge blending
  threshold = 40
  edges[edges < threshold] = 0

  peak = edges.max()
  if peak > 0:
    edges = edges / peak * 255
  #combine edges with luminance to enhance contrast and detail
  alpha = 0.7

  combined = pixels_array - (alpha * edges)
  combined = np.clip(combined, 0, 255)

  # Gamma correction
  gamma = 1.2
  adjusted = 255 * ((combined / 255) ** gamma)

  return adjusted

def prepare_characters():
  characters = ".'`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

    #better character density mapping

  density_cache = {}
  font = ImageFont.truetype("consola.ttf", 40)
  def get_character_density(char):
    if char in density_cache:
      return density_cache[char]
    char_img = Image.new("L", (50, 50), 255)

    draw = ImageDraw.Draw(char_img)

    draw.text((5, 0), char, font=font, fill=0)

    pixels = list(char_img.get_flattened_data())

    darkness = sum(255 - p for p in pixels)

    density = darkness / (255 * len(pixels))

    density_cache[char] = density
    return density
  # sorting
  density_map = {}

  for char in characters:
    density_map[char] = get_character_density(char)

  sorted_chars = sorted(density_map, key=lambda char: density_map[char])
  characters = "".join(sorted_chars)

  return characters

def generate_ascii(adjusted, color_img, characters):
  height, width = adjusted.shape
  result = []

  color_pixels = color_img.load()

  current_color = None
  current_text = ""

  for y in range(height):
    for x in range(width):
      r, g, b = color_pixels[x, y]
      brightness = adjusted[y,x]

      index = int((255 - brightness) / 255 * (len(characters) - 1))
      char = characters[index] * 2  

      if (r, g, b) == current_color:
        current_text += char

      else:
        if current_text:
          cr, cg, cb = current_color
          result.append(f'<span style="color:rgb({cr},{cg},{cb})">{html.escape(current_text)}</span>')

        current_color = (r, g, b)
        current_text = char
    if current_text:
      cr, cg, cb = current_color
      result.append(f'<span style="color:rgb({cr},{cg},{cb})">{html.escape(current_text)}</span>')
      current_text = ""
      current_color = None
    result.append("\n")

  result = "".join(result)

  return result

def generate_html(result):

  # Your existing HTML template
  html_content = f"""
  <html>
  <head>
  <style>
      body {{
          background-color: black;
          display: flex;
          justify-content: center;
          align-items: center;
          overflow: auto;
      }}

      pre {{
          color: white;
          font-family: monospace;
          font-size: 5px;
          line-height: 5px;
          white-space: pre;
      }}
  </style>
  </head>

  <body>
      <pre>{result}</pre>
  </body>
  </html>
  """
    # Save the HTML file
  with open("ascii_art.html", "w") as file:
    file.write(html_content)

def main():

  img, color_img = load_image("csm.jpg")

  adjusted = process_image(img)

  characters = prepare_characters()

  result = generate_ascii(adjusted, color_img, characters)

  generate_html(result)

if __name__ == "__main__":
  main()