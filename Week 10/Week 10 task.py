import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("curve-data.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]

plt.scatter(xdata,ydata)
plt.show()

def f(x, a, b, c, d):
    return a * x**3 + b * x**2 + c * x + d

fit = curve_fit(f, xdata, ydata)
print(fit[0])
a = fit[0][0]
b = fit[0][1]
c = fit[0][2]
d = fit[0][3]
print(f"{a} x^3 + {b} x^2 + {c} x + {d})")

plt.scatter(xdata,ydata) 
plt.plot(xdata, f(xdata, a, b, c, d))
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Curve Data Graph")
plt.show()
