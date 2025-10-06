import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.style as style
from scipy.integrate import quad
import math

global frame
frame = 1

global center,body,bodyAngle,head,width,base
global thigh,thighAngle,leg,legAngle,legTip,legTipAngle
global arm,armAngle,forearm,forearmAngle,armTip,armTipAngle

base = -0.82
width = 2.25
body = 2
head = 0.75
thigh = 1.25
leg = thigh*1.1
legTip = 0.25
arm = 1.15
forearm = arm*1.025
armTip = 0.25

fig = plt.figure(figsize=(10,10))
ax = plt.subplot()
style.use("fivethirtyeight")

def sin(angle,eps): 
    ret = math.sin(math.radians(angle))
    if abs(ret)<eps: return 0
    else: return ret
    
def cos(angle,eps): 
    ret = math.cos(math.radians(angle))
    if abs(ret)<eps: return 0
    else: return ret
    
def drawLine(start,length,angle,width):
    x = [start[0]]
    y = [start[1]]
    x.append(x[0]+length*cos(angle,1e-5))
    y.append(y[0]+length*sin(angle,1e-5))
        
    plt.plot(x,y,color="black",linewidth=width)

def drawCircle(start,radius):
    circle = plt.Circle((start[0],start[1]+radius),radius,color="black",fill=False,linewidth=3)
    ax.add_artist(circle)    
    
def at(start,length,angle):
    ret = [start[0]+length*cos(angle,1e-5),start[1]+length*sin(angle,1e-5)]
    return ret

def drawFrame():
    
    global center,body,bodyAngle,head,width,base
    global thigh,thighAngle,leg,legAngle,legTip,legTipAngle
    global arm,armAngle,forearm,forearmAngle,armTip,armTipAngle

    plt.cla()
    plt.xlim(-7,7)
    plt.ylim(-7,7)
    plt.plot([-7,7],[base,base],color="red",linewidth=1)
    

    #Drawing body
    drawLine(center,body,bodyAngle,width)
    #Drawing thighs
    drawLine(center,thigh,thighAngle[0],width)
    drawLine(center,thigh,thighAngle[1],width)
    #Drawing legs
    drawLine(at(center,thigh,thighAngle[0]),leg,legAngle[0],width)
    drawLine(at(center,thigh,thighAngle[1]),leg,legAngle[1],width)
    #Drawing legTips
    drawLine(at(at(center,thigh,thighAngle[0]),leg,legAngle[0]),legTip,legTipAngle[0],width)
    drawLine(at(at(center,thigh,thighAngle[1]),leg,legAngle[1]),legTip,legTipAngle[1],width)
    #Drawing head
    drawCircle(at(center,body,bodyAngle),head)
    #Drawing arm
    drawLine(at(center,body*0.9,bodyAngle),arm,armAngle[0],width)
    drawLine(at(center,body*0.9,bodyAngle),arm,armAngle[1],width)
    #Drawing forearm
    drawLine(at(at(center,body*0.9,bodyAngle),arm,armAngle[0]),forearm,forearmAngle[0],width)
    drawLine(at(at(center,body*0.9,bodyAngle),arm,armAngle[1]),forearm,forearmAngle[1],width)
    #Drawing armTips
    drawLine(at(at(at(center,body*0.9,bodyAngle),arm,armAngle[0]),forearm,forearmAngle[0]),armTip,armTipAngle[0],width)
    drawLine(at(at(at(center,body*0.9,bodyAngle),arm,armAngle[1]),forearm,forearmAngle[1]),armTip,armTipAngle[1],width)

def setFrame(id):
    
    global center,bodyAngle
    global thighAngle,legAngle,legTipAngle
    global armAngle,forearmAngle,armTipAngle
    
    if id==1:
        center = [1,1]
        bodyAngle = 120
        thighAngle = [270+60,270-25]
        legAngle = [270-30,270-70]
        legTipAngle = [0,270-10]
        armAngle = [270+70,270+50]
        forearmAngle = [270+170,270+180]
        armTipAngle = [135,115]
    
    drawFrame()
setFrame(1)

"""
def animate(i):
    
    global frame
    frame += 1
    
    #setFrame(frame % 4)
    setFrame(1)
    
ani = animation.FuncAnimation(fig,animate,interval=100)
"""



        

