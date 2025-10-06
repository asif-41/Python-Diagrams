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
fig = plt.figure(figsize=(6,6))
ax = plt.gca()
ax.set_xlim(-51,51)
ax.set_ylim(-51,51)

global ll,p,pp,lim
ll = 0
lim = 3
p = [[0,0,50]]
pp = []

def drawTwoLevel(point):
    
    c = plt.Circle((point[0],point[1]),point[2],color="darkblue",fill=False)
    ax.add_patch(c)
    
    r = point[2]/3
    d = 2*r
    
    c = plt.Circle((point[0],point[1]),r,color="darkblue",fill=False)
    ax.add_patch(c) 
    
    for a in range(30,360,60):
        x = point[0]+d*cos(a)
        y = point[1]+d*sin(a)
        c = plt.Circle((x,y),r,color="darkblue",fill=False)
        ax.add_patch(c)    
    
def draw(point,ara):
    
    c = plt.Circle((point[0],point[1]),point[2],color="darkblue",fill=False)
    ax.add_patch(c)

    ara2=[]

    r = point[2]/3
    d = 2*r
    
    ara.append([point[0],point[1],r])
    for a in range(30,360,60):
        x = point[0]+d*cos(a)
        y = point[1]+d*sin(a)
        ara.append([x,y,r])
    
    global pp,ll,lim
    print(ll,len(pp))
        
    for i in range(0,len(pp),1): drawTwoLevel(pp[i])
    pp = []
    
    if ll==lim: return
    
    r = r* (12-6*sqrt(3)) / (2*(4-sqrt(3)))
    d = point[2]-r    
    
    for a in range(0,360,60):
        x = point[0]+d*cos(a)
        y = point[1]+d*sin(a)
        ara2.append([x,y,r])

    r = point[2]/3
    r = r * (2-sqrt(3)) / sqrt(3)
    d = point[2]/3 + r    
    
    for a in range(0,360,60):
        x = point[0]+d*cos(a)
        y = point[1]+d*sin(a)
        ara2.append([x,y,r])

    pp = ara2

def banao():
    
    global p
    
    a=[]
    for i in range(0,len(p),1): draw(p[i],a)
    p=a

def animate(i):
    
    global ll
    
    if ll==lim : return
    
    ll += 1
    banao()


ani = animation.FuncAnimation(fig,animate,interval=1000)