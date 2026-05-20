# Make Your Own Pizza - Price Calculator - www.101computing.net/build-your-own-pizza-price-calculator/

print("O-O-O-O-O-O-O-O-O-O-O-O")
print("|    BUILD            |")
print("O  YOUR OWN PIZZA     O")
print("|  PRICE CALCULATOR   |")
print("O-O-O-O-O-O-O-O-O-O-O-O")
print("")

# Initialise a variable used to store the price of our pizza
price = 0

print("Order a pizza in 5 easy steps:")

# Step 1 - Pick a size
print("""We have three sizes of pizza:
    - Small (£6)
    - Medium (£8)
    - Large (£10)""")

size = input("Enter the size of your pizza: S, M or L? ").upper()
while size not in ["S", "M", "L"]:
    print("Invalid option, please try again!")
    size = input("Enter the size of your pizza: S, M or L? ").upper()

if size == "S":
    price = price + 6
elif size == "M":
    price = price + 8
elif size == "L":
    price = price + 10

print("Pizza price so far: £" + str(price))

# Step 2 - Choose a base
print("""Choose your base:
    - Classic crust (+£0)
    - Thin crust (+£0)
    - Deep pan (+£1)""")

base = input("Enter your base: Classic (C), Thin (T), or Deep pan (D)? ").upper()
while base not in ["C", "T", "D"]:
    print("Invalid option, please try again!")
    base = input("Enter your base: Classic (C), Thin (T), or Deep pan (D)? ").upper()

if base == "D":
    price = price + 1  # Přidejte správnou cenu pro Deep pan podle plakátu

print("Pizza price so far: £" + str(price))

# Step 3 - Decide how many toppings you would like
print("Each additional topping costs £0.50.")
toppings = int(input("How many extra toppings would you like? (Enter a number): "))

# Přidání ceny za počet ingrediencí
price = price + (toppings * 0.50) 

print("Pizza price so far: £" + str(price))

# Step 4 - Eat in or Takeaway?
print("""Will you be eating in or taking away?
    - Eat in (E)
    - Takeaway (T)""")

eat_in = input("Enter your choice (E/T): ").upper()
while eat_in not in ["E", "T"]:
    print("Invalid option, please try again!")
    eat_in = input("Enter your choice (E/T): ").upper()

if eat_in == "E":
    print("You chose to eat in.")
else:
    print("You chose takeaway.")
# Zde se cena nemění, pokud na webu není pro jednu z možností příplatek. 
# Pokud ano, přidejte logiku podobnou kroku 2.

# Step 5 - Enter Discount Code
print("Do you have a discount code?")
discount = input("Enter code here (or press Enter to skip): ").upper()

if discount == "PIZZA20":  # Změňte "PIZZA20" na správný kód podle plakátu
    print("Discount code accepted! 20% off applied.")
    price = price * 0.8  # Odečte 20% (tedy vynásobí cenu 0.8)
elif discount != "":
    print("Invalid discount code.")

# Final format to display 2 decimal places for currency
print(f"\nYour total price is: £{price:.2f}")