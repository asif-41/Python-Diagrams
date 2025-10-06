import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)
def sqrt(val): return np.sqrt(val)

style.use("fivethirtyeight")
fig=plt.figure(figsize=(6,6))

global ll,rr,pp,cnt
ll=0
rr=100
cnt=0
pp=[[rr,rr,270]]

def draw(pnt,r,ara,key):
    
    angle = pnt[2]
    rp = sqrt(2*r*r*(1-cos(108)))
    
    x=[ pnt[0], pnt[0]+r*cos(angle-54), pnt[0]+rp*cos(angle-18), pnt[0]+rp*cos(angle+18), pnt[0]+r*cos(angle+54) ]
    y=[ pnt[1], pnt[1]+r*sin(angle-54), pnt[1]+rp*sin(angle-18), pnt[1]+rp*sin(angle+18), pnt[1]+r*sin(angle+54) ]
    a=[ angle+180, angle+180+1*72, angle+180+2*72, angle+180+3*72, angle+180+4*72, angle+180+5*72 ]
    
    plt.fill(x,y,facecolor="darkblue")
    global cnt
    cnt = cnt + 1
    for i in range(key,len(x),1): ara.append( [ x[i],y[i],a[i] ] )

def banao(k):
    
    global pp,rr
    
    ara=[]
    for j in range(0,len(pp),1): draw(pp[j],rr,ara,k)
    pp = ara

def animate(i):
        
    global ll,rr,pp,cnt
    
    if ll == 0: k=0
    else: k=1
    
    if ll == 6: return
    ll += 1
    
    banao(k)
    print(cnt)
    rr /= 3

ani = animation.FuncAnimation(fig,animate,interval=1000)