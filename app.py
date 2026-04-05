# --- 1. The Exchange Rates ---
# We store the rates in a "dictionary". Everything is compared to 1 US Dollar.
rates = {
    "USD": 1.00,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.30,
    "JPY": 150.00
}

# --- 2. The Conversion Logic ---
def convert(amount, from_currency, to_currency):
    # Step A: Convert the starting money into base USD
    amount_in_usd = amount / rates[from_currency]
    
    # Step B: Convert that USD into the target currency
    final_amount = amount_in_usd * rates[to_currency]
    
    return final_amount

# --- 3. The Terminal Interface ---
print("===============================")
print("  💰 Simple Python Converter")
print("===============================")
print("Available: USD, EUR, GBP, INR, JPY\n")

try:
    # Ask the user for their numbers and choices
    user_amount = float(input("Enter the amount: "))
    from_curr = input("From which currency? (ex: USD): ").upper()
    to_curr = input("To which currency? (ex: INR): ").upper()

    # Make sure they typed a currency we actually have in our dictionary
    if from_curr in rates and to_curr in rates:
        
        # Do the math
        result = convert(user_amount, from_curr, to_curr)
        
        # Print the result, formatting it to 2 decimal places (.2f)
        print(f"\n✅ RESULT: {user_amount} {from_curr} is equal to {result:.2f} {to_curr}")
        
    else:
        print("\n❌ Error: You entered a currency we don't support.")

except ValueError:
    print("\n❌ Error: Please type a real number for the amount.")