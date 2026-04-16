import time
from datetime import datetime
print('=====Welcome to Pharmacy=====')
user_name=input('Enter your name: ').strip()
while not all(part.isalpha() for part in user_name.split()):
    print("❌ Invalid name! Use letters only.")
    user_name = input("Enter your name: ").strip()
user_name = user_name.title()
user_ph = input("Enter your phone number: ").strip()
while not user_ph.isdigit() or not len(user_ph)==11:
    print("❌ Invalid phone number!")
    user_ph = input("Enter your phone number: ").strip()
user_address = input("Enter your address: ").strip()
while user_address == "":
    print("❌ Address cannot be empty!")
    user_address = input("Enter your address: ").strip()
now = datetime.now()
bill_date = now.strftime("%d-%m-%Y")
bill_time = now.strftime("%I:%M %p")

print('Here is available items...\n')
d={
   'Panadol':90,
   'Disprin':50,
   'Asprol':78,
   'Neubrol':84,
   'Neurmate':90,
   'Dicloran':110,
   'Pansley':120,
   'Pulmanol':170,
   'Water Bottle':160,
   'Injection':15
   }
medicines=list(d.items())
for i,(item,price) in enumerate(medicines,1):
    print(f'{i}. {item:<10} : {price} Rs.')
    time.sleep(0.1)
cart=[]
total_price=0
count=0
while True:
    choice = input("\nEnter item number to buy (0 to stop): ")
    if not choice.isdigit():
        print("❌ Enter a number!")
        continue
    choice = int(choice)
    if choice == 0:
        while True:
            confirm = input("Do you want to buy anything? (yes/no): ").lower()
            if confirm in ("yes", "no"):
                break
            else:
                print("❌ Enter yes or no only!")
        if confirm == "no":
            break
        else:
            continue
    if 1 <= choice <= len(medicines):
        item, price = medicines[choice - 1]
        while True:
            qty = input("Enter quantity: ")
            if not qty.isdigit() or int(qty) <= 0:
                print("❌ Invalid quantity! Enter again.")
            else:
                qty = int(qty)
                break
        subtotal = price * qty
        cart.append((item, price, qty, subtotal))
        total_price += subtotal
        count += qty
        print(f"✅ {qty} x {item} added.")
    else:
        print("❌ Item not available!")
if cart:
    while True:
        remove_choice = input("\nDo you want to remove any item? (yes/no): ").lower()
        if remove_choice == "yes":
            while True:
                print("\nYour Cart:")
                for i, (item, price, qty, subtotal) in enumerate(cart, start=1):
                    print(f"{i}. {item} x {qty} = {subtotal} Rs")
                rem = input("Enter item number to remove (0 to exit): ")
                if not rem.isdigit():
                    print("❌ Enter a number!")
                    continue
                rem = int(rem)

                if rem == 0:
                    break
                if 1 <= rem <= len(cart):
                    item, price, qty, subtotal = cart.pop(rem - 1)
                    total_price -= subtotal
                    count -= qty
                    print(f"✅ {item} removed.")
                else:
                    print("❌ Invalid item number!")
            break
        elif remove_choice == "no":
            break
        else:
            print("❌ Enter yes or no only!")
if total_price == 0:
    print("\n⚠️ No items purchased.")
    print("Thank you for visiting our shop!")
    print("Visit Again 😊")
    exit()
discount = int(total_price * 0.10)
final_price = total_price - discount
d = {
    'Customer Name': user_name,
    'Phone Number': user_ph,
    'Addre': user_address,
    'Date': bill_date,
    'Time': bill_time,
    'Total Items': count,
    'Total Amount': f'{total_price} Rs.',
    'Discount': f'{discount} Rs.',
    'Final Payable': f'{final_price} Rs.'
}
print("\n============= BILL =============")
for i, j in d.items():
    print(f'{i:<20}  :  {j}')
    time.sleep(0.1)
print("\n===== PAYMENT METHOD =====")
account_no = "123456789"
while True:
    payment = input("Cash or Online (cash/online): ").lower()
    if payment == "cash":
        while True:
            cash = input("Enter cash amount: ")
            if not cash.isdigit():
                print("❌ Invalid amount!")
                continue
            cash = int(cash)
            if cash < final_price:
                print("❌ Insufficient cash!")
            else:
                change = cash - final_price
                print("✅ Payment successful!")
                break
        break
    elif payment == "online":
        print("\n📲 ONLINE PAYMENT")
        print(f"Account Number : {account_no}")
        print(f"Amount to Pay  : {final_price} Rs")
        input("Press Enter after sending payment...")
        print("✅ Online payment successful!")
        break
    else:
        print("❌ Enter 'cash' or 'online' only!")
print("\n========== FINAL RECEIPT ==========")
print(f"Customer Name : {user_name}")
print(f"Phone Number  : {user_ph}")
print(f"Address       : {user_address}")
print(f"Date          : {bill_date}")
print(f"Time          : {bill_time}")
print("\nPurchased Items:")
for item, price, qty, subtotal in cart:
    print(f"{item} x {qty}")
print(f"\nTotal Items   : {count}")
print(f"Total Paid    : {final_price} Rs")
if payment == "cash":
    print(f"💰 Returned Amount: {change} Rs")
print(f"Payment Mode  : {payment.title()}")
print("\nThank you for shopping with us!")
print("Visit Again 😊")