import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("curve-data.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]

plt.scatter(xdata,ydata)
plt.show()


