
import pandas as pd
import numpy as np

def perform_risk_analysis():

    # Load stock return data
    data = pd.read_csv("outputs/stock_returns.csv")

    returns = data["Return_Percentage"]

    # Calculate statistical risk measures
    mean_return = returns.mean()
    variance = returns.var(ddof=0)
    standard_deviation = np.sqrt(variance)

    # Display results
    print("\nRISK ANALYSIS")
    print("=" * 45)

    print(f"Mean Return: {mean_return:.5f}%")
    print(f"Variance: {variance:.5f}")
    print(f"Standard Deviation: {standard_deviation:.5f}%")

    # Individual asset risk
    risk_table = pd.DataFrame({
        "Asset": data["Asset"],
        "Return (%)": returns,
        "Squared Deviation": (returns - mean_return) ** 2
    })

    print("\nINDIVIDUAL ASSET RISK")
    print(risk_table.to_string(index=False))

    # Save results
    risk_table.to_csv(
        "outputs/risk_analysis_results.csv",
        index=False
    )

    print("\nRisk analysis completed successfully!")

if __name__ == "__main__":
    perform_risk_analysis()
