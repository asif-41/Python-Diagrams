import numpy as np
from PIL import Image,ImageDraw

global p,img,pix,dr
global left,right,level

level = 10
left = 35
right = 20
pix = 2048
p = [[(pix/2,pix),pix/3,90]]

img = Image.new("RGB",(pix,pix))
dr = ImageDraw.Draw(img)
dr.polygon([(0,0),(pix,0),(pix,pix),(0,pix)], fill=(255,255,204), outline=None)

def cos(angle): return np.cos(angle*np.pi/180.0)
def sin(angle): return np.sin(angle*np.pi/180.0)

def draw(point,ara):
    (x,y) = point[0]
    ang = point[2]
    r = point[1]
    
    f = (x,y)
    s = (x-r*cos(ang),y-r*sin(ang))
    
    dr.line([f,s],fill=(24, 168, 79),width=2)
    
    ara.append( [ ( (f[0]+s[0])/2,(f[1]+s[1])/2 ),r*2/3,ang+right ] )
    ara.append( [ ( (f[0]+3*s[0])/4,(f[1]+3*s[1])/4 ),r*2/3,ang-left+360 ] )
    ara.append( [ ( s[0],s[1] ),r*2/3,ang ] )

def drawAll():
    global p   
    
    for i in range(0,level,1):
        a = []
        for j in range(0,len(p),1):
            draw(p[j],a)
        p = a

drawAll()
img.save("tree.png","PNG")