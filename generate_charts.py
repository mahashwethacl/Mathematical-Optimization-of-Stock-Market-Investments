import matplotlib.pyplot as plt

# Chart 1: Portfolio Allocation
assets = ["Virat Industries", "KPI Green Energy", "Physics Wallah", "Tata Gold"]
allocation = [0, 40, 20, 40]

plt.figure(figsize=(9, 5))
plt.bar(assets, allocation)
plt.title("Optimal Portfolio Allocation")
plt.xlabel("Assets")
plt.ylabel("Allocation (%)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("allocation_chart.png", dpi=300)
plt.close()

# Chart 2: Portfolio Comparison
strategies = ["Optimal Portfolio", "Equal Weight", "Gold Only"]
returns = [0.28018, -0.98901, 3.18519]

plt.figure(figsize=(8, 5))
plt.bar(strategies, returns)
plt.title("Portfolio Strategy Comparison")
plt.ylabel("Expected Return (%)")
plt.axhline(y=0)
plt.tight_layout()
plt.savefig("portfolio_comparison.png", dpi=300)
plt.close()

print("Both charts generated successfully!")
