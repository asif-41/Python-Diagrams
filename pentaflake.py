import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)
def sqrt(val): return np.sqrt(val)

style.use("fivethirtyeight")
fig=plt.figure(figsize=(6,6))

global ll,rr,pp
ll=0
rr=100
cnt=0
pp=[[rr,rr,0]]

def draw(pnt,r,ara):
    
    rp = r - (r*sin(36)/(sin(36)+sin(108)))
    angle = 18+pnt[2]
    x=[]
    y=[]    
    
    for i in range(0,5,1):
        x.append(pnt[0]+r*cos(angle+i*72))
        y.append(pnt[1]+r*sin(angle+i*72))
            
    plt.fill(x,y,facecolor="#2f66cd")
    
    ara.append( [ pnt[0],pnt[1],pnt[2]+36 ] )
    for i in range(0,len(x),1): 
        a = pnt[0]+rp*cos(angle+i*72)
        b = pnt[1]+rp*sin(angle+i*72)
        ara.append( [ a,b,pnt[2] ] )

def banao():
    
    global pp,rr
    
    x=[]
    y=[]
    
    ara=[]
    for j in range(0,len(pp),1): draw(pp[j],rr,ara)
    pp = ara
        

def animate(i):
        
    global ll,rr,pp
        
    if ll == 6: return
    ll += 1
    
    fig.clear()
    banao()
    print(ll)
    rr = rr*sin(36)/(sin(36)+sin(108))

ani = animation.FuncAnimation(fig,animate,interval=1000)