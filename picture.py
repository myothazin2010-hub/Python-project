import turtle
from PIL import Image

def save_as_jpg(canvas,fileName):
    canvas.postscript(file = fileName + '.eps')
    img= Image.openn(fileName + '.eps')
    img.save(fileName + '.jpeg' , 'jpeg')

ts = turtle.getscreen()
tc = ts.getcanvas()
tc.postscript(file='filename.eps')
save_as_jpg(tc,"filename")
turtle.done()