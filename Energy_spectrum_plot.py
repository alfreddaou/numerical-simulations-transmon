import numpy as np
import matplotlib.pyplot as plt
from charge_space import solve_charge

r_list = [1, 10, 20, 50]
ng_list = np.linspace(-1, 1, 201)

plt.figure(figsize=(10, 8))

for p in range(4):
    # energies for this value of r
    r = r_list[p]
    levels = np.zeros((201, 3))
    for i in range(201):
        levels[i] = solve_charge(r, ng_list[i], 15)[0][:3]

    # plot number p + 1
    plt.subplot(2, 2, p + 1)
    plt.plot(ng_list, levels[:, 0])
    plt.plot(ng_list, levels[:, 1])
    plt.plot(ng_list, levels[:, 2])
    plt.xlabel("$n_g$")
    plt.ylabel("$E / E_C$")
    plt.title("r = " + str(r))


plt.figlegend(["$E_0$", "$E_1$", "$E_2$"], loc="upper center", ncol=3)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("levels_ng.png", dpi=300)
plt.show()