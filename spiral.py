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
plt.xlim(-115,115)
plt.ylim(-115,115)

global prev,ang,r,c
prev = [5,0]
ang = 0
r = 5
c = np.random.rand(3,)

def draw():
    global ang,r,prev,c
    
    cur = [r*cos(ang),r*sin(ang)]
    x = [prev[0],cur[0]]
    y = [prev[1],cur[1]]
    
    prev = cur
    plt.plot(x,y,color=c,linewidth="5")

def animate(i):
    
    global r,ang,c
    
    if ang>=10*360: return
    
    if ang % 45 == 0:
        c = np.random.rand(3,)
    
    ang += 5
    r += (50/360)
    draw()
    
    
ani = animation.FuncAnimation(fig,animate,interval=20)