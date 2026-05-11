import numpy as np
import matplotlib.pyplot as plt


# Differential equation
def f(x, y):
    return -y
'''
if our ODE were to involve logarithmic , trigonometric , exponential or power function , we simply use numpy to change def f(x,y)
By  returning : 
np.sin(x)
np.cos(x)
np.tan(x)

np.log(x)      # natural logarithm ln(x)
np.exp(x)      # e^x

np.sqrt(x)
For  example y'=sinx-y
def f(x, y):
    return np.sin(x) - y

for y'=e^(-x) +ln(x+1)
def f(x, y):
    return np.exp(-x) + np.log(x + 1)
'''

# RK4 step
def rk4_step(f, x, y, h):

    k1 = f(x, y)

    k2 = f(x + h/2, y + h*k1/2)

    k3 = f(x + h/2, y + h*k2/2)

    k4 = f(x + h, y + h*k3)

    return y + (h/6)*(k1 + 2*k2 + 2*k3 + k4)


# Parameters
h = 0.1
x_max = 5

# Mesh
x_values = np.arange(0, x_max + h, h)  # why ? Because np.arange does not include right_most mesh point

# Initial condition
y = 1.0

# Store solution
y_values = [y]

# March forward
for x in x_values[:-1]:

    y = rk4_step(f, x, y, h)

    y_values.append(y)


# Exact solution
exact = np.exp(-x_values)

# Plot
plt.plot(x_values, y_values, label="RK4")
plt.plot(x_values, exact, "--", label="Exact")

plt.legend()
plt.grid()

plt.show()