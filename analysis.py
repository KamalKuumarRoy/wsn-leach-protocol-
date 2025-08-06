import json
import matplotlib.pyplot as plt

# Load metrics from JSON
with open("metrics.json", "r") as f:
    data = json.load(f)

alive_nodes = data["alive_nodes_per_round"]
total_energy = data["total_energy_per_round"]
clusters = data["clusters_per_round"]
rounds = list(range(1, len(alive_nodes) + 1))

# Plot Alive Nodes vs Rounds
plt.figure(figsize=(8, 6))
plt.plot(rounds, alive_nodes, color="green")
plt.title("Alive Nodes Per Round")
plt.xlabel("Round")
plt.ylabel("Alive Nodes")
plt.grid()
plt.savefig("alive_nodes_per_round.png")
plt.show()

# Plot Total Energy vs Rounds
plt.figure(figsize=(8, 6))
plt.plot(rounds, total_energy, color="orange")
plt.title("Total Energy Remaining Per Round")
plt.xlabel("Round")
plt.ylabel("Total Energy (Joules)")
plt.grid()
plt.savefig("energy_per_round.png")
plt.show()

# Plot Clusters per Round
plt.figure(figsize=(8, 6))
plt.plot(rounds, clusters, color="purple")
plt.title("Clusters Formed Per Round")
plt.xlabel("Round")
plt.ylabel("Number of Clusters")
plt.grid()
plt.savefig("clusters_per_round.png")
plt.show()

# Metrics
fnd = next((i for i, val in enumerate(alive_nodes) if val < len(alive_nodes)), None)
lnd = next((i for i, val in enumerate(alive_nodes[::-1]) if val > 0), None)
lnd = len(alive_nodes) - lnd if lnd is not None else len(alive_nodes)

print(f"🔋 First Node Dies (FND): Round {fnd}")
print(f"🪫 Last Node Dies (LND): Round {lnd}")
print(f"📈 Network Lifetime: {lnd} Rounds")