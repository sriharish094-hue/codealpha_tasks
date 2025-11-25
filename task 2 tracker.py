# Step 1: Define the available stocks with their prices
stock_list = {
    "BAK": 90,
    "TRAN": 120,
    "SBI": 600,
    "CUB": 220,
    "RAL": 150
}

# Step 2: Show available stocks
print("📊 Available Stocks and Their Prices:")
for name, price in stock_list.items():
    print(f"{name} - ₹{price}")

# Step 3: Ask how many different stocks the user owns
count = int(input("\nHow many different stocks do you own? "))

# Step 4: Track total investment and details
user_portfolio = {}
total_amount = 0

# Step 5: Take input for each stock and calculate value
for i in range(count):
    stock_name = input(f"\nEnter stock symbol {i+1}: ").upper()
    stock_quantity = int(input(f"Enter quantity of {stock_name}: "))

    if stock_name in stock_list:
        value = stock_list[stock_name] * stock_quantity
        user_portfolio[stock_name] = value
        total_amount += value
    else:
        print("⚠️ Sorry, that stock is not in our list!")

# Step 6: Display the summary
print("\n------------------------------------")
print("💼 Your Investment Summary:")
for name, value in user_portfolio.items():
    print(f"{name}: ₹{value}")
print("------------------------------------")
print(f"💰 Total Investment Value: ₹{total_amount}")
print("------------------------------------")
