import PIL.Image as image

global pix,r,img
global xa,xb,ya,yb,a
global eps,h,it

it = 256
eps = 1e-3
h = 1e-6
r = 1.0
a = 1

pix = 1024
xa = 0-r
xb = r
ya = 0-r
yb = r

img = image.new("RGB",(pix,pix))

def f(z):
    return z*z*z - 1.0

def drawFactral():
    
    global pix,h,eps,a
    global xa,xb,ya,yb
    
    for x in range(0,pix,1):
        zx = xa + x*(xb-xa)/(pix-1)
        for y in range(0,pix,1):
            zy = ya + y*(yb-ya)/(pix-1)
            z = complex(zx,zy)        
            for i in range(0,it,1):                
                dz = ( f(z+h)-f(z) ) / h
                if dz==0: break
                zp = z - a*f(z)/dz
                if abs(zp-z)<eps: break
                z = zp
            #print(i)
            img.putpixel((x, y), (i % 4 * 64, i % 8 * 32, i % 16 * 16))

drawFactral()
img.save("bleh.png","PNG")
