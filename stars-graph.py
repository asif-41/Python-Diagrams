import numpy as np
import matplotlib.pyplot as plt

def calc(radius,angle,X,Y,p):
    Y.append(p[1]+radius*np.sin(angle*np.pi/180.0))
    X.append(p[0]+radius*np.cos(angle*np.pi/180.0))

def banao(X,Y,r,level):
    a = [30,90,150,-150,-90,-30]
    b = [0,60,120,180,-120,-60]
    rp = r/np.tan(np.pi/3.0)
    
    if level==0: return (X,Y)
    
    x=[]
    y=[]
    
    for i in range(0,len(X),1):
        for j in range(0,6,1):
            calc(rp,b[j],x,y,[X[i],Y[i]])
            calc(r,a[j],x,y,[X[i],Y[i]])
    return banao(x,y,r/2,level-1)

X=[0]
Y=[0]
(X,Y) = banao(X,Y,1,3)

fig = plt.figure(figsize=(10,6))
for i in range(0,len(X),12):
    a=[]
    b=[]
    for j in range(i,i+12,1):
        a.append(X[j])
        b.append(Y[j])
    plt.fill( a,b,color="lightgreen" )       
    

plt.xlim(-2,2)
plt.ylim(-2,2)
plt.show()

print("hello")