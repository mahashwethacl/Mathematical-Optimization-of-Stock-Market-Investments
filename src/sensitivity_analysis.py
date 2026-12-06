
import pandas as pd
from scipy.optimize import linprog

def perform_sensitivity_analysis():

    data = pd.read_csv("outputs/stock_returns.csv")

    returns = data["Return_Percentage"].to_numpy() / 100

    objective = -returns

    allocation_limits = [0.30, 0.40, 0.50]

    results = []

    print("\nSENSITIVITY ANALYSIS")
    print("=" * 60)

    for limit in allocation_limits:

        A_eq = [[1, 1, 1, 1]]
        b_eq = [1]

        bounds = [(0, limit)] * 4

        result = linprog(
            c=objective,
            A_eq=A_eq,
            b_eq=b_eq,
            bounds=bounds,
            method="highs"
        )

        if result.success:

            portfolio_return = sum(result.x * returns) * 100
            expected_profit = 100000 * portfolio_return / 100

            print(f"\nMaximum Allocation: {limit * 100:.0f}%")

            for i in range(len(data)):
                print(
                    f"{data['Asset'].iloc[i]}: "
                    f"{result.x[i] * 100:.2f}%"
                )

            print(f"Expected Return: {portfolio_return:.5f}%")
            print(f"Expected Profit: Rs. {expected_profit:.2f}")

            results.append({
                "Allocation_Limit": limit * 100,
                "Expected_Return": portfolio_return,
                "Expected_Profit": expected_profit
            })

        else:
            print(f"\nOptimization failed for {limit * 100:.0f}% limit")

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        "outputs/sensitivity_analysis_results.csv",
        index=False
    )

    print("\nSensitivity analysis completed successfully!")


if __name__ == "__main__":
    perform_sensitivity_analysis()
