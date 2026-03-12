import investment

initial_amount = 1000
final_amount = 1500
years = 5
annual_rate = 6

investment_yield = investment.calculate_investment_yield(initial_amount, final_amount)
print(f"Investment yield: {investment_yield:.2f}%")

final_value_with_interest = investment.calculate_compound_interest(initial_amount, annual_rate, years)
print(f"Final value with compound interest: R${final_value_with_interest:.2f}")

monthly_interest_rate = investment.convert_annual_rate_to_monthly(annual_rate)
print(f"Monthly interest rate: {monthly_interest_rate:.2f}%")

cagr = investment.calculate_cagr(initial_amount, final_amount, years)
print(f"CAGR: {cagr:.2f}%")