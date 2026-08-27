from PIL import Image

mi_imagen = Image.open("img/pinzon2.jpg")
print('Tamaño:', mi_imagen.size)
print('Formato:', mi_imagen.format)
print('Tipo:', mi_imagen.mode)
mi_imagen.show()