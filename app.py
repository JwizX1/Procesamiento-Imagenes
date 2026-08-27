import os

from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QListWidget, QHBoxLayout, QVBoxLayout, QLabel, QFileDialog

from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

from PIL import Image, ImageFilter


# Inicializar nuestra aplicacion y la ventana

app = QApplication([])
win = QWidget()
win.setWindowTitle("App: Editor de Imagenes")
win.resize (700, 400)

# Crear los objetos necesario

    # Objetos de la seleccion de imagenes
btn_dir = QPushButton("Seleccionar Carpeta")
list_files = QListWidget()

    # Botones de edicion
btn_left = QPushButton("Izquierda")
btn_right = QPushButton("Derecha")
btn_flip = QPushButton("Reflejar")
btn_sharp = QPushButton("Nitidez")
btn_bn = QPushButton("B/N")

    # Imagen
lb_image = QLabel("[Imagen]")

# Organizar la posicion de los elementos en la interfaz

vertical1 = QVBoxLayout()
vertical1.addWidget(btn_dir)
vertical1.addWidget(list_files)

horizontal1 = QHBoxLayout()
horizontal1.addWidget(btn_left)
horizontal1.addWidget(btn_right)
horizontal1.addWidget(btn_flip)
horizontal1.addWidget(btn_sharp)
horizontal1.addWidget(btn_bn)

vertical2 = QVBoxLayout()
vertical2.addWidget(lb_image)
vertical2.addLayout(horizontal1)

horizontal2 = QHBoxLayout()
horizontal2.addLayout(vertical1, 20)
horizontal2.addLayout(vertical2, 80)

win.setLayout(horizontal2)


# Funciones auxiliares
    # Funciones de selección de archivos

workdir = ''

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def filter(files_list, extensions):
    result = []
    for filename in files_list:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)

    return result

def showFilenamesList():

    extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']

    chooseWorkdir()

    if workdir == '':
        return

    filenames = os.listdir(workdir)
    
    filtered_filenames = filter(filenames, extensions)

    list_files.clear()

    for filename in filtered_filenames:
        list_files.addItem(filename)


btn_dir.clicked.connect(showFilenamesList)

    # Clase de Procesamiento de Imagen

class ImageProcesor():

    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = "save_img"

    def loadImage(self, dir, filename):
        self.dir = dir
        self.filename = filename

        image_path = os.path.join(dir, filename)
        self.image = Image.open(image_path)

    def showImage(self, path):
        lb_image.hide()

        pixmapimage = QPixmap(path)

        w, h = lb_image.width(), lb_image.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        lb_image.setPixmap(pixmapimage)
        lb_image.show()

    def saveImage(self):
        path = os.path.join(self.dir, self.save_dir)
        if not (os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)

    def apply_bw(self):

        if self.image is None:
            return
        
        self.image = self.image.convert("L")
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)

    def apply_left_turn(self):

        if self.image is None:
            return
        
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)

    def apply_right_turn(self):

        if self.image is None:
            return
        
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)

    def apply_sharpness(self):

        if self.image is None:
            return
        
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)

    def apply_flip(self):

        if self.image is None:
            return
        
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)

    

def showChosenImage():
    filename = list_files.currentItem().text()
    workimage.loadImage(workdir, filename)
    image_path = os.path.join(workimage.dir, workimage.filename)
    workimage.showImage(image_path)


workimage = ImageProcesor()
list_files.currentRowChanged.connect(showChosenImage)
btn_bn.clicked.connect(workimage.apply_bw)
btn_left.clicked.connect(workimage.apply_left_turn)
btn_right.clicked.connect(workimage.apply_right_turn)
btn_sharp.clicked.connect(workimage.apply_sharpness)
btn_flip.clicked.connect(workimage.apply_flip)

print("Hola Mundo")


win.show()  
app.exec_()
