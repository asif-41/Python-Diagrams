import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.style as style
from scipy.integrate import quad
import math
import imageio

def cos(angle): return np.cos(angle*np.pi/180.0)
def sin(angle): return np.sin(angle*np.pi/180.0)
def tan(angle): return np.tan(angle*np.pi/180.0)



global angle,cnt,figure,direction,stop
stop=0
direction=1
angle=-35
cnt=1
figure = plt.figure(figsize=(6,6))

def drawLine(start,length,angle):
    plt.plot([start[0],start[0]+length*cos(angle)],[start[1],start[1]+length*sin(angle)],color=np.random.rand(3,),linewidth="1")
def drawLine2(start,finish):
    plt.plot([start[0],finish[0]],[start[1],finish[1]],color=np.random.rand(3,),linewidth="1")
   
def stage0(theta):   
    length = ((35+theta)/35)/2
    drawLine2((0.5,0),(0.5+length,0))
    drawLine2((0.5,0),(0.5-length,0))    
    
def stage1(theta):
    length = 0.5/cos(theta)
    drawLine((0,0),1,0)
    drawLine((0,0),length,theta)
    drawLine((1,0),length,180-theta)

def stage2(theta):  
    stage1(60)
    
    drawLine((0,0),1,0)
    drawLine((0,0),1,theta)
    drawLine((1,0),1,180-theta)
    drawLine2((cos(theta),sin(theta)),(1+cos(180-theta),sin(180-theta)))
    
def stage3(theta):
    stage1(60)
    stage2(90)
    
    thetaP=2*theta-180
    l=(0.5-cos(theta))/cos(thetaP)
    
    drawLine((0,0),1,0)
    drawLine((0,0),1,theta)
    drawLine((1,0),1,180-theta)
    drawLine((cos(theta),sin(theta)),l,thetaP)
    drawLine((1+cos(180-theta),sin(180-theta)),l,180-thetaP)
    
def stage4(theta):
    stage1(60)
    stage2(90)
    stage3(108)
    
    thetaP=2*theta-180
    
    drawLine((0,0),1,0)
    drawLine((0,0),1,theta)
    drawLine((1,0),1,180-theta)
    drawLine((cos(theta),sin(theta)),1,thetaP)
    drawLine((1+cos(180-theta),sin(180-theta)),1,180-thetaP)
    drawLine2((cos(theta)+cos(thetaP),sin(theta)+sin(thetaP)),(1+cos(180-theta)+cos(180-thetaP),sin(180-theta)+sin(180-thetaP)))
    
def stage5(theta):
    stage1(60)
    stage2(90)
    stage3(108)
    stage4(120)
    
    thetaP=2*theta-180
    thetaPP=theta+thetaP-180
    l=( 0.5-(cos(theta)+cos(thetaP)) )/cos(thetaPP)
    
    drawLine((0,0),1,0)
    drawLine((0,0),1,theta)
    drawLine((1,0),1,180-theta)
    drawLine((cos(theta),sin(theta)),1,thetaP)
    drawLine((1+cos(180-theta),sin(180-theta)),1,180-thetaP)
    drawLine( ( cos(theta)+cos(thetaP),sin(theta)+sin(thetaP) ) ,l,thetaPP )
    drawLine( ( 1+cos(180-theta)+cos(180-thetaP),sin(180-theta)+sin(180-thetaP) ) ,l,180-thetaPP )
       
def stage6(theta):
    stage1(60)
    stage2(90)
    stage3(108)
    stage4(120)
    stage5(180 - 360/7)
    
    thetaP=2*theta-180
    thetaPP=theta+thetaP-180
    
    drawLine((0,0),1,0)
    drawLine((0,0),1,theta)
    drawLine((1,0),1,180-theta)
    drawLine((cos(theta),sin(theta)),1,thetaP)
    drawLine((1+cos(180-theta),sin(180-theta)),1,180-thetaP)
    drawLine( ( cos(theta)+cos(thetaP),sin(theta)+sin(thetaP) ) ,1,thetaPP )
    drawLine( ( 1+cos(180-theta)+cos(180-thetaP),sin(180-theta)+sin(180-thetaP) ) ,1,180-thetaPP )
    drawLine2( ( cos(theta)+cos(thetaP)+cos(thetaPP),sin(theta)+sin(thetaP)+sin(thetaPP) ) , ( 1+cos(180-theta)+cos(180-thetaP)+cos(180-thetaPP),sin(theta)+sin(thetaP)+sin(thetaPP) ) )
    
    
def animate(i):
    
    global angle,cnt,figure,direction,stop
    
    figure.clear()
    plt.xlim(-1,2)
    plt.ylim(-1,4)
        
    if angle==135 or angle==-35: stop+=1
    if stop==5: 
        direction*=-1
        stop=0
    
    if angle<60 or (angle==60 and direction==-1): 
        if angle+direction*2.5>=-35: angle+=direction*3
    elif angle<90 or (angle==90 and direction==-1) or (angle==60 and direction==1): 
        if angle+direction*2>=60: angle+=direction*3
    elif (angle>90 and angle<=135) or (angle==90 and direction==1): 
       if angle+direction*1<=135: angle += direction*1
    
    if angle<0: stage0(angle)
    elif angle<61: stage1(angle)
    elif angle<91: stage2(angle)
    elif angle<109: stage3(angle)
    elif angle<121: stage4(angle)
    elif angle<129: stage5(angle)
    elif angle<136: stage6(angle)
    
    figure.savefig("image"+str(cnt)+".PNG")
    cnt+=1    
    
animation = animation.FuncAnimation(figure,animate,interval=20,cache_frame_data=False)
plt.show()
