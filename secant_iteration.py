import PIL.Image as image
import numpy as np

global pix,img,maxit
global r,xa,xb,ya,yb
global h,eps

pix = 1024
img = image.new("RGB",(pix,pix))
maxit = 64

r = 1.0
xa = 0-r
xb = r
ya = 0-r
yb = r

h = 1e-6
eps = 1e-3

def f(z):
    return z*z*z - 1.0

def fractal():
    
    global xa,xb,ya,yb
    global pix,img,maxit
    
    for x in range(0,pix,1):
        zx = xa + x*(xb-xa)/(pix)
        for y in range(0,pix,1):
            zy = ya + y*(yb-ya)/(pix)
            z = complex(zx,zy)
            zl = complex(0-r,0-r)
            
            for i in range(0,maxit,1):
                if abs(f(zl)-f(z))<eps:
                    zl = zl*zl
                    #print("!")
                zp = z * f(zl) / ( f(zl)-f(z) )
                
                if abs(zp-z)<eps:
                    break
                zl = z
                z = zp
            #print(i)
            img.putpixel((x,y),( i%4 *64,i%8 *32,i%16 *16 ))
fractal()
img.save("test.png","PNG")