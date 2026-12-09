from matplotlib import pyplot as plt
import math
from matplotlib import pyplot as plt

def f(x,y):
    return 2*x**2*y
def y(x):
    return math.exp(2/3*x**3)

num_steps = 10
x0 = 0
y0 = 1

xn = x0
for i in range(0,num_steps):
    xnext = xn + 0.1
    print(round(xnext,1))
    xn = xnext

yn = y0
for i in range(0,num_steps):
    ynext = yn + 0.1*f(xn,yn)
    print(ynext)
    yn=ynext



x = [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]

exact_y = [y(x_new) for x_new in x]
for x_new in x:
    print(y(x_new))
    
y = [1.2,1.44,1.728,2.0736,2.48832,2.9859839999999997,3.5831807999999996,4.299816959999999,5.159780351999999,6.191736422399999]

error = 100 * (y[-1] - exact_y[-1]) / exact_y[-1]
print("Percentage error is:", error, "%")
    
plt.plot(x,y,label="Plot of x against y")
plt.plot(x,exact_y,label="Exact solution")
plt.legend()
plt.show()
