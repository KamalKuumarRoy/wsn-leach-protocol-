import numpy as np
import matplotlib.pyplot as plt
import json

# Simulation parameters
field_size = 100
num_nodes = 100
initial_energy = 2  # in Joules
rounds = 100
p = 0.05  # Probability of a node becoming cluster head

# Node initialization
nodes = []
for _ in range(num_nodes):
    node = {
        "x": np.random.uniform(0, field_size),
        "y": np.random.uniform(0, field_size),
        "energy": initial_energy,
        "is_alive": True
    }
    nodes.append(node)

# Base station location
bs_x, bs_y = field_size / 2, field_size + 10

# Energy model constants
E_elec = 50 * 1e-9
E_fs = 10 * 1e-12
E_mp = 0.0013 * 1e-12
E_da = 5 * 1e-9
d0 = np.sqrt(E_fs / E_mp)

# Metrics
alive_nodes_list = []
total_energy_list = []
clusters_per_round = []

for r in range(rounds):
    # Reset cluster heads
    cluster_heads = []
    for node in nodes:
        if node["is_alive"] and np.random.rand() < p:
            cluster_heads.append(node)

    # Cluster formation
    clusters_per_round.append(len(cluster_heads))

    for node in nodes:
        if not node["is_alive"]:
            continue

        # Distance to base station
        d_bs = np.sqrt((node["x"] - bs_x)**2 + (node["y"] - bs_y)**2)

        # If node is CH
        if node in cluster_heads:
            if d_bs < d0:
                node["energy"] -= (E_elec + E_da) * 4000 + E_fs * 4000 * (d_bs ** 2)
            else:
                node["energy"] -= (E_elec + E_da) * 4000 + E_mp * 4000 * (d_bs ** 4)
        else:
            # Choose nearest CH
            if cluster_heads:
                min_d = min([np.sqrt((node["x"] - ch["x"])**2 + (node["y"] - ch["y"])**2) for ch in cluster_heads])
            else:
                min_d = d_bs
            if min_d < d0:
                node["energy"] -= E_elec * 4000 + E_fs * 4000 * (min_d ** 2)
            else:
                node["energy"] -= E_elec * 4000 + E_mp * 4000 * (min_d ** 4)

        # Dead node check
        if node["energy"] <= 0:
            node["is_alive"] = False

    # Logging metrics
    alive_nodes = sum(1 for node in nodes if node["is_alive"])
    alive_nodes_list.append(alive_nodes)
    total_energy = sum(node["energy"] for node in nodes if node["energy"] > 0)
    total_energy_list.append(total_energy)

# Visualization of network
x_alive = [node["x"] for node in nodes if node["is_alive"]]
y_alive = [node["y"] for node in nodes if node["is_alive"]]
x_dead = [node["x"] for node in nodes if not node["is_alive"]]
y_dead = [node["y"] for node in nodes if not node["is_alive"]]

plt.figure(figsize=(8, 6))
plt.scatter(x_alive, y_alive, c="green", label="Alive Nodes")
plt.scatter(x_dead, y_dead, c="red", label="Dead Nodes")
plt.scatter([bs_x], [bs_y], c="blue", marker="X", s=100, label="Base Station")
plt.title("WSN Node Deployment After Simulation")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid()
plt.savefig("network_status.png")
plt.show()

# Save metrics to JSON
data = {
    "alive_nodes_per_round": alive_nodes_list,
    "total_energy_per_round": total_energy_list,
    "clusters_per_round": clusters_per_round
}

with open("metrics.json", "w") as f:
    json.dump(data, f)