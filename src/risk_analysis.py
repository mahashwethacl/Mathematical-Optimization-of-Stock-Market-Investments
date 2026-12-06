
import pandas as pd
import numpy as np

def perform_risk_analysis():

    data = pd.read_csv("outputs/stock_returns.csv")

    returns = data["Return_Percentage"]

    mean_return = returns.mean()
    variance = returns.var(ddof=0)
    standard_deviation = np.sqrt(variance)

    print("\nRISK ANALYSIS")
    print("-" * 45)

    print(f"Mean Return: {mean_return:.5f}%")
    print(f"Variance: {variance:.5f}")
    print(f"Standard Deviation: {standard_deviation:.5f}%")

    print("\nINDIVIDUAL ASSET RISK")

    risk_table = pd.DataFrame({
        "Asset": data["Asset"],
        "Return (%)": returns,
        "Squared Deviation": (returns - mean_return) ** 2
    })

    print(risk_table.to_string(index=False))

    print("\nRISK ANALYSIS COMPLETED!")

    risk_table.to_csv(
        "outputs/risk_analysis_results.csv",
        index=False
    )

if __name__ == "__main__":
    perform_risk_analysis()
