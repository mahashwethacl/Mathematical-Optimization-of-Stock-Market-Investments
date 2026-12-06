import pandas as pd
from scipy.optimize import linprog

def main():

    print("=" * 55)
    print("MATHEMATICAL OPTIMIZATION OF STOCK MARKET INVESTMENTS")
    print("=" * 55)

    print("\nSTEP 1: STOCK RETURN CALCULATION")

    data = pd.read_csv("data/stock_prices.csv")

    data["Return_Percentage"] = (
        (data["Current_Price"] - data["Previous_Price"])
        / data["Previous_Price"]
    ) * 100

    print(data[["Asset", "Return_Percentage"]].to_string(index=False))

    data.to_csv("outputs/stock_returns.csv", index=False)

    print("\nSTEP 2: PORTFOLIO OPTIMIZATION")

    returns = data["Return_Percentage"].to_numpy() / 100

    result = linprog(
        c=-returns,
        A_eq=[[1, 1, 1, 1]],
        b_eq=[1],
        bounds=[(0, 0.40)] * 4,
        method="highs"
    )

    if not result.success:
        print("Optimization failed:", result.message)
        return

    data["Optimal_Weight"] = result.x
    data["Investment_Rs"] = result.x * 100000

    portfolio_return = sum(result.x * returns) * 100
    expected_profit = 100000 * portfolio_return / 100

    print(data[["Asset", "Optimal_Weight", "Investment_Rs"]].to_string(index=False))
    print(f"Expected Return: {portfolio_return:.5f}%")
    print(f"Expected Profit: Rs. {expected_profit:.2f}")

    data.to_csv("outputs/optimal_portfolio.csv", index=False)

    print("\nSTEP 3: RISK ANALYSIS")

    mean_return = data["Return_Percentage"].mean()
    variance = data["Return_Percentage"].var(ddof=0)
    std_dev = variance ** 0.5

    print(f"Mean Return: {mean_return:.5f}%")
    print(f"Variance: {variance:.5f}")
    print(f"Standard Deviation: {std_dev:.5f}%")

    print("\nSTEP 4: SENSITIVITY ANALYSIS")

    for limit in [0.30, 0.40, 0.50]:

        sensitivity = linprog(
            c=-returns,
            A_eq=[[1, 1, 1, 1]],
            b_eq=[1],
            bounds=[(0, limit)] * 4,
            method="highs"
        )

        if sensitivity.success:
            new_return = sum(sensitivity.x * returns) * 100
            print(f"Allocation limit {limit * 100:.0f}%: Return {new_return:.5f}%")

    print("\nPROJECT EXECUTION COMPLETED SUCCESSFULLY!")

if __name__ == "__main__":
    main()
