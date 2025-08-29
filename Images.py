# Importing module
from PIL import Image, ImageFilter

img=Image.open("./Pokedex/pikachu.jpg")
print(img)  

# Prints all methods,attributes & properties we can use with img
# print(dir(img))

# We converted jpeg in an img object that PIL gives us.
# So that we can manipulate that object like this...
print(img.format)	# JPEG
print(img.size)		# (640, 640)
print(img.mode) 	# RGB --> coloring in RGB (Red, Green, Blue)

# Applying filters on image-----

# Applying blur filter & 
# saving filtered image as blurPikachu.png 
# Reason we save image with .png -->
# Because ImageFilter supports only .png format
filtered_image=img.filter(ImageFilter.BLUR)
filtered_image.save("blurPikachu.png","png")

# Applying smooth filter
filtered_image2=img.filter(ImageFilter.SMOOTH)
filtered_image2.save("smoothPikachu.png","png")

# Applying sharpen filter
filtered_image3=img.filter(ImageFilter.SHARPEN)
filtered_image3.save("sharpPikachu.png","png")

# Applying minfilter
# creates a min filter. 
# Picks the lowest pixel value in a window with the given size.
filtered_image4=img.filter(ImageFilter.MinFilter(3))
filtered_image4.save("minfilterPikachu.png","png")

# Applying EDGE_ENHANCE filter
filtered_image5=img.filter(ImageFilter.EDGE_ENHANCE)
filtered_image5.save("edgeEnhancePikachu.png","png")

# Applying find edges filter
filtered_image6=img.filter(ImageFilter.FIND_EDGES)
filtered_image6.save("findEdgesPikachu.png","png")

# Applying EMBOSS filter
filtered_image7=img.filter(ImageFilter.EMBOSS)
filtered_image7.save("embossPikachu.png","png")

# Convert image
filtered_image8=img.convert("L") # we have L and RGB
filtered_image8.save("greyPikachu.png","png")

# shows image
#filtered_image8.show()

# Rotate image
rotated=img.rotate(90) # 180,360,720 any degree angle
rotated.save("rotatedPikachu.png","png")

# Resize image
# resize accepts tuple
resized=filtered_image8.resize((300,300))
resized.save("resizedPikachu.png","png")

# Crop image
crop_co=(100,100,400,400)
croped=filtered_image5.crop(crop_co)
croped.save("cropedPikachu.png","png")




