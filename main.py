
from returns import calculate_returns
from portfolio_optimization import optimize_portfolio
from risk_analysis import perform_risk_analysis
from sensitivity_analysis import perform_sensitivity_analysis

def main():

    print("=" * 55)
    print("MATHEMATICAL OPTIMIZATION OF STOCK MARKET INVESTMENTS")
    print("=" * 55)

    print("\nSTEP 1: STOCK RETURN CALCULATION")
    calculate_returns()

    print("\nSTEP 2: PORTFOLIO OPTIMIZATION")
    optimize_portfolio()

    print("\nSTEP 3: RISK ANALYSIS")
    perform_risk_analysis()

    print("\nSTEP 4: SENSITIVITY ANALYSIS")
    perform_sensitivity_analysis()

    print("\n" + "=" * 55)
    print("PROJECT EXECUTION COMPLETED SUCCESSFULLY!")
    print("=" * 55)


if __name__ == "__main__":
    main()
