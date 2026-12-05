# 






Introduction:
This project presents a quantitative analysis and optimization of a four-asset investment portfolio comprising Virat Industries (VR), KPI Green Energy (KP), Physics Wallah (PHI), and Tata Gold. Using historical price data, simple returns are computed for each asset and then integrated into a linear programming model that maximizes expected portfolio return subject to budget, diversification, and non-negativity constraints. The study illustrates core concepts of modern portfolio theory—return estimation, risk measurement via variance and standard deviation, and the role of covariance in diversification—while highlighting practical limitations when only limited price observations are available. By comparing equal-weight, optimized, and concentrated portfolio strategies, and by conducting sensitivity analysis on allocation caps and return assumptions, the project demonstrates how mathematical optimization can guide more informed, disciplined investment decisions.

1: STOCK RETURN AND RISK ANALYSIS:
  Introduction to Stock Price Analysis;
The analysis of stock prices constitutes the foundational step in any quantitative investigation of investment portfolios. Stock prices represent the market's collective assessment of an asset's value at any given point in time, reflecting a complex interplay of fundamental factors, market sentiment, and macroeconomic conditions. For the purposes of mathematical portfolio optimization, historical price data serve as the primary empirical input from which return distributions and risk parameters are estimated. The transformation of raw price data into meaningful statistical measures requires careful mathematical treatment and systematic analysis.Price movements in financial markets are inherently stochastic in nature, exhibiting patterns that are neither perfectly deterministic nor entirely random. The analysis of these movements begins with the examination of price levels at discrete points in time, typically recorded at daily, weekly, or monthly intervals. The relationship between prices at different time periods provides the basis for calculating returns, which represent the relative change in value over the observation period. This transformation from prices to returns is essential because returns, unlike prices, possess statistical properties that make them suitable for mathematical modelling and optimization.
1.1 Description of the Selected Assets:
The four assets selected for this study represent diverse investment opportunities with distinct characteristics and market behaviours. A detailed description of each asset is provided below:
Virat Industries Ltd is an Indian manufacturer and exporter of premium cotton dress and sports socks, incorporated in 1995 and based in Gujarat. It uses computerized knitting machines from Italy and Korea to serve mainly European markets and has shown strong profit growth over the last five years.
The company is listed as a small-cap textile stock on NSE/BSE (symbol: VIRAT), with its share price recently around ₹430–₹440 and a market cap in the small-cap range.kotakneo+2
KPI Green Energy Ltd, part of the KP Group, is a Gujarat-based renewable energy company (incorporated in 2008) that develops, owns, and operates solar and wind–solar hybrid power plants. It works both as an Independent Power Producer (IPP) and as an EPC/service provider for captive power projects under its “Solarism” brand, with over 445 MW energized by FY24.
Its shares trade on NSE/BSE (KPIGREEN / 542323) with a market cap of roughly ₹6,000 crore; the stock has been volatile, recently near ₹303 after a 52‑week range of about ₹301–₹542.kotakneo+2
Tata Gold refers to Tata Mutual Fund’s gold-linked investment products, primarily the Tata Gold Exchange Traded Fund (ETF) and its Fund-of-Fund variant, which track the domestic price of gold. These schemes offer investors a liquid, regulated way to gain exposure to gold prices without holding physical gold.
The Tata Gold ETF is listed on NSE/BSE (symbol: TATAGOLD) and trades like a stock, with recent prices around ₹14.8–₹14.9 per unit; the FoF version reports a NAV around ₹23.4 and large assets under management.kotakneo+3
Physics Wallah is an Indian edtech company founded by Alakh Pandey that provides affordable, high-quality test-prep and academic content for school and competitive exams (JEE, NEET, CUET, etc.) via YouTube and its app. It has grown into a large, vernacular-first learning platform with a strong focus on accessibility and low-cost subscriptions.kotakneo+2
As of now, Physics Wallah is a privately held company and does not have a listed share price on Indian stock exchanges; any public-market exposure would come only if/when it launches an IPO or gets listed.
Table 1.1: Previous and Current Prices of Selected Assets
Asset
Previous Price (₹)
Current Price (₹)
VR
399.80
384.85
KP
398.70
392.45
PHI
125.39
123.09
Tata Gold
13.50
13.93

Return Calculation Formula:
The simple return of an asset, denoted by Rᵢ, is calculated using the following formula:Rᵢ = (P₁ − P₀) / P₀
where:
(P0) = Previous price (price at the beginning of the observation period)
(P1) = Current price (price at the end of the observation period)
The numerator ((P1 - P0)) represents the absolute change in the asset's price, while the denominator (P0) represents the initial investment value. Dividing the price change by the initial price gives the simple return, which measures the gain or loss per unit of investment.
To express the return as a percentage, the simple return is multiplied by 100:
Rᵢ (%) = ((P₁ − P₀) / P₀) × 100
where:
(R-i(%)) = Percentage return of asset i
The percentage return is easier to interpret because it shows how much the investment has increased or decreased in percentage terms. A positive percentage indicates that the asset has generated a profit, whereas a negative percentage indicates a loss. This measure is widely used in portfolio analysis because it enables meaningful comparisons between assets with different price levels and helps investors evaluate investment performance over a specified period.
1.3 Return Calculations:
The return calculations for each asset are performed systematically using the prescribed formula. Each calculation is presented below with all intermediate steps.
1. Calculation of Return for VR
Previous Price, P₀ = ₹399.80
Current Price, P₁ = ₹384.85
Change in Price = P₁ − P₀ = ₹384.85 − ₹399.80 = −₹14.95
The simple return is: RVR = −14.95 / 399.80 = −0.037394
The percentage return is: RVR (%) = −0.037394 × 100 = −3.7394%
The negative return indicates that VR experienced a capital loss during the observation period, with the asset price decreasing by approximately 3.74%.
2.Calculation of Return for KP:
Previous Price, P₀ = ₹398.70
Current Price, P₁ = ₹392.45
Change in Price = P₁ − P₀ = ₹392.45 − ₹398.70 = −₹6.25
The simple return is: RKP = −6.25 / 398.70 = −0.015676
The percentage return is: RKP (%) = −0.015676 × 100 = −1.5676%
The negative return shows that KP also experienced a decline in value. However, its loss of approximately 1.57% is smaller than that of VR
3.Calculation of Return for PHI:
Previous Price, P₀ = ₹125.39
Current Price, P₁ = ₹123.09
Change in Price = P₁ − P₀ = ₹123.09 − ₹125.39 = −₹2.30
The simple return is: RPHI = −2.30 / 125.39 = −0.018341
The percentage return is: RPHI (%) = −0.018341 × 100 = −1.8341%
The return for PHI is approximately −1.83%, indicating a moderate decline in the asset's value during the observation period.
4.Calculation of Return for Tata Gold:
Previous Price, P₀ = ₹13.50
Current Price, P₁ = ₹13.93
Change in Price = P₁ − P₀ = ₹13.93 − ₹13.50 = ₹0.43
The simple return is: RTata Gold = 0.43 / 13.50 = 0.031852
The percentage return is: RTata Gold (%) = 0.031852 × 100 = 3.1852%
Unlike the other assets, Tata Gold generated a positive return. Its price increased by approximately 3.19%, indicating a capital gain over the observation period.
Table 1.2: Calculated Returns for Selected Assets
Asset
Previous Price (₹)
Current Price (₹)
Price Change (₹)
Simple Return
Percentage Return (%)
VR
399.80
384.85
-14.95
-0.037394
-3.7394
KPI
398.70
392.45
-6.25
-0.015676
-1.5676
PHY
125.39
123.09
-2.30
-0.018341
-1.8341
Tata Gold
13.50
13.93
0.43
0.031852
3.1852

Table 1.2 presents the calculated simple and percentage returns for the selected assets. The results show significant variation in investment performance across the four assets. VR recorded the lowest return of −3.7394%, indicating the largest decline in value during the observation period. KP and PHI also generated negative returns of −1.5676% and −1.8341%, respectively, reflecting moderate losses.
In contrast, Tata Gold was the only asset to produce a positive return of 3.1852%, indicating an appreciation in its market value over the same period. These differences in returns highlight the varying performance of the assets and provide the foundation for the subsequent risk analysis. Understanding these return patterns is essential for portfolio optimization, as diversification seeks to combine assets with different return characteristics to achieve a desirable balance between risk and return
1.4 Average Return Calculation:
The average return, represented by R̄ (R bar), measures the central tendency of the returns of the selected assets. It is calculated as the arithmetic mean of the individual asset returns. Average Return (R̄) = (R₁ + R₂ + ... + Rₙ) / n
where:
R̄ = Average return
R₁, R₂, ..., Rₙ = Individual asset returns
n = 4 = Number of assets in the portfolio
Substituting the calculated returns: 
R̄ = [(-0.037394) + (-0.015676) + (-0.018341) + (0.031852)] / 4
R̄ = -0.039559 / 4 = -0.009890
The average return expressed as a percentage is:  
Average Return (%) = -0.009890 × 100 = -0.9890%
The negative average return indicates that, on average, the selected assets declined in value during the observation period. However, this value represents an equally weighted average of all four assets and may not reflect the return of a portfolio with different investment allocations.

1.5 Deviations from the Mean:
The deviation from the mean measures how far each asset's return differs from the average return. It is calculated as: Deviation = Individual Return − Average Return
For Virat Industries: Deviation = -0.037394 − (-0.009890) = -0.027504
For KPI Green Energy:  Deviation = -0.015676 − (-0.009890) = -0.005786
For Physics Wallah:Deviation = -0.018341 − (-0.009890) = -0.008451
For Tata Gold:Deviation = 0.031852 − (-0.009890) = 0.041742
These deviations show that VR has the largest negative deviation, meaning its return is farthest below the average. In contrast, Tata Gold has the largest positive deviation, indicating that its return is well above the average.
1.6 Squared Deviations:
The squared deviation of each asset is obtained by squaring its deviation from the mean.
Virat Industries: (-0.027504)² = 0.0007565
KPI Green Energy: (-0.005786)² = 0.0000335
Physics Wallah: (-0.008451)² = 0.0000714
Tata Gold:(0.041742)² = 0.0017424
The sum of the squared deviations is: 
0.0007565 + 0.0000335 + 0.0000714 + 0.0017424 = 0.0026038
The squared deviations eliminate negative signs and provide the basis for calculating the variance.
1.7 Variance Calculation:
Variance measures the average squared deviation of returns from the mean and represents the overall variability of the returns.
The variance formula is: Variance = (Sum of Squared Deviations) / n
Substituting the calculated values: Variance = 0.0026038 / 4 = 0.00065095
A larger variance indicates greater fluctuations in asset returns and therefore a higher level of investment risk. Conversely, a smaller variance indicates that returns are more stable and consistent
1.8 Standard Deviation Calculation:
The standard deviation is the square root of the variance and is one of the most widely used measures of investment risk. Standard Deviation = √Variance
Substituting the calculated variance:
           Standard Deviation = √0.00065095 = 0.02551
Expressing the standard deviation as a percentage:
           Standard Deviation (%) = 0.02551 × 100 = 2.551%
The Standard deviation measures the typical variation of returns from the average. A value of 2.551% means returns generally deviate from the average by about 2.55 percentage points. Because it is in the same units as returns, it is a more intuitive risk measure than variance. 
1.9 Estimation of Expected Returns:
The expected return of an asset, represented by E(Ri), is generally estimated as the average of its historical returns. The formula is: E(Ri) = (Rᵢ₁ + Rᵢ₂ + ... + Rᵢₜ) / T
where:
E(Ri) = Expected return of asset i
Rᵢₜ = Return of asset i during time period t
T = Total number of observation periods
As the number of observation periods increases, the expected return estimate becomes more reliable. The standard error falls at the rate of 1/√T, so larger samples yield more accurate estimates of the true expected return.
1.10 Estimation of Risk Parameters:
The variance and standard deviation are estimated from the historical return series to measure the risk associated with an asset.
The variance is calculated as: Variance = Σ(Rᵢₜ − R̄ᵢ)² / (T − 1)
where:
Rᵢₜ = Return of asset i during period t
R̄ᵢ = Average return of asset i
T = Number of observation periods
The denominator (T − 1) is used instead of T because it provides an unbiased estimate of the population variance when the variance is calculated from sample data.
The covariance between two assets is estimated as:
Covariance = Σ[(Rᵢₜ − R̄ᵢ)(Rⱼₜ − R̄ⱼ)] / (T − 1)
where:
Rᵢₜ = Return of asset i during period t
Rⱼₜ = Return of asset j during period t
R̄ᵢ = Average return of asset i
R̄ⱼ = Average return of asset j
T = Number of observation periods
Covariance measures how two assets’ returns move together. Positive covariance means they tend to move in the same direction; negative covariance means they tend to move oppositely. It is key in portfolio optimization, as combining assets with low or negative covariance reduces overall portfolio risk through diversification.



2.Decision Variables:
The decision variables in the portfolio optimization model are:
x₁ = proportion invested in VR, x₂ = proportion in KP, x₃ = proportion in PHI, x₄ = proportion in Tata Gold.
These dimensionless variables range from 0 (no investment) to 1 (full investment) and represent the fraction of total capital allocated to each asset; for example, x₁ = 0.25 means 25% of the portfolio is in VR. Together, x₁–x₄ define the portfolio’s composition, and the model seeks their optimal values to balance return and risk.
2.1 Budget Constraint:
The budget constraint ensures all capital is fully allocated across the assets with no uninvested funds or extra borrowing. It requires that the sum of all allocation proportions equals 1: x₁ + x₂ + x₃ + x₄ = 1.
 2.1.1 Mathematical Formulation:
 Budget Constraint:
The budget constraint ensures that the total investment is completely allocated among the selected assets. It is expressed as:x₁+ x₂ + x₃ + x₄ = 1
2.1.2 Mathematical Meaning:
This equality constraint ensures that 100% of the available capital is distributed among the four assets, with the sum of proportions equal to 1. It prevents uninvested funds (sum < 1) and borrowing or leverage (sum > 1), guaranteeing full investment of all available funds. Combined with non-negativity of the decision variables, the model represents a long-only portfolio with no short selling.
2.2  Non-Negativity Constraints:
The non-negativity constraints ensure that the investment allocated to each asset cannot be negative. These constraints reflect the practical assumption that the investor can only purchase assets and cannot take short positions.
2.2.1 Mathematical Formulation:
The non-negativity constraints are written as:
x₁ ≥ 0
x₂ ≥ 0
x₃ ≥ 0
x₄ ≥ 0
or, in vector notation:
x ≥ 0
2.2.2.Mathematical Meaning:
These constraints ensure that the allocation to every asset is either zero or positive, thereby prohibiting short selling. Geometrically, the non-negativity constraints restrict the feasible solutions to the first orthant of the decision space, where all decision variables are non-negative.
When combined with the budget constraint, each decision variable satisfies the condition:
0 ≤ x₁ ≤ 1
0 ≤ x₂ ≤ 1
0 ≤ x₃ ≤ 1
0 ≤ x₄ ≤ 1
This means that each asset can receive any investment proportion between 0% and 100%, subject to the remaining portfolio constraints
2.3 Diversification Constraints:
Diversification constraints are introduced to prevent excessive investment in a single asset. By limiting the maximum allocation to any one asset, these constraints encourage a balanced portfolio and reduce concentration risk.
2.3.1 Mathematical Formulation:
The diversification constraints are expressed as:
x₁ ≤ 0.40
x₂ ≤ 0.40
x₃ ≤ 0.40
x₄ ≤ 0.40
2.4 Portfolio Expected Return:
The individual asset returns are: R₁ = −0.037394 (VR), R₂ = −0.015676 (KP), R₃ = −0.018341 (PHY), R₄ = 0.031852 (Tata Gold).
The portfolio’s expected return is the weighted sum:
Rₚ = x₁R₁ + x₂R₂ + x₃R₃ + x₄R₄,
where xᵢ are the allocation proportions and Rᵢ are the asset returns.
Substituting the values:
Rₚ = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄.
This objective function shows that portfolio return depends on each asset’s return and its allocation weight. Since only Tata Gold has a positive return, increasing x₄ raises expected return, subject to the portfolio constraints.
2.5 Objective Function:
2.5.1 Mathematical Formulation:
The objective of the Linear Programming model is to maximize the expected portfolio return. The objective function is:
Maximize
Z = -0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
where:
Z = Expected portfolio return
x₁, x₂, x₃, x₄ = Investment proportions allocated to VR, KP, PHI, and Tata Gold, respectively.
2.6 Complete Linear Programming Model:
The complete Linear Programming model is:
Objective Function
Maximize
Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
Subject to: Budget Constraint
x₁ + x₂ + x₃ + x₄ = 1
Diversification Constraints
x₁ ≤ 0.40 (VR)
x₂ ≤ 0.40 (KP)
x₃ ≤ 0.40 (PHI)
x₄ ≤ 0.40 (Tata Gold)
Non-Negativity Constraints: x₁ ≥ 0, x₂ ≥ 0, x₃ ≥ 0, x₄ ≥ 0
2.7 Compact Mathematical Formulation:
The Linear Programming model can also be written in compact form as:
Objective Function:
Maximize
Z = R₁x₁ + R₂x₂ + R₃x₃ + R₄x₄
where
R₁ = −0.037394, R₂ = −0.015676, R₃ = −0.018341, R₄ = 0.031852.
Subject to:
x₁ + x₂ + x₃ + x₄ = 1
0 ≤ x₁ ≤ 0.40
0 ≤ x₂ ≤ 0.40
0 ≤ x₃ ≤ 0.40
0 ≤ x₄ ≤ 0.40
This model determines the optimal investment proportions that maximize expected portfolio return while satisfying budget, diversification, and non-negativity constraints. The solution gives the most efficient allocation of capital among the selected assets.
2.8 Advanced Portfolio Risk Analysis:
Portfolio Variance Formula:
            The risk of a portfolio, measured by the variance of its returns, is:σₚ² = wᵀΣw,
where w is the portfolio weight vector and Σ is the covariance matrix of asset returns.
Portfolio Weight Vector:
           The portfolio weight vector is:w = [x₁, x₂, x₃, x₄]ᵀ,containing the allocation proportions for each asset, with the sum of all elements equal to 1.
Covariance Matrix:
The covariance matrix is:
Σ =
[ σ₁₁ σ₁₂ σ₁₃ σ
σ₂₁ σ₂₂ σ₂₃ σ₂₄
σ₃₁ σ₃₂ σ₃₃ σ₃₄
σ₄₁ σ₄₂ σ₄₃ σ₄₄ ],
where each element σᵢⱼ represents the covariance between the returns of asset i and asset j.


3. Risk–Return Optimization Using Real Stock Data 
3.1 Asset Returns and Decision Variables:
The asset returns, calculated in Subdivision 1, are:
R₁ = −0.037394 (Virat Industries) 
R₂ = −0.015676 (KPI Green Energy)
R₃ = −0.018341 (Physics Wallah)
R₄ = 0.031852 (Tata Gold)
The decision variables, representing the proportions of total investment allocated to each asset, are:
x₁ = Proportion invested in Virat Industries
x₂ = Proportion invested in KPI Green Energy
x₃ = Proportion invested in Physics Wallah 
x₄ = Proportion invested in Tata Gold
3.2 Complete Linear Programming Formulation:
The complete Linear Programming problem is:
Maximize Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
Subject to: x₁ + x₂ + x₃ + x₄ = 1 (Budget constraint)
x₁ ≤ 0.40 (Diversification constraint for Virat Industries)
            x₂ ≤ 0.40 (Diversification constraint for KPI Green Energy)
            x₃ ≤ 0.40 (Diversification constraint for Physics Wallah)
            x₄ ≤ 0.40 (Diversification constraint for Tata Gold)
            x₁, x₂, x₃, x₄ ≥ 0 (Non-negativity constraints)
3.3 Solution of the Linear Programming Problem:
3.3.1 Analysis of the Objective Function:
The objective function: Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
can be analysed term by term. Each coefficient represents the contribution to the portfolio return per unit of allocation to that asset:
Virat Industries contributes −0.037394 per unit of x₁
KPI Green Energy contributes −0.015676 per unit of x₂
Physics Wallah contributes −0.018341 per unit of x₃
Tata Gold contributes +0.031852 per unit of x₄
Since VR has the most negative coefficient, it is the least desirable asset. KP has the least negative coefficient among the equity assets, making it the most desirable among the three equities. PHI falls between VR and KP in terms of return. Tata Gold has the only positive coefficient, making it the most desirable asset overall.
Step 1: Maximize Allocation to Tata Gold:
Allocate as much as possible to Tata Gold, which has the highest (and only positive) return coefficient. The diversification constraint allows:
x₄ ≤ 0.40, so set x₄ = 0.40.
Step 2: Remaining Budget:
With x₄ = 0.40, the remaining budget for the three equity assets (VR, KP, PHI) is:
x₁ + x₂ + x₃ = 1 − 0.40 = 0.60.
Step 3: Maximize Allocation to KP:
Among VR, KP, and PHY, KP has the highest return coefficient (−0.015676 vs −0.018341 for PHI and −0.037394 for VR). Allocate as much as possible to KP:
x₂ ≤ 0.40, so set x₂ = 0.40.
Then x₁ + x₃ = 0.60 − 0.40 = 0.20.
Step 4: Maximize Allocation to PHY:
Between VR and PHI, PHI has the higher return coefficient (−0.018341 vs −0.037394 for VR). Allocate the remaining budget to PHI:
x₃ = 0.20, and thus x₁ = 0 (no allocation to Virat Industries).
Optimal Solution:
x₁ = 0 (Virat Industries)
x₂ = 0.40 (KP)
x₃ = 0.20 (PHI)
x₄ = 0.40 (Tata Gold)
Verification of Constraints:
Budget constraint: x₁ + x₂ + x₃ + x₄ = 0 + 0.40 + 0.20 + 0.40 = 1.00 ✓
Diversification constraints:
x₁ = 0 ≤ 0.40 ✓ (Virat Industries)
x₂ = 0.40 ≤ 0.40 ✓ (KP)
x₃ = 0.20 ≤ 0.40 ✓ (PHI)
x₄ = 0.40 ≤ 0.40 ✓ (Tata Gold)
Non-negativity constraints:
x₁ = 0 ≥ 0 ✓
x₂ = 0.40 ≥ 0 ✓
x₃ = 0.20 ≥ 0 ✓
x₄ = 0.40 ≥ 0 ✓
All constraints are satisfied, confirming that the solution is feasible and optimal under the given model.
3.4  Actual Investment Amounts:
Given a total investment of ₹1,00,000, the actual amounts to be invested in each asset are calculated by multiplying the total investment by the allocation proportions:
3.4.1 Investment Amount Calculations:
Investment in VR: Amount-VR = ₹1,00,000 × x₁ = ₹1,00,000 × 0 = ₹0
Investment in KP: Amount-KP = ₹1,00,000 × x₂ = ₹1,00,000 × 0.40 = ₹40,000
Investment in PHI: Amount-PHI = ₹1,00,000 × x₃ = ₹1,00,000 × 0.20 = ₹20,000
Investment in Tata Gold:Amount-TG = ₹1,00,000 × x₄ = ₹1,00,000 × 0.40 = ₹40,000
Table 3.1: Optimal Investment Allocation
Asset
Allocation Proportion
Investment Amount (₹)
VR
0.00
0
KP
0.40
40,000
PHI
0.20
20,000
Tata Gold
0.40
40,000
Total
1.00
1,00,000



3.4.2 Portfolio Expected Return Calculation:
 Complete Substitution:
The portfolio expected return is calculated using the formula: Rₚ = Σ(i = 1 to 4)xᵢRᵢ
Substituting the optimal allocation proportions and asset returns: Rₚ = x₁R₁+x₂R₂+x₃R₃+x₄R₄
= (0)(−0.037394) + (0.40)(−0.015676) + (0.20)(−0.018341) + (0.40)(0.031852)
Term-by-Term Calculation:
Term 1 (VR): (0)(−0.037394) = 0
Term 2 (KP): (0.40)(−0.015676) = −0.0062704
Term 3 (PHI): (0.20)(−0.018341) = −0.0036682
Term 4 (Tata Gold): (0.40)(0.031852) = 0.0127408
Portfolio Return: Rₚ = 0 − 0.0062704 − 0.0036682 + 0.0127408 = 0.0028022
Expressed as a percentage: Rₚ (%) = 0.0028022 × 100 = 0.28022%
Expected Monetary Result:
For an investment of ₹1,00,000:
Expected Return Amount = ₹1,00,000 × Rₚ = ₹1,00,000 × 0.0028022 = ₹280.22.
Therefore, the expected portfolio value after the investment period is:
Expected Final Value = ₹1,00,000 + ₹280.22 = ₹1,00,280.22.
3.5 Unconstrained Maximum Return Solution:
 Formulation Without Diversification Constraints:
If the diversification constraints are removed, the optimization problem becomes:
Maximize Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
Subject to: x₁ + x₂ + x₃ + x₄ = 1 , x₁, x₂, x₃, x₄ ≥ 0
3.5.1 Solution Without Diversification Constraints:
Since Tata Gold has the only positive return coefficient, the optimal solution is to allocate all capital to Tata Gold: x₁ = 0, x₂ = 0, x₃ = 0, x₄ = 1
The portfolio return in this case is: Rₚ = (1)(0.031852) = 0.031852 = 3.1852%
For an investment of ₹1,00,000, the expected return amount would be:
Expected Return Amount = ₹1,00,000 × 0.031852 = ₹3,185.20






Aspect
Constrained Solution
Unconstrained Solution
VR Allocation
0
0
KP Allocation
0.40
0
PHI Allocation
0.20
0
Tata Gold Allocation
0.40
1.00
Portfolio Return (%)
0.2802
3.1852
Expected Return Amount (₹)
280.22
3,185.20
Diversification
Yes (multiple assets)
No (single asset)
Risk Exposure
Lower (diversified)
Higher (concentrated)

 Comparison of Constrained and Unconstrained Solutions
3.6 Advanced Portfolio Risk Model
Portfolio Variance Formula:
The risk of a portfolio is quantified by the variance of its returns:
σₚ² = wᵀΣw,
where w is the n × 1 vector of portfolio weights and Σ is the n × n covariance matrix of asset returns.
 Expanded Form of Portfolio Variance
For a four-asset portfolio, the expanded variance is:
σₚ² = Σᵢ₌₁⁴ Σⱼ₌₁⁴ wᵢwⱼσᵢⱼ
Expanding the double sum:
σₚ² = w₁²σ₁₁ + w₂²σ₂₂ + w₃²σ₃₃ + w₄²σ₄₄
   + 2w₁w₂σ₁₂ + 2w₁w₃σ₁₃ + 2w₁w₄σ₁₄
   + 2w₂w₃σ₂₃ + 2w₂w₄σ₂₄ + 2w₃w₄σ₃₄
This shows that portfolio risk depends on both individual asset variances (σᵢᵢ) and the covariances between assets (σᵢⱼ, i ≠ j). Covariances are key to diversification: if assets are perfectly positively correlated, diversification offers no risk reduction; if they are imperfectly or negatively correlated, portfolio risk falls below the weighted average of individual risks.
3.7  Covariance Matrix Construction:
The covariance matrix Σ is constructed from historical return observations. For T time periods and n assets, the sample covariance between assets i and j is estimated as: σ̂ᵢⱼ = (1 / (T − 1)) × Σₜ₌₁ᵀ [(Rᵢ,ₜ − R̄ᵢ)(Rⱼ,ₜ − R̄ⱼ)],
where Rᵢ,ₜ is the return of asset i in period t and R̄ᵢ is the sample mean return of asset i.
The complete covariance matrix is:
Σ =[ σ̂₁₁ σ̂₁₂ σ̂₁₃ σ̂
       σ̂₂₁ σ̂₂₂ σ̂₂₃ σ̂₂₄
       σ̂₃₁ σ̂₃₂ σ̂₃₃ σ̂₃₄
       σ̂₄₁ σ̂₄₂ σ̂₄₃ σ̂₄₄ ]
3.8 Data Requirements and Limitations:
Reliable estimation of the covariance matrix requires a sufficient number of historical observations. With only two price observations per asset in the current dataset, it is impossible to estimate the covariance matrix. The variance of each asset calculated in Subdivision 1 provides an estimate of σᵢᵢ based on a single-period return, but this is not reliable for risk analysis.
To conduct a meaningful risk analysis, the following steps would be necessary:
Collect daily, weekly, or monthly price data for each asset over an extended period.
Calculate period returns for each time interval.
Estimate the sample mean returns for each asset.
Estimate the sample variances and covariances using the formulas above.
Construct the covariance matrix.
Calculate the portfolio variance using σₚ² = wᵀΣw.
3.9 Individual Stock versus Portfolio Comparison:
Individual Asset Returns:
The individual asset returns, as calculated in Subdivision 1, are:

Asset
Return (%)
VR
−3.7394
KP
−1.5676
PHI
−1.8341
Tata Gold
3.1852



3.10 Portfolio Return:
The optimal portfolio return is:Rₚ = 0.28022%
 Comparison Analysis:
The portfolio achieves a return of 0.2802% through a weighted allocation of the selected assets.
Diversification: Combining assets with different returns helps achieve a positive portfolio return while limiting concentration in VR.
Elimination of VR: VR receives 0% allocation as it has the lowest return among the assets.
Balanced Allocation: KP, PHI, and Tata Gold are allocated to maximize return while satisfying the diversification constraints.
3.10 Risk-Return Relationship:
3.10.1  The Fundamental Trade-off:
The risk-return relationship is important in portfolio optimization. The analysis shows:
Tata Gold: Has the highest return (3.1852%) and is limited to 40% to avoid excessive concentration.
KP: Has the best return among the equity assets (-1.5676%) and receives the maximum allocation of 40%.
PHI: Receives 20% allocation, providing additional diversification.
VR: Receives 0% allocation due to its lowest return (-3.7394%).
3.10.2  Efficient Allocation:
The optimal allocation uses the available capital efficiently by maximizing expected return under the given constraints. The constraints also prevent excessive concentration in any single asset and promote diversification.
 3.11 Optimal Allocation Interpretation:
3.11.1 Strategic Implications:
The optimal allocation of 0% to VR, 40% to KP, 20% to PHI, and 40% to Tata Gold has the following implications:
Tata Gold: Receives the maximum allocation due to its positive return of 3.1852%.
Equity Selection: KP receives the highest allocation among the equity assets, while PHI receives a moderate allocation and VR is excluded.
Diversification: KP and PHI are included despite their negative returns, helping maintain a diversified allocation under the given constraints.



 4: COMPARATIVE AND SENSITIVITY ANALYSIS:
4.1 Allocation Proportions:
For the equal-weight portfolio, the allocation proportions are: x₁ = x₂ = x₃ = x₄ = 0.25
4.2 Portfolio Expected Return Calculation:
The expected return of the equal-weight portfolio is calculated as:
R-EW = Σ(i = 1 to 4) xᵢRᵢ
Substituting the allocation proportions and asset returns:
R-EW = 0.25(−0.037394) + 0.25(−0.015676) + 0.25(−0.018341) + 0.25(0.031852)
Calculating each term:
Term 1: 0.25(−0.037394) = −0.0093485
Term 2: 0.25(−0.015676) = −0.0039190
Term 3: 0.25(−0.018341) = −0.00458525
Term 4: 0.25(0.031852) = 0.0079630
Summing all terms:
R-EW = −0.0093485 − 0.0039190 − 0.00458525 + 0.0079630 = −0.00988975
Expressed as a percentage:
R-EW (%) = −0.00988975 × 100 = −0.988975%

4.3  Monetary Result:
For a total investment of ₹1,00,000, the expected monetary return is:
Expected Return Amount-EW = ₹1,00,000 × (−0.00988975) = −₹988.98
The expected final portfolio value is:
Expected Final Value-EW = ₹1,00,000 − ₹988.98 = ₹99,011.02
The equal-weight portfolio yields a negative expected return, reflecting the overall decline in the selected assets during the observation period.
4.4 Optimized Linear Programming Portfolio:
4.4.1  Allocation Proportions:
From the solution obtained in Subdivision 3, the optimal allocation proportions are:
x₁ = 0, x₂ = 0.40, x₃ = 0.20, x₄ = 0.40
4.4.2 Portfolio Expected Return:
The expected return of the optimized portfolio, as calculated in Subdivision 3, is:
R-LP = 0.0028022 = 0.28022%
4.4.1 Monetary Result:
For a total investment of ₹1,00,000, the expected monetary return is:
Expected Return Amount-LP = ₹1,00,000 × 0.0028022 = ₹280.22
The expected final portfolio value is:
Expected Final Value_LP = ₹1,00,000 + ₹280.22 = ₹1,00,280.22
 Comparison of Equal-Weight and Optimized Portfolios
Aspect
Equal-Weight Portfolio
Optimized Portfolio
VR Allocation
0.25
0.00
KP Allocation
0.25
0.40
PHI Allocation
0.25
0.20
Tata Gold Allocation
0.25
0.40
Portfolio Return (%)
-0.9890
0.2802
Expected Monetary Return (₹)
-988.98
280.22
Expected Final Value (₹)
99,011.02
1,00,280.22
Improvement over Equal-Weight
—
₹1,269.20

 Comparison Analysis:
The optimized portfolio outperforms the equal-weight portfolio by ₹1,269.20 in expected monetary return. This improvement is achieved by allocating more capital to Tata Gold, the positive-performing asset, while excluding VR, the lowest-performing asset.
4.5 Maximum-Return Concentrated Portfolio:
4.5.1 Allocation Proportions:
The maximum-return concentrated portfolio, obtained by removing the diversification constraints, allocates all capital to the asset with the highest return:
x₁ = 0, x₂ = 0, x₃ = 0, x₄ = 1.00
4.5.2 Portfolio Expected Return:
The expected return of the concentrated portfolio is:
R-CON = (1.00)(0.031852) = 0.031852 = 3.1852%
4.5.3 Monetary Result:
For a total investment of ₹1,00,000, the expected monetary return is:
Expected Return Amount-CON = ₹1,00,000 × 0.031852 = ₹3,185.20
The expected final portfolio value is:
Expected Final Value_CON = ₹1,00,000 + ₹3,185.20 = ₹1,03,185.20
Comparison of Portfolio Strategies:
Strategy
VR
KP
PHI
Tata Gold
Return (%)
Expected Return (₹)
Equal-Weight
0.25
0.25
0.25
0.25
-0.9890
-988.98
Optimized (LP)
0.00
0.40
0.20
0.40
0.2802
280.22
Concentrated
0.00
0.00
0.00
1.00
3.1852
3,185.20


4.6 Sensitivity Analysis: Maximum Investment Constraints:
Case 1: No Diversification Constraints (xᵢ ≤ 1.00):
When the maximum investment constraint is relaxed to xᵢ ≤ 1.00, the optimal solution allocates all capital to Tata Gold: x₁ = 0, x₂ = 0, x₃ = 0, x₄ = 1.00
Portfolio return: Rₚ = 3.1852%
Expected monetary return: ₹3,185.20
Case 2: 40% Diversification Constraint (xᵢ ≤ 0.40):
With the 40% maximum allocation constraint, the optimal solution is:
x₁ = 0, x₂ = 0.40, x₃ = 0.20, x₄ = 0.40
Portfolio return: Rₚ = 0.2802%
Expected monetary return: ₹280.22
Case 3: 30% Diversification Constraint ( xi​≤0.30) 
With a tighter 30% maximum allocation constraint, the optimal allocation changes. Since Tata Gold has the highest return, it receives the maximum allowed 30%. Among the remaining assets, KP has the highest return and is allocated next, followed by PHI.
Set x₄ = 0.30 (Tata Gold).
Remaining budget: x₁ + x₂ + x₃ = 1 − 0.30 = 0.70.
KPI Green Energy (highest return among equities) gets its 30% cap: x₂ = 0.30.
Remaining budget: x₁ + x₃ = 0.70 − 0.30 = 0.40.
Physics Wallah has a higher return than VR, so x₃ = 0.40 and x₁ = 0.
Optimal allocation (30% constraint):
x₁ = 0, x₂ = 0.30, x₃ = 0.40, x₄ = 0.30.
Portfolio return:
Rₚ = 0(−0.037394) + 0.30(−0.015676) + 0.40(−0.018341) + 0.30(0.031852)
= 0 − 0.0047028 − 0.0073364 + 0.0095556
= −0.0024836
Rₚ (%) = −0.24836%.
Expected monetary return:
₹1,00,000 × (−0.0024836) = −₹248.36.
Table 3.5: Sensitivity Analysis of Allocation Constraints
Constraint Case
Maximum Allocation
VR
KP
PHI
Tata Gold
Return (%)
Expected Return (₹)
Case 1
xi​≤1.00 
0.00
0.00
0.00
1.00
3.1852
3,185.20
Case 2
xi​≤0.40 
0.00
0.40
0.20
0.40
0.2802
280.22
Case 3
xi​≤0.30 
0.00
0.30
0.40
0.30
-0.2484
-248.36


The sensitivity analysis shows a clear relationship between the tightness of the diversification constraint and portfolio return. As the maximum allocation constraint becomes tighter (from 1.00 to 0.40 to 0.30), the portfolio return decreases monotonically:
Case 1 (no constraint): 3.1852%
Case 2 (40% constraint): 0.2802%
Case 3 (30% constraint): −0.2484%
This pattern illustrates the trade-off between diversification and return. Stricter diversification limits create more balanced portfolios but also restrict allocation to the highest-performing assets, thereby reducing expected returns.
4.7 Theoretical Sensitivity Analysis:
Increase in Expected Return of One Asset:
If Tata Gold’s expected return rises from 3.1852% to 5%, the coefficient of x₄ becomes 0.05:
Maximize Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.05x₄.
With an even higher return, the optimal solution allocates the maximum allowed to Tata Gold (40%) and may reduce KP and PHI further, e.g.:
x₁ = 0, x₂ = 0.20, x₃ = 0.40, x₄ = 0.40.
This shows that a higher return coefficient leads to a higher allocation to that asset, subject to constraints.
4.8 Introduction of Minimum Required Return:
Suppose a minimum required return constraint is added:
Rₚ ≥ 0.01 (at least 1% return).
The problem becomes:
Maximize Z = −0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄
Subject to: x₁ + x₂ + x₃ + x₄ = 1 , 0 ≤ xᵢ ≤ 0.40
−0.037394x₁ − 0.015676x₂ − 0.018341x₃ + 0.031852x₄ ≥ 0.01
This forces a higher allocation to Tata Gold. Since Tata Gold is already capped at 40%, a 1% minimum return may be infeasible under the 40% limit, and the optimizer would report infeasibility unless constraints are relaxed.
4.9 General Sensitivity Analysis Principles:
The optimal solution’s sensitivity depends on parameter changes.
Objective Function: Higher asset returns may increase allocation; lower returns may reduce it.
Constraints: Changing allocation limits alters the feasible region and optimal solution.
Binding Constraints: Active constraints (e.g., 40% caps on KP and Tata Gold) most strongly affect the solution.
Shadow Price: Shows how the objective value changes when a constraint is relaxed; a positive value means relaxation improves the objective.


5. Conclusion:
The analysis shows that, under a 40% per-asset cap, the optimal portfolio excludes the lowest-return asset (VR) and tilts heavily toward Tata Gold and KP, delivering a small positive expected return of 0.28% on ₹1,00,000. Tighter diversification limits reduce expected returns, illustrating the trade-off between balance and performance, while removing caps entirely concentrates all funds in Tata Gold for a much higher but riskier return. Although the current two-point data restricts robust risk modelling (no reliable covariance matrix), the framework clearly outlines how richer historical data would enable full variance–covariance based risk assessment. Overall, the project underscores that disciplined constraint-based optimization can improve outcomes relative to naive equal-weighting, while also emphasizing the need for longer return series to properly quantify and manage portfolio risk.
6. Bibliography:
Markowitz, H. (1952). Portfolio Selection. Journal of Finance, 7(1), 77–91.
Sharpe, W. F. (1964). Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk. Journal of Finance, 19(3), 425–442.
Elton, E. J., Gruber, M. J., Brown, S. J., & Goetzmann, W. N. (2014). Modern Portfolio Theory and Investment Analysis (9th ed.). Wiley.
Luenberger, D. G. (1998). Investment Science. Oxford University Press.
Fabozzi, F. J., Kolm, P. N., Martellini, L., & Miyazaki, R. (2014). Robust Portfolio Optimization and Management. Wiley.
Tata Mutual Fund. (n.d.). Tata Gold Exchange Traded Fund – Scheme Information Document. https://www.tatamutualfund.com
KPI Green Energy Ltd. (n.d.). Company Profile and Investor Presentations. https://www.kpigreenenergy.com
Virat Industries Ltd. (n.d.). About Us and Business Overview. https://www.viratindustries.com
Moneycontrol. (2026). Stock Price Data: VIRAT, KPIGREEN, TATAGOLD. https://www.moneycontrol.com
Kotak Neo. (2026). Share Price and Market Data for Selected Assets. https://www.kotakneo.com
Groww. (2026). ETF and Stock Information: Tata Gold, KPI Green Energy, Virat Industries. https://groww.in
Physics Wallah. (n.d.). About Physics Wallah – EdTech Platform Overview. https://www.pw.live
Business Standard / Business Today. (2026). News Updates on KPI Green Energy and Virat Industries.
Screener.in. (2026). Fundamental Data and Financials for Indian Listed Companies. https://www.screener.in
(Note: Web sources accessed on 4–5 September 2026 for latest available price and company information.)

