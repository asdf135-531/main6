import random
import math
import matplotlib
from matplotlib import pyplot as plt

class source:
    def __init__(self,x0,y0,z0):
        self.x0 = x0
        self.y0 = y0
        self.z0 = z0

    def direct(self):
        while True:
            l = random.uniform(-1, 1)
            n = random.uniform(-1, 1)
            m = random.uniform(-1, 1)
            len = (l ** 2 + n ** 2 + m ** 2) ** 0.5
            if len < 1:
                break
        l = l / len
        n = n / len
        m = m / len
        return l,n,m


print('ввести радиус сферы')
R=float(input())
N=1000
z0=[]
p=[]
for i in range(100):
    z0.append(i)
    s=source(0,0,i)
    count=0
    for j in range(N):
        l,n,m = s.direct()
        a=l**2+m**2+n**2
        b=2*(l*s.x0+n*s.y0+m*s.z0)
        c=s.x0**2+s.y0**2+s.z0**2-R**2
        d=b**2-4*a*c
        if d>=0:
            t=(-b+d**0.5)/(2*a)
            if t>0:
                count+=1
    p.append(count/N)

plt.plot(z0, p)
plt.show()