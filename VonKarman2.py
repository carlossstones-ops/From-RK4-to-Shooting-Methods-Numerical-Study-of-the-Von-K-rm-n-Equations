import numpy as np
import matplotlib.pyplot as plt




def f1(F, G, H, P, Q):
    return P


def f2(F, G, H, P, Q):
    return H*P + F**2 - G**2


def f3(F, G, H, P, Q):
    return Q


def f4(F, G, H, P, Q):
    return H*Q + 2*F*G


def f5(F, G, H, P, Q):
    return -2*F

#Initial conditions

a = 0.5
b = -0.6

F0 = 0
P0 = a

G0 = 1
Q0 = b

H0 = 0

h = 0.01

eta_values = np.arange(0, 10 + h, h)

# Arrays
F_values = np.zeros(len(eta_values))
P_values = np.zeros(len(eta_values))

G_values = np.zeros(len(eta_values))
Q_values = np.zeros(len(eta_values))

H_values = np.zeros(len(eta_values))


def shoot(a, b):
    P_values[0] = a
    Q_values[0] = b

    

    # Initial entries
    F_values[0] = F0
    

    G_values[0] = G0
    

    H_values[0] = H0

    # RK4 loop
    for i in range(len(eta_values)-1):

        F = F_values[i]
        P = P_values[i]

        G = G_values[i]
        Q = Q_values[i]

        H = H_values[i]

        # k1
        k1F = h * f1(F,G,H,P,Q)
        k1P = h * f2(F,G,H,P,Q)

        k1G = h * f3(F,G,H,P,Q)
        k1Q = h * f4(F,G,H,P,Q)

        k1H = h * f5(F,G,H,P,Q)

        # k2
        k2F = h * f1(F+k1F/2,G+k1G/2,H+k1H/2,P+k1P/2,Q+k1Q/2)

        k2P = h * f2(F+k1F/2,G+k1G/2,H+k1H/2,P+k1P/2,Q+k1Q/2)

        k2G = h * f3(F+k1F/2,G+k1G/2,H+k1H/2,P+k1P/2,Q+k1Q/2)

        k2Q = h * f4(F+k1F/2,G+k1G/2,H+k1H/2,P+k1P/2,Q+k1Q/2)

        k2H = h * f5(F+k1F/2,G+k1G/2,H+k1H/2,P+k1P/2,Q+k1Q/2)

        # k3
        k3F = h * f1(F+k2F/2,G+k2G/2,H+k2H/2,P+k2P/2,Q+k2Q/2)

        k3P = h * f2(F+k2F/2,G+k2G/2,H+k2H/2,P+k2P/2,Q+k2Q/2)

        k3G = h * f3(F+k2F/2,G+k2G/2,H+k2H/2,P+k2P/2,Q+k2Q/2)

        k3Q = h * f4(F+k2F/2,G+k2G/2,H+k2H/2,P+k2P/2,Q+k2Q/2)

        k3H = h * f5(F+k2F/2,G+k2G/2,H+k2H/2,P+k2P/2,Q+k2Q/2)

        # k4
        k4F = h * f1(F+k3F,G+k3G,H+k3H,P+k3P,Q+k3Q)

        k4P = h * f2(F+k3F,G+k3G,H+k3H,P+k3P,Q+k3Q)

        k4G = h * f3(F+k3F,G+k3G,H+k3H,P+k3P,Q+k3Q)

        k4Q = h * f4(F+k3F,G+k3G,H+k3H,P+k3P,Q+k3Q)

        k4H = h * f5(F+k3F,G+k3G,H+k3H,P+k3P,Q+k3Q)

        # Update
        F_values[i+1] = F + (k1F + 2*k2F + 2*k3F + k4F)/6

        P_values[i+1] = P + (k1P + 2*k2P + 2*k3P + k4P)/6

        G_values[i+1] = G + (k1G + 2*k2G + 2*k3G + k4G)/6

        Q_values[i+1] = Q + (k1Q + 2*k2Q + 2*k3Q + k4Q)/6

        H_values[i+1] = H + (k1H + 2*k2H + 2*k3H + k4H)/6

    return eta_values, F_values, G_values, H_values



eta, F, G, H = shoot(a, b)



def endpoint_errors(a, b):

    eta, F, G, H = shoot(a, b)

    return np.array([
        F[-1],
        G[-1]
    ])




tol = 1e-6

for iteration in range(10):

    E = endpoint_errors(a, b)

    print("iteration =", iteration)
    print("a =", a)
    print("b =", b)
    print("errors =", E)

    # Small perturbation
    da = 1e-5
    db = 1e-5

    # Numerical Jacobian
    E_a = endpoint_errors(a + da, b)
    E_b = endpoint_errors(a, b + db)

    dE_da = (E_a - E) / da
    dE_db = (E_b - E) / db

    J = np.column_stack((dE_da, dE_db))

    # Newton correction
    delta = np.linalg.solve(J, -E)

    a += delta[0]
    b += delta[1]

    # convergence check
    if np.linalg.norm(E) < tol:
        print("Converged!")
        break


# Final converged solution





plt.figure(figsize=(10,6))

plt.plot(eta_values, F_values, label="F(eta)")
plt.plot(eta_values, G_values, label="G(eta)")
plt.plot(eta_values, H_values, label="H(eta)")

plt.xlabel("eta")
plt.ylabel("Profiles")
plt.title("Von Karman Similarity Solution")
plt.grid(True)
plt.legend()

plt.show()