from PIL import Image, ImageFilter

# Abrir la imagen original (Rotada)
image_original = Image.open("img/bicicleta.jpg")

# Mostrar imagen original
image_original.show()

image_gris = image_original.convert("L")
image_gris.show()

image_rot = image_gris.transpose(Image.ROTATE_90)
image_rot.show()

Image_filtro = image_rot.filter(ImageFilter.BLUR)
Image_filtro.show()