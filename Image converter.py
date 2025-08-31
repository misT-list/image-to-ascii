from PIL import Image
import os

ASCII_CHARS = "@%#*+=-:."

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio * 0.55)
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    chars = "".join(ASCII_CHARS[pixel * len(ASCII_CHARS) // 256] for pixel in pixels)
    return chars

def image_to_ascii(path):
    try:
        image = Image.open(path)
    except:
        print("Image path is invalid")
        return
    image = resize_image(image) 
    image = grayify(image)
    
    ascii_str = pixels_to_ascii(image)
    img_width = image.width
    
    for i in range(0, len(ascii_str), img_width):
        print(ascii_str[i:i+img_width])

path = input("Enter the path to an image: ")
image_to_ascii(path)

input("Press Enter to exit...")