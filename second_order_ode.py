import numpy as np
import matplotlib.pyplot as plt

'''
We want to solve y''=-y with  RK4 . But RK4 only knows how to solve first-order ODE . What do we do ? 
We introduce the derivative of y as v , i.e y'=v therefore y''=v' .So our equation becomes v'=-y . We get a system of ODE where :
(1) v'=-y , (2) v=y'
'''


# ============================================
# System:
# y' = v
# v' = -y
# ============================================

def f1(x, y, v):   # Notice here we noe have 3 variables unlike the first order ODE where we only had 2
    return v


def f2(x, y, v):
    return -y


# Step size
h = 0.1

# Interval
x0 = 0
x_max = 10

# Initial conditions
y0 = 1
v0 = 0

# Grid
x_values = np.arange(x0, x_max + h, h)

# Arrays
y_values = np.zeros(len(x_values))
v_values = np.zeros(len(x_values))

# Initial values
y_values[0] = y0
v_values[0] = v0


# ============================================
# RK4 LOOP
# ============================================

for i in range(len(x_values) - 1):

    x = x_values[i]
    y = y_values[i]
    v = v_values[i]

    # k1
    k1y = h * f1(x, y, v)
    k1v = h * f2(x, y, v)

    # k2
    k2y = h * f1(x + h/2, y + k1y/2, v + k1v/2)
    k2v = h * f2(x + h/2, y + k1y/2, v + k1v/2)

    # k3
    k3y = h * f1(x + h/2, y + k2y/2, v + k2v/2)
    k3v = h * f2(x + h/2, y + k2y/2, v + k2v/2)

    # k4
    k4y = h * f1(x + h, y + k3y, v + k3v)
    k4v = h * f2(x + h, y + k3y, v + k3v)

    # Update
    y_values[i+1] = y + (k1y + 2*k2y + 2*k3y + k4y)/6

    v_values[i+1] = v + (k1v + 2*k2v + 2*k3v + k4v)/6


# ============================================
# Plot
# ============================================

plt.plot(x_values, y_values, label="y(x)")
plt.plot(x_values, v_values, label="v(x)=y'(x)")

plt.xlabel("x")
plt.ylabel("Solution")
plt.title("Second Order ODE using RK4")
plt.grid(True)
plt.legend()

plt.show()