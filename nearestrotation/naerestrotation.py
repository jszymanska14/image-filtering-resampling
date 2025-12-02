from PIL import Image

# Open an image
im = Image.open('obraz.bmp')

# Rotate the image by 45 degrees using nearest interpolation
im_rotated = im.rotate(45, resample=Image.NEAREST)

# Save the rotated image
im_rotated.save('image_rotated.bmp')