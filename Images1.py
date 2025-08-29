# Importing module
from PIL import Image

img=Image.open("./Pokedex/astro.jpg")
print(img.size) # (5611, 5339) --> soooo big

new_sized_img=img.resize((400,400))
new_sized_img.save("thumbnail.jpg")

# main image did not have the same width and height.
# What happened was it is actually a little bit compressed.
# So it lost this aspect ratio.The image looks kind of squished in.

# we fix it using thumbnail() method
# thumbnail method doesn't return new image but edits same one.
# it keeps the acpect ratio

img.thumbnail((400,400))
img.save("thumbnail_with_aspect_ratio.jpg")

print(img.size)  # (400, 381) 
# We can see that printed size is different from the size we given
# It's intelligently deciding what the best size for the images.
