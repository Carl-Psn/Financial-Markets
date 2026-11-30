### Mock Quiz 9 — Solution Manual

###### *Formula Header (Reference Formulas)*

1. **Futures Payoff at Maturity \\\\(T\\\\) (Cash Settlement):** \\\\\\\[\\\\text{Payoff}*{\\\\text{long}} \= Q \\\\times (S\_T \- F\_0) \\\\quad \\\\text{and} \\\\quad \\\\text{Payoff}*{\\\\text{short}} \= Q \\\\times (F\_0 \- S\_T)\\\\\\\] *(Note: Closing out a futures position prior to maturity locks in the gain/loss today, resulting in \\\\(0\\\\) cash flow at maturity \\\\(T\\\\).)*  
2. **Forward Interest Rate from Forward Bond Prices:** \\\\\\\[F\\\_{t\_1} \\\\times (1 \+ f\\\_{t\_1 \\\\to t\_2})^{t\_2 \- t\_1} \= F\\\_{t\_2} \\\\implies f\\\_{t\_1 \\\\to t\_2} \= \\\\frac{F\\\_{t\_2}}{F\\\_{t\_1}} \- 1 \\\\quad (\\\\text{for } t\_2 \- t\_1 \= 1 \\\\text{ year})\\\\\\\]  
3. **No-Arbitrage Forward Price with Interim Cash Flows:** \\\\\\\[F\\\_{0, T} \= \\\\left( S\_0 \- \\\\frac{I\_1}{(1 \+ r\_1)^1} \\\\right) \\\\times (1 \+ r\_T)^T \\\\quad \\\\text{where } S\_0 \= \\\\frac{C\_1}{1 \+ r\_1} \+ \\\\frac{C\_2 \+ N}{(1 \+ r\_2)^2}\\\\\\\]

###### *Question 1*

**Énoncé:** Last month you went long in a futures contract on 92 tons of frozen orange juice, the futures price was 50 per ton. This is a cash settlement contract with maturity in T= one week from now. Today the future price of 1 ton of frozen orange juice for delivery in 1 week is 61\. Today you close out your position. If at time T, the spot price of 1 ton of frozen orange juice is 64 what is your cashflow at time T?

###### *1\. Formula:*

Closing out a position at date \\\\(t \\\< T\\\\) offsets all future obligations. Once a position is closed, no open contracts are held at date \\\\(T\\\\): \\\\\\\[\\\\text{Cashflow}\\\_T \= 0\\\\\\\]

###### *2\. Step-by-Step Resolution:*

* **Given data:** Quantity \\\\(Q \= 92\\\\) tons, initial futures price \\\\(F\_0 \= 50\\\\), today's futures price \\\\(F\\\_{\\\\text{today}} \= 61\\\\), spot price at maturity \\\\(S\_T \= 64\\\\).  
1. **Closing out position today:** Closing a long position requires taking an equal and opposite short position at today's futures price (\\\\(F\\\_{\\\\text{today}} \= 61\\\\)).  
2. **Realized gain today:** The cumulative profit \\\\((61 \- 50\) \\\\times 92 \= \+1,012\\\\) is fully settled in the margin account today.  
3. **Position at maturity \\\\(T\\\\):** Because the position was closed out today, you hold \\\\(0\\\\) contracts at time \\\\(T\\\\). The spot price at \\\\(T\\\\) (\\\\(S\_T \= 64\\\\)) is irrelevant.

###### *Final Answer:*

**0**

###### *Question 2*

**Énoncé:** You are short in a futures contract on 44 tons of frozen orange juice, the futures price is 12 per ton. This is a cash settlement contract with maturity in T= one week. If at time T, the spot price of 1 ton of frozen orange juice is 50 what is your cashflow at time T?

###### *1\. Formula:*

\\\\\\\[\\\\text{Payoff}\\\_{\\\\text{short}} \= Q \\\\times (F\_0 \- S\_T)\\\\\\\]

###### *2\. Step-by-Step Resolution:*

* **Given data:** Quantity \\\\(Q \= 44\\\\) tons, \\\\(F\_0 \= 12\\\\), spot price at maturity \\\\(S\_T \= 50\\\\).  
1. **Calculate gain/loss per ton:** \\\\(F\_0 \- S\_T \= 12 \- 50 \= \-38\\\\)  
2. **Calculate total cashflow at \\\\(T\\\\):** \\\\(44 \\\\times (-38) \= \-1,672\\\\)

###### *Final Answer:*

**\-1672** *(enter minus sign without commas or currency symbols)*

###### *Question 3*

**Énoncé:** You are long in a futures contract on 87 tons of frozen orange juice, the futures price is 22 per ton. This is a cash settlement contract with maturity in T= one week. If at time T, the spot price of 1 ton of frozen orange juice is 71 what is your cashflow at time T?

###### *1\. Formula:*

\\\\\\\[\\\\text{Payoff}\\\_{\\\\text{long}} \= Q \\\\times (S\_T \- F\_0)\\\\\\\]

###### *2\. Step-by-Step Resolution:*

* **Given data:** Quantity \\\\(Q \= 87\\\\) tons, \\\\(F\_0 \= 22\\\\), spot price at maturity \\\\(S\_T \= 71\\\\).  
1. **Calculate gain per ton:** \\\\(S\_T \- F\_0 \= 71 \- 22 \= 49\\\\)  
2. **Calculate total cashflow at \\\\(T\\\\):** \\\\(87 \\\\times 49 \= \+4,263\\\\)

###### *Final Answer:*

**4263**

###### *Question 4*

**Énoncé:** Consider a zero-coupon bond Z with 10-years of maturity. There are two forward contracts on Z:

* the forward F3, which will deliver one zero-coupon bond Z in exactly 3 years, sells for the price of 704 € today (i.e., at t=0);  
* the forward F4, which will deliver one zero-coupon bond Z in exactly 4 years, sells for the price of 730 € today. What is, as of today, the 1-year forward interest rate f3-\\\>4, which is expected to prevail exactly three years from now? Enter your answer with **4 decimal places** after the decimal point: e.g., if your answer is 12.34% enter 0.1234 only.

###### *1\. Formula:*

\\\\\\\[F\_3 \\\\times (1 \+ f\\\_{3 \\\\to 4})^1 \= F\_4 \\\\implies f\\\_{3 \\\\to 4} \= \\\\frac{F\_4}{F\_3} \- 1\\\\\\\]

###### *2\. Step-by-Step Resolution:*

* **Given data:** Forward delivery price at \\\\(t=3\\\\): \\\\(F\_3 \= 704\\\\text{ €}\\\\), forward delivery price at \\\\(t=4\\\\): \\\\(F\_4 \= 730\\\\text{ €}\\\\).  
1. **Apply spot-forward relationship:** A payment of \\\\(F\_3 \= 704\\\\text{ €}\\\\) at \\\\(t=3\\\\) compounded for 1 year at rate \\\\(f\\\_{3 \\\\to 4}\\\\) replicates the delivery payment \\\\(F\_4 \= 730\\\\text{ €}\\\\) at \\\\(t=4\\\\).  
2. **Solve for \\\\(f\\\_{3 \\\\to 4}\\\\):** \\\\\\\[1 \+ f\\\_{3 \\\\to 4} \= \\\\frac{730}{704} \\\\approx 1.0369318\\\\\\\] \\\\\\\[f\\\_{3 \\\\to 4} \= 1.0369318 \- 1 \= 0.0369318\\\\\\\]  
3. **Format to 4 decimal places:** \\\\(0.0369\\\\)

###### *Final Answer:*

**0.0369**

###### *Question 5*

**Énoncé:** Bond B is a 2-year maturity coupon-paying bond with annual coupon of 10 and face value of 110\. The yield curve is flat at 5% per year. Consider a forward contract F on one bond B. If the forward F's maturity is 17 months from now, what is the no-arbitrage forward price F0, 17 months? Enter your answer with **2 decimal** places after the point.

###### *1\. Formula:*

\\\\\\\[F\\\_{0, T\\\_{\\\\text{fwd}}} \= \\\\left( S\_0 \- \\\\frac{C\_1}{1 \+ r} \\\\right) \\\\times (1 \+ r)^{T\\\_{\\\\text{fwd}}}\\\\\\\] \\\\\\\[\\\\text{where } S\_0 \= \\\\frac{C\_1}{1 \+ r} \+ \\\\frac{C\_2 \+ N}{(1 \+ r)^2} \\\\quad \\\\text{and } T\\\_{\\\\text{fwd}} \= \\\\frac{17}{12} \\\\text{ years}\\\\\\\]

###### *2\. Step-by-Step Resolution:*

* **Given data:** Coupon \\\\(C\_1 \= 10\\\\) (at \\\\(t=1\\\\) year), \\\\(C\_2 \= 10\\\\), Face Value \\\\(N \= 110\\\\) (at \\\\(t=2\\\\) years), \\\\(r \= 5% \= 0.05\\\\), \\\\(T\\\_{\\\\text{fwd}} \= \\\\frac{17}{12} \\\\text{ years}\\\\).  
1. **Calculate Bond B spot price (\\\\(S\_0\\\\)):** \\\\\\\[S\_0 \= \\\\frac{10}{1.05} \+ \\\\frac{120}{1.05^2} \= 9.523810 \+ 108.843537 \= 118.367347\\\\text{ €}\\\\\\\]  
2. **Deduct PV of interim coupon (\\\\(C\_1 \= 10\\\\) paid at \\\\(t=12\\\\text{ months} \\\< 17\\\\text{ months}\\\\)):** \\\\\\\[S\_0 \- \\\\text{PV}(C\_1) \= 118.367347 \- \\\\frac{10}{1.05} \= 108.843537\\\\text{ €}\\\\\\\]  
3. **Compound to forward maturity (\\\\(17\\\\text{ months} \= \\\\frac{17}{12}\\\\text{ years}\\\\)):** \\\\\\\[F\\\_{0, 17\\\\text{m}} \= 108.843537 \\\\times (1.05)^{17/12} \\\\approx 108.843537 \\\\times 1.071564 \= 116.632832\\\\text{ €}\\\\\\\]  
4. **Format to 2 decimal places:** \\\\(116.63\\\\)

###### *Final Answer:*

**116.63**  
