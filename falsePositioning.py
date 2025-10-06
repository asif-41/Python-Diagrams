import PIL.Image as image
import numpy as np

global pix,img,maxit
global r,xa,xb,ya,yb
global h,eps

pix = 1024
img = image.new("RGB",(pix,pix))
maxit = 31

r = 1.0
xa = 0.0
xb = 1.5
ya = 0-r
yb = r

h = 1e-6
eps = 1e-3

def f(x,c):
    return x**3 - 1.0 + c

def falsePositioning(l,r,pr,cnt,cnst):
    
    global eps,maxit
    
    if f(l,cnst)*f(r,cnst) > eps : return maxit  
    
    m = r - (r-l)*f(r,cnst)/( f(r,cnst)-f(l,cnst) )
    
    if abs(0-f(m,cnst)) < eps: return cnt
    elif abs(m-pr)<h or cnt>=maxit: return maxit
          
    if f(m,cnst)*f(r,cnst) <= 0: return falsePositioning(m,r,m,cnt+1,cnst)
    elif f(m,cnst)*f(l,cnst) < 0: return falsePositioning(l,m,m,cnt+1,cnst)

def fractal():
    
    global xa,xb,ya,yb
    global pix,img,maxit
    
    for x in range(0,pix,1):
        zx = xa + x*(xb-xa)/(pix-1)
        for y in range(0,pix,1):
            zy = ya + y*(yb-ya)/(pix-1)
            
            i = falsePositioning(zx-1.0,zx+1.0,0-r,1,zy)
            #print(i)
            img.putpixel((x,y),( i%4 *64,i%8 *32,i%16 *16 ))

fractal()

img.save("test.png","PNG")