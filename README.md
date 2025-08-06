# Energy-Efficient Routing in Wireless Sensor Networks using LEACH Protocol

This project simulates a Wireless Sensor Network (WSN) using the LEACH protocol to study energy efficiency, clustering behavior, and network lifetime.

## 📌 Features

- 2D Sensor Node Deployment
- Random Cluster Head Selection (LEACH)
- Tracks:
  - Alive nodes per round
  - Total energy consumption
  - Number of clusters per round
- Data Visualization using matplotlib

## 🛠️ Files

- `main.py` – Runs the simulation and generates data
- `analysis.py` – Plots graphs for energy and alive nodes
- `metrics.json` – Auto-generated metrics used for plotting
- `report.pdf` – Final project report (optional)

## 📊 Sample Output

- Line graph of energy decay over rounds
- Number of alive nodes per round
- Cluster count per round

## 🧪 How to Run

```bash
# Step 1: Run main.py
python3 main.py

# Step 2: Run analysis
python3 analysis.py