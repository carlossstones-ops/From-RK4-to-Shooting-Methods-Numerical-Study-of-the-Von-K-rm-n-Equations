import numpy as np
import matplotlib.pyplot as plt

'''
İ will now attempt to solve the ...
'''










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

# Let us apply the Shooting method 
a = 0.5
b = -0.6


#Then İnitial Values are as follow 
F0 = 0
P0 = a

G0 = 1
Q0 = b

H0 = 0
h=0.001

eta_values=np.arange(0,5+h,h)

F_values = np.zeros(len(eta_values))
P_values = np.zeros(len(eta_values))

G_values = np.zeros(len(eta_values))
Q_values = np.zeros(len(eta_values))

H_values = np.zeros(len(eta_values))


F_values[0] = F0
P_values[0] = P0

G_values[0] = G0
Q_values[0] = Q0

H_values[0] = H0



last_index = 0

for i in range(len(eta_values)-1):

    last_index = i 


    F = F_values[i]
    P = P_values[i]

    G = G_values[i]
    Q = Q_values[i]

    H = H_values[i]
    
    
    k1F = h * f1(F,G,H,P,Q)

    k1P = h * f2(F,G,H,P,Q)

    k1G = h * f3(F,G,H,P,Q)

    k1Q = h * f4(F,G,H,P,Q)

    k1H = h * f5(F,G,H,P,Q)


    k2F = h * f1(
        F + k1F/2,
        G + k1G/2,
        H + k1H/2,
        P + k1P/2,
        Q + k1Q/2
    )

    k2P= h * f2(
        F + k1F/2,
        G + k1G/2,
        H + k1H/2,
        P + k1P/2,
        Q + k1Q/2
    )

    k2G= h * f3 (
        F + k1F/2,
        G + k1G/2,
        H + k1H/2,
        P + k1P/2,
        Q + k1Q/2
    )

    k2Q= h * f4(
        F + k1F/2,
        G + k1G/2,
        H + k1H/2,
        P + k1P/2,
        Q + k1Q/2
    )

    k2H= h * f5(
        F + k1F/2,
        G + k1G/2,
        H + k1H/2,
        P + k1P/2,
        Q + k1Q/2
    )

    k3F= h * f1 (
        F + k2F/2,
        G + k2G/2,
        H + k2H/2,
        P + k2P/2,
        Q + k2Q/2

    )

    k3P= h * f2(
        F + k2F/2,
        G + k2G/2,
        H + k2H/2,
        P + k2P/2,
        Q + k2Q/2

    )


    k3G= h * f3(
        F + k2F/2,
        G + k2G/2,
        H + k2H/2,
        P + k2P/2,
        Q + k2Q/2

    )

    k3Q= h * f4(
        F + k2F/2,
        G + k2G/2,
        H + k2H/2,
        P + k2P/2,
        Q + k2Q/2

    )

    k3H= h * f5(
        F + k2F/2,
        G + k2G/2,
        H + k2H/2,
        P + k2P/2,
        Q + k2Q/2

    )


    k4F= h * f1(
        F + k3F,
        G + k3G,
        H + k3H,
        P + k3P,
        Q + k3Q
    )

    k4P= h * f2(
        F + k3F,
        G + k3G,
        H + k3H,
        P + k3P,
        Q + k3Q
    )

    k4G= h * f3(
        F + k3F,
        G + k3G,
        H + k3H,
        P + k3P,
        Q + k3Q
    )

    k4Q= h * f4(
        F + k3F,
        G + k3G,
        H + k3H,
        P + k3P,
        Q + k3Q
    )

    k4H= h * f5(
        F + k3F,
        G + k3G,
        H + k3H,
        P + k3P,
        Q + k3Q
    )


    F_values[i+1] = F + (k1F + 2*k2F + 2*k3F + k4F)/6

    G_values[i+1]= G + (k1G + 2*k2G + 2*k3G + k4G)/6

    H_values[i+1]= H + (k1H + 2*k2H + 2*k3H +k4H)/6

    P_values[i+1]= P + (k1P + 2*k2P + 2*k3P +k4P)/6

    Q_values[i+1]= Q + (k1Q + 2*k2Q + 2*k3Q +k4Q)/6

    if abs(F) > 1e6 or abs(G) > 1e6:
        print("Solution blowing up")
        break


print("F(last computed) =", F_values[last_index])
print("G(last computed) =", G_values[last_index])
print("eta reached =", eta_values[last_index])


plt.plot(eta_values, F_values, label='F')

plt.plot(eta_values, G_values, label='G')

plt.plot(eta_values, H_values, label='H')

plt.xlabel('eta')
plt.ylabel('solution')

plt.legend()

plt.grid(True)

plt.show()