import numpy as np

import matplotlib.pyplot as plt

L = 0.075  # m
c = 3 * 10**8
omega = 8 * c / 3
r = 2 * L
times = np.linspace(0, np.pi / omega, 12)
lengths = np.linspace(-L / 2, L / 2, 100)
# lengths, times = np.meshgrid(lengths, times)


def scriptr(t, ell):
    return np.sqrt(r**2 + ell**2 + 2 * r * ell * np.cos(omega * t))


def retarded_time(t, ell):
    return t - scriptr(t, ell) / c

for t in [0]:
    t1 = -np.tan(omega * t) * lengths
    t2 = -np.tan(omega * retarded_time(t, lengths)) * lengths
    c1 = np.where(np.sqrt(lengths**2 + t1**2) < L / 2)
    c2 = np.where(np.sqrt(lengths**2 + t2**2) < L / 2)
    plt.plot(lengths[c1], t1[c1], color="red")
    plt.plot(lengths[c2], t2[c2], color="green")

plt.xlabel("x")
plt.ylabel("y")
plt.show()

