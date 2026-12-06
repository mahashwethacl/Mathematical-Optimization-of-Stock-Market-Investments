import pandas as pd

data = pd.read_csv("data/stock_prices.csv")

data["Return_Percentage"] = (
    (data["Current_Price"] - data["Previous_Price"])
    / data["Previous_Price"]
) * 100

print("\nSTOCK RETURNS")
print(data[["Asset", "Return_Percentage"]].to_string(index=False))

data.to_csv("outputs/stock_returns.csv", index=False)

print("\nResults saved successfully!")
