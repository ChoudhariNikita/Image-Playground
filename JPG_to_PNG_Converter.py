# JPEG to PNG convertor.
'''
Pros of PNG -->
JPEG,uses a lossless compression algorithm in order to preserve as much quality in the image.
The more detail you require in graphics,the better PNG is for the task.
PNG provides the best support for transparency,a feature that favors graphic designers.
'''
import sys
import os
from PIL import Image, ImageFilter

# grab 1st and 2nd arg using sys

image_folder=sys.argv[1] # Pokedex
output_folder=sys.argv[2] # new

# print(image_folder, output_folder) # Pokedex/ new/

# check if 'new' named folder exist, if not then create it
# print(os.path.exists(output_folder)) # false

# if new/ doesn't exist then create it
if not os.path.exists(output_folder):
	os.makedirs(output_folder) # this will create folder new/

# Loop through Pokedex 
for fileName in os.listdir(image_folder):

	# opening each image from image_folder
	img=Image.open(f"{image_folder}{fileName}")

	# convert images to PNG
	# img.save(f"{output_folder}{fileName}.png","png") 
	# above line converts images like this astro.jpg.png

	# to fix it
	# when we grab image, we have to take its name only not .jpg
	clean_name=os.path.splitext(fileName)[0]

	# If we print(clean_name) above line gives output --> 
	# ("astro","jpg") , if we not add [0] at last
	# we want only file name, which is at index [0]

	# fixing size of all images
	img.thumbnail((400,400))
	#img.filter(ImageFilter.MinFilter)
	#img.filter(ImageFilter.SHARPEN)
	
	# save converted PNG format images to 'new' named folder 
	img.save(f"{output_folder}{clean_name}.png","png") 

	# let us know that conversion is done
	print(f"Converting {fileName} to {clean_name}.png ")


'''
we can use libraries like Pillow, which are really great for simple images, or you can use something

like open CV and open CV is a very powerful library.

As a matter of fact, open CV is used with machine learning like self-driving car.
'''