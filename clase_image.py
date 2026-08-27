from PIL import Image

class ImageEditor():
    def __init__(self, filename):
        self.filename = filename
        self.original = None
        self.changed = list()

    def open_original(self):
        try:
            self.original = Image.open(self.filename)
        except:
            print("ERROR: El archivo no fue encontrado")

        self.original.show()

    def image_BN(self):
        image_gris = self.original.convert("L")
        image_gris.save("img/pinzon_gris.jpg")
        self.changed.append(image_gris)

    def giro_derecha(self):
        image_rotada_r = self.original.transpose(Image.ROTATE_270)
        image_rotada_r.save("img/pinzon_rotado_r.jpg")
        self.changed.append(image_rotada_r)

    def giro_izquierda(self):
        image_rotada_i = self.original.transpose(Image.ROTATE_90)
        image_rotada_i.save("img/pinzon_rotado_i.jpg")
        self.changed.append(image_rotada_i)




imagen_test = ImageEditor("img/pinzon2.jpg")
imagen_test.open_original()
imagen_test.image_BN()
imagen_test.giro_derecha()
imagen_test.giro_izquierda()
