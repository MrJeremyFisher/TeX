import numpy as np

import matplotlib.pyplot as plt

L = 0.075  # m
c = 3 * 10**8
omega = 8 * c / 3
r = 2 * L
times = np.linspace(0, np.pi / omega, 100)
lengths = np.linspace(-L / 2, L / 2, 100)
# lengths, times = np.meshgrid(lengths, times)


def scriptr(t, ell):
    return np.sqrt(r**2 + ell**2 + 2 * r * ell * np.cos(omega * t))


def retarded_time(t, ell):
    return t - scriptr(t, ell) / c


ax = plt.figure().add_subplot(projection='3d')

for t in times:
    t1 = -np.tan(omega * t) * lengths
    c1 = np.where(np.sqrt(lengths**2 + (t1)**2) < L / 2)
    ax.plot(xs=lengths[c1], ys=(t1)[c1], zs=t, color="red")
    t2 = -np.tan(omega * retarded_time(t, lengths)) * lengths
    c2 = np.where(np.sqrt(lengths**2 + (t2)**2) < L / 2)
    ax.plot(xs=lengths[c2], ys=t2[c2], zs=t, color="green")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("time (s)")
plt.show()
