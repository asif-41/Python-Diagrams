import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)
def sqrt(val): 
    if abs(val-0)<10**-5: val=0
    return np.sqrt(val)

fig = plt.figure(figsize=(10,10))
ax = fig.add_subplot(1,1,1)
ax.set_xlim(-10,10)
ax.set_ylim(-10,10)

global step,ang,r
step = 0
ang = 0
r = 10

def drawRectangle(p,r,a,k):
    
    x = []
    y = []
    
    for i in range(45,360,90):
        xx = p[0]+r*cos(i)
        yy = p[0]+r*sin(i)
        x.append( xx*cos(a) - yy*sin(a) )
        y.append( xx*sin(a) + yy*cos(a) )
    
    if k==0: plt.fill(x,y,facecolor=np.random.rand(3,))
    else: plt.fill(x,y,facecolor="none",edgecolor="white",linewidth="0.5")

def animate(i):
    
    global step,ang,r
    
    if step==0:
        drawRectangle([0,0],r,ang,0)
        ang += 10
        if ang==90:
            ang=0
            step=1
    elif step==2:
        drawRectangle([0,0],r,ang,1)
        ang += 10
        if ang==90:
            ang=0
            if r<1:
                step=3
            else:
                step=0
                r/=sqrt(2)
    elif step==1:
        c = plt.Circle((0,0),r/sqrt(2),color="white")
        ax.add_patch(c)
        step=2
        

ani = animation.FuncAnimation(fig,animate,interval=100)