import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

style.use("fivethirtyeight")
fig=plt.figure(figsize=(10,6))

global ll,rr
global points
ll = 0
rr = 100
points=[[rr,rr,270]]

def animate(i):
    global ll,rr
    if ll < 8: 
        ll = ll + 1
        rr /= 2
        banao(rr)

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)

def draw(p,r,lol):
    x=[p[0]]
    y=[p[1]]
    
    x.append(p[0]+r*cos(p[2]-30))
    y.append(p[1]+r*sin(p[2]-30))
    x.append(p[0]+r*cos(p[2]+30))
    y.append(p[1]+r*sin(p[2]+30))
    plt.fill(x,y,facecolor="none",edgecolor="darkblue")
    
    lol.append( [ x[0],y[0],p[2] ] )
    lol.append( [ (x[0]+x[1])/2,(y[0]+y[1])/2,p[2] ] )
    lol.append( [ (x[0]+x[2])/2,(y[0]+y[2])/2,p[2] ] )

def banao(r):
        
    lol=[]
    global points
    for j in range(0,len(points),1): draw(points[j],r,lol)
    points=lol
    
ani = animation.FuncAnimation(fig,animate,interval=500)
plt.show()