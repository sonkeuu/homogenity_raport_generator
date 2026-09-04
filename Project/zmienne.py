global my,mx,nx,ny,ex,ey,sx,sy,wx,wy,ile,roznica
global punkty
global lista_roi

lista_roi = []

ile = 30
roznica = 21

mx = 128
my = 128

nx = 128
ny = my - roznica

ex = mx + roznica
ey = 128

wx = mx - roznica
wy = 128

sx = 128
sy = my + roznica

punkty = {
    "środek": (mx, my),
    "prawo": (ex, ey),
    "dół": (sx, sy),
    "lewo": (wx, wy),
    "góra": (nx, ny)
}


