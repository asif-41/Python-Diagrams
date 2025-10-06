import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.style as style
from scipy.integrate import quad
import math

"""

PIVOT = [x,y]                                                                                      W
H = height = 10                                                                             ----------------
W = width = 3                                                                               |              |
D = depth                                                                                   |              |
d = diagonal                                                                                |              |
ThetaF = tan-1 (W/H)                                                                        |              |
ThetaI = ThetaF + pi/2                                                                      |              |
Theta = angle at time T                                                                     |              |
time flowing as 30FPS                                                                       |              |  H
                                                                                            |              |
Mass M = 0.2Kg                                                                              |              |
Inertia I = M(H*H+W*W)/3                                                                    |              |
gravity G = 9.8ms-2                                                                         |              |
Initial velocity W0                                                                         |              |
        W0 must be greater                                                                  |              |
        than sqrt( M*G*(d-H)/I)                                                             |              |
constant A = W0*W0 + M*G*H/I                                                                ---------------- (x,y)
constant B = M*G*d/I   
Total_time = Integration between ThetaI,ThetaF

                                          Theta
                    [          1        ]
time = integration  | ----------------- |
                    [  sqrt( A-Bsinx )  ]
                                          ThetaI
"""

global PIVOT, Interval, delay
global H, W, D, d, ThetaF, ThetaI, Theta, Total_time, time
global M, I, G, W0, A, B, C

PIVOT = [0, 0]
H = 10
W = 3
D = 0
d = math.sqrt(H * H + W * W)
ThetaF = math.atan(W / H)
ThetaI = ThetaF + np.pi / 2
Theta = ThetaI
M = 50
I = M * (H * H + W * W) / 3
G = 9.8
minW = math.sqrt(M * G * (d - H) / I)
W0 = minW
A = W0 + W0 + M * G * H / I
B = M * G * d / I


def func(x):
    return 1 / math.sqrt(A - B * math.sin(x))


def Integrate(angle):
    (integ, err) = quad(func, min(angle, ThetaI), max(angle, ThetaI))
    return integ


def AngleAtTime(t):

    global ThetaF, ThetaI, Total_time

    l = ThetaF
    r = ThetaI
    eps = 1e-9
    if Total_time - t < 0:
        return l

    for i in range(0, 100, 1):
        m = (l + r) / 2
        area = Integrate(m)

        if abs(area - t) < eps:
            return m
        elif area > t:
            l = m
        else:
            r = m


delay = 0
Interval = 24
Total_time = Integrate(ThetaF) * 1000 + Interval
time = 0
fig = plt.figure(figsize=(5, 5))
plt.xlim(-6, 15)
plt.ylim(-6, 15)


def angle():

    global Theta, time
    t = time / 1000
    Theta = AngleAtTime(t)
    if Theta == None:
        Theta = ThetaF


def findPoint(loc, a, dist):
    ret = [loc[0] + dist * math.cos(a), loc[1] + dist * math.sin(a)]
    return ret


def Draw():
    global H, W, d, Theta, ThetaF, PIVOT

    x = [PIVOT[0]]
    y = [PIVOT[1]]

    a = [Theta - ThetaF, Theta, Theta - ThetaF + np.pi / 2]
    dist = [H, d, W]

    for i in range(0, 3, 1):
        p = findPoint(PIVOT, a[i], dist[i])
        x.append(p[0])
        y.append(p[1])

    plt.clf()
    plt.xlim(-6, 15)
    plt.ylim(-6, 15)
    plt.plot([-6, 15], [-0.22, -0.22], linewidth="2", color="red")
    plt.fill(x, y, facecolor="none", edgecolor="lightblue", linewidth=5)
    # plt.show()


def animate(i):
    global Theta, ThetaF, time, Interval
    Draw()
    if Theta <= ThetaF:
        return
    time += Interval
    angle()


style.use("fivethirtyeight")
ani = animation.FuncAnimation(fig, animate, interval=Interval, cache_frame_data=False)
plt.show()