
from PIL import Image

#Open the Image
image = Image.open('obraz.bmp')
#Resize the image to the new dimensions
new_size = (200,300)
resized_image = image.resize(new_size, resample=Image.BILINEAR)
#Save the resized image
resized_image.save('nowyobraz.bmp')