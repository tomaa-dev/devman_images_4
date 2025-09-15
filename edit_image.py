from PIL import Image

image = Image.open("monro.jpg")
red_image, green_image, blue_image = image.split()

cut_cropped_left = (50, 0, red_image.width, red_image.height)
cropped_left = red_image.crop(cut_cropped_left)
cut_image_middle = (25, 0, red_image.width-25, red_image.height)
cropped_middle = red_image.crop(cut_image_middle)
red_image = Image.blend(cropped_left, cropped_middle, 0.5)

cut_cropped_right = (0, 0, blue_image.width-50, blue_image.height)
cropped_right = blue_image.crop(cut_cropped_right)
cut_image = (25, 0, blue_image.width-25, blue_image.height)
cropped_middle = blue_image.crop(cut_image)
blue_image = Image.blend(cropped_right, cropped_middle, 0.5)

cut_cropped_green = (25, 0, green_image.width-25, green_image.height)
green_image = green_image.crop(cut_cropped_green)

new_image = Image.merge("RGB", (red_image, green_image, blue_image))
new_image.save("new_monro.jpg")
new_image.thumbnail((80, 80))
new_image.save("image_80_80.jpg")