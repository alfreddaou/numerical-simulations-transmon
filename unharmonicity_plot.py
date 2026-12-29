import numpy as np
import matplotlib.pyplot as plt
from charge_space import solve_charge

ng = 0.5
r_list = np.arange(1, 101)
alpha = np.zeros(100)
alpha_rel = np.zeros(100)

for i in range(100):
    E = solve_charge(r_list[i], ng, 15)[0][:3]
    E01 = E[1] - E[0]
    E12 = E[2] - E[1]
    alpha[i] = E12 - E01
    alpha_rel[i] = alpha[i] / E01

# some values for the report
for r in [1, 10, 20, 50, 100]:
    print(r, alpha[r-1], alpha_rel[r-1])

plt.figure(figsize=(10, 4))

# absolute anharmonicity
plt.subplot(1, 2, 1)
plt.plot(r_list, alpha)
plt.axhline(0, color="gray", linewidth=0.8)
plt.axhline(-1, color="gray", linestyle="--")
plt.ylim(-2, 4)
plt.xlabel("$r = E_J / E_C$")
plt.ylabel("$\\alpha / E_C$")

# relative anharmonicity
plt.subplot(1, 2, 2)
plt.plot(r_list, alpha_rel)
plt.axhline(0, color="gray", linewidth=0.8)
plt.ylim(-0.2, 0.2)
plt.xlabel("$r = E_J / E_C$")
plt.ylabel("$\\alpha_r = \\alpha / E_{01}$")

plt.tight_layout()
plt.savefig("anharmonicity.png", dpi=300)
plt.show()