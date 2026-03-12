def calculate_investment_yield(initial_amount, final_amount):
   """
   Calculates the investment return.

   Args:
       initial_amount (float): Initial investment value.
       final_amount (float): Final investment value.

   Returns:
       float: Investment return in percentage.
   """
   return (final_amount - initial_amount) / initial_amount * 100

def calculate_compound_interest(principal, annual_interest_rate, periods):
   """
   Calculates the final value of an investment with compound interest.

   Args:
       principal (float): Initial investment value.
       annual_interest_rate (float): Annual interest rate in percentage.
       periods (int): Number of periods (years).

   Returns:
       float: Final value after the period with compound interest.
   """
   annual_interest_rate_decimal = annual_interest_rate / 100
   final_amount = principal * (1 + annual_interest_rate_decimal) ** periods
   return final_amount

def convert_annual_rate_to_monthly(annual_rate):
   """
   Converts an annual interest rate to a monthly rate.

   Args:
       annual_rate (float): Annual interest rate in percentage.

   Returns:
       float: Monthly interest rate in percentage.
   """
   monthly_rate = (1 + annual_rate / 100) ** (1 / 12) - 1
   return monthly_rate * 100

def calculate_cagr(initial_amount, final_amount, years):
   """
   Calculates the compound annual growth rate (CAGR).

   Args:
       initial_amount (float): Initial investment value.
       final_amount (float): Final investment value.
       years (int): Number of years.

   Returns:
       float: CAGR in percentage.
   """
   cagr = ((final_amount / initial_amount) ** (1 / years) - 1) * 100
   return cagr