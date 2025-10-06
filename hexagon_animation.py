import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import matplotlib.animation as animation

def sin(angle): return np.sin(angle*np.pi/180.0)
def cos(angle): return np.cos(angle*np.pi/180.0)
def sqrt(val): return np.sqrt(val)

style.use("fivethirtyeight")
figure=plt.figure(figsize=(6,6))
fig = figure.add_subplot(1,1,1)

global rr,ll,p
rr = 60
ll = 0
p = [ [rr,rr] ]
plt.xlim(0,120)
plt.ylim(0,120)

def draw(p,r,ara):
    
    x=[]
    y=[]
    x = [ p[0]+r*cos(60),p[0]+r,p[0]+r*cos(60),p[0]-r*cos(60),p[0]-r,p[0]-r*cos(60) ]
    y = [ p[1]+r*sin(60),p[1],p[1]-r*sin(60),p[1]-r*sin(60),p[1],p[1]+r*sin(60) ]
    
    plt.fill(x,y,facecolor="none",edgecolor=np.random.rand(3,))
    
    r /= 3
    z = sqrt( 3*r*r )
    ara.append( [ p[0] , p[1] ] )
    ara.append( [ p[0] , p[1]+z ] )
    ara.append( [ p[0]+z*cos(30) , p[1]+z*sin(30) ] )
    ara.append( [ p[0]+z*cos(30) , p[1]-z*sin(30) ] )
    ara.append( [ p[0] , p[1]-z ] )
    ara.append( [ p[0]-z*cos(30) , p[1]-z*sin(30) ] )
    ara.append( [ p[0]-z*cos(30) , p[1]+z*sin(30) ] )

def banao(r,level):
    
    global p
    
    fig.clear()
    plt.xlim(0,120)
    plt.ylim(0,120)
    
    points=[]
    for i in range(0,len(p),1):
        draw(p[i],r,points)
    p=points

def animate(i):
    
    global ll,rr
    global intvl,xa,xb,ya,yb
    
    if ll == 5: return
        
    else:
        ll = ll + 1
        banao(rr,ll)
        rr /= 3
    
ani = animation.FuncAnimation(figure,animate,interval=1500)