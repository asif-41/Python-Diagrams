import PIL.Image as image

global pix,img
global xa,xb,ya,yb,r
global it,lim

r = 5
it = 50
lim = 1000

#−0.1011 + 0.9563i.

pix = 1024
xa = 0-r
xb = r
ya = 0-r
yb = r

img = image.new("RGB",(pix,pix))

def f(z,c):
    return z*z + c

def drawFactral():
    
    global pix,it,lim
    global xa,xb,ya,yb
    
    for x in range(0,pix,1):
        zx = xa + x*(xb-xa)/(pix-1)
        for y in range(0,pix,1):
            zy = ya + y*(yb-ya)/(pix-1)
            c = complex(zx,zy)     
            z = c
            for i in range(1,it,1):                
                if abs(z) > lim: break
                z = f(z,c)
            #print(i)
            img.putpixel((x, y), (i % 4 * 64, i % 8 * 32, i % 16 * 16))

drawFactral()
img.save("test.png","PNG")
