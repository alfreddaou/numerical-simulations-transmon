import numpy as np
import matplotlib.pyplot as plt
from charge_space import solve_charge

r_list = np.arange(1, 101)
eps = np.zeros((100, 3))

for i in range(100):
    E_0 = solve_charge(r_list[i], 0, 15)[0][:3]
    E_half = solve_charge(r_list[i], 0.5, 15)[0][:3]
    eps[i] = np.abs(E_half - E_0)

# some values for the report
for r in [1, 10, 20, 50, 100]:
    print(r, eps[r-1])

plt.semilogy(r_list, eps[:, 0], label="$E_0$")
plt.semilogy(r_list, eps[:, 1], label="$E_1$")
plt.semilogy(r_list, eps[:, 2], label="$E_2$")
plt.xlabel("$r = E_J / E_C$")
plt.ylabel("$|\\epsilon_j| / E_C$")
plt.legend()
plt.savefig("charge_dispersion.png", dpi=300)
plt.show()