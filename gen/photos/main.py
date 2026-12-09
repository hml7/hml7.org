from exif import Image

with open("assets/photos/IMG_0523.HEIC", "rb") as image_file:
    my_image = Image(image_file)    

print(my_image.has_exif)
