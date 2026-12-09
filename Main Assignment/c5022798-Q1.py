import numpy as np
import sympy as sp

sample = np.loadtxt("input.csv", delimiter=",") # gets data from the input file

a1 = sample[0, 0]   
a2 = sample[1, 0]   
a3 = sample[2, 0]   
a4 = sample[3, 0]   
a5 = sample[4, 0] # gives the data is respective a_ value

def f(x):
    return a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x) # defines and returns the function

print("f(7) is: ", f(7)) # calculates and prints f(7)

x = sp.symbols("x") # defines x as x

first_der = sp.diff(f(x), x)     # first derivative
second_der = sp.diff(first_der, x)       # second derivative

print("The second derivative is: ", second_der) # prints the second derivative

integral = sp.integrate(f(x), (x, sp.pi, 2 * sp.sqrt(10))) # integrates f(x) using the ranges

print("The integral is: ", integral) # prints out the integral

A = sample[:, 1:6] # creates the matrix 

print("A**4 is: ", np.linalg.matrix_power(A, 4)) # prints A**4

print("The determinant of A is: ", np.linalg.det(A)) # prints det(A)

print("The inverse is: ", np.linalg.inv(A)) # prints the inverse

eigenvalues, eigenvectors = np.linalg.eig(A) # calculates the eigenvalues and eigenvectors

print("The eigenvalues are: ", eigenvalues) # prints the eigenvalues

print("The eigenvalues are: ", eigenvectors) # prints the eigenvectors

    
