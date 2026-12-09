import sympy as sp

x = sp.symbols("x") # defines x as x


def f(x):
    return sp.sin(x**2 + 3) - (sp.exp(x) - 5*x**3 + 6*x**2 - 4) # defines the equation


derivative = sp.diff(f(x), x) # find the derivative

guesses = [0, 1, 2, 3]

for guess in guesses: # test each of my guesses

    print("The first guess is:", guess)

    xn = guess

    for i in range(10): # runs the loop up to 10 times

        y = f(x).subs(x, xn).evalf() # let y be the function with x replaced by xn
        derivative_y = derivative.subs(x, xn).evalf() # the derivative of y does the same thing

        xnew = xn - y / derivative_y # use the Newton-Raphson formula

        print("x =", xnew) #  prints the value of x after the Newton-Raphson formula is applied

        if abs(xnew - xn) < 0.00000001: # checks to see if x is converging
            print("The solution for", guess, "is: ", xnew) # prints the value that x has converged
            break

        xn = xnew

    


