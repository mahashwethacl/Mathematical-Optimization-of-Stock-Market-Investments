
import pandas as pd
from scipy.optimize import linprog

def optimize_portfolio():

    data = pd.read_csv("outputs/stock_returns.csv")

    returns = data["Return_Percentage"].to_numpy() / 100

    objective = -returns

    A_eq = [[1, 1, 1, 1]]
    b_eq = [1]

    bounds = [(0, 0.40)] * 4

    result = linprog(
        c=objective,
        A_eq=A_eq,
        b_eq=b_eq,
        bounds=bounds,
        method="highs"
    )

    if result.success:

        data["Optimal_Weight"] = result.x
        data["Investment_Rs"] = result.x * 100000

        portfolio_return = sum(result.x * returns) * 100
        expected_profit = 100000 * portfolio_return / 100

        print("\nOPTIMAL PORTFOLIO")
        print(data[[
            "Asset",
            "Optimal_Weight",
            "Investment_Rs"
        ]].to_string(index=False))

        print(f"\nExpected Return: {portfolio_return:.5f}%")
        print(f"Expected Profit: Rs. {expected_profit:.2f}")

        data.to_csv("outputs/optimal_portfolio.csv", index=False)

    else:
        print("Optimization failed:", result.message)


if __name__ == "__main__":
    optimize_portfolio()
