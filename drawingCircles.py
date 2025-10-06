import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)
def sqrt(val): 
    if abs(val-0)<10**-5: val=0
    return np.sqrt(val)

style.use("fivethirtyeight")

def drawRectangle(p,r,angle):
    a = angle
    x = [ p[0]+r*cos(45+a),p[0]+r*cos(135+a),p[0]+r*cos(225+a),p[0]+r*cos(315+a) ]
    y = [ p[1]+r*sin(45+a),p[1]+r*sin(135+a),p[1]+r*sin(225+a),p[1]+r*sin(315+a) ]
    plt.fill(x,y,facecolor="none",edgecolor="darkblue")

def drawMeDaddy(p,angle,k=1):
    xx=[]
    yy=[]
    for i in range(0,len(p),1):        
        xx.append( p[i][0]*cos(angle)-p[i][1]*sin(angle) )
        yy.append( p[i][0]*sin(angle)+p[i][1]*cos(angle) )
        
    if k==0: plt.plot(xx,yy,linewidth="0.5",color="darkblue")
    else: plt.fill(xx,yy,facecolor="none",edgecolor="darkblue")

def drawEllipse(a,b,angle):
    
    p=[]
    x = np.arange(-a,a+0.1,0.1)
    
    for i in range(0,len(x),1):
        y = b*sqrt(1- (x[i]**2/a**2))
        p.append([x[i],y])
    for j in range(0,len(x),1):
        i = len(x)-1-j
        y = 0-b*sqrt(1- (x[i]**2/a**2))
        p.append([x[i],y])
        
    drawMeDaddy(p,angle)

def drawHyperbola(a,b,angle,k):
    
    p=[]
    x1 = np.arange(a,2*a+0.1,0.1)
    x2 = np.arange(-a,-a-a-0.1,-0.1)
    
    for i in range(0,len(x1),1):
        y = b*sqrt( (x1[i]**2/a**2)-1 )
        p.append([x1[i],y])
    if k==0:
        drawMeDaddy(p,angle,k)
        p=[]
    
    for j in range(0,len(x1),1):
        i = len(x1)-1-j
        y = 0-b*sqrt( (x1[i]**2/a**2)-1 )
        p.append([x1[i],y])
    drawMeDaddy(p,angle,k)
    p=[]
        
    for i in range(0,len(x2),1):
        y = b*sqrt( (x2[i]**2/a**2)-1 )
        p.append([x2[i],y])
    if k==0:
        drawMeDaddy(p,angle,k)
        p=[]
         
    for j in range(0,len(x2),1):
        i = len(x2)-1-j
        y = 0-b*sqrt( (x2[i]**2/a**2)-1 )
        p.append([x2[i],y])
    drawMeDaddy(p,angle,k)
    p=[]
    
def drawParabola(a,angle,k):
    
    p=[]
    x = np.arange(0,a+a,0.1)
        
    for i in range(0,len(x),1):
        y = sqrt( 4*a*x[i] )
        p.append([x[i],y])
    
    if k==0: 
        drawMeDaddy(p,angle,k)
        p=[]
    
    for j in range(0,len(x),1):
        i = len(x)-1-j
        y = 0-sqrt( 4*a*x[i] )
        p.append([x[i],y])
    
    drawMeDaddy(p,angle,k)
    p=[]

for i in range(0,90,5):
    drawRectangle([0,0],1,i)
    drawRectangle([0,0],0.5,i)
    drawRectangle([0,0],0.25,i)
    drawRectangle([0,0],0.125,i)

    