from db_mysql import get_menu, save_transaction, save_transaction1
import random

def display_menu():
    menu = get_menu()

    print("\n========= MENU =========")

    current_category = ""
    for item in menu:
        if item[3] != current_category:
            current_category = item[3]
            print(f"\n--- {current_category.upper()} ---")

        print(f"{item[0]}. {item[1]} - ₱{item[2]}")

def compute_total(price, quantity):
    return round(price * quantity, 2)

def process_payment(total):
    while True:
        try:
            cash = float(input("\nEnter cash amount: ₱"))

            if cash < total:
                print("Insufficient cash! Try again.")
                continue

            change = round(cash - total, 2)
            return cash, change

        except ValueError:
            print("Invalid input!")

def main():
    while True:
        menu = get_menu()

        if not menu:
            print("No data in database!")
            break

        cart = []

        while True:
            display_menu()

            try:
                choice = int(input("\nSelect item number: "))
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print("Invalid input!")
                continue

            selected = None
            for item in menu:
                if item[0] == choice:
                    selected = item
                    break

            if not selected:
                print("Invalid choice!")
                continue

            item_total = compute_total(selected[2], quantity)

            cart.append({
                "name": selected[1],
                "category": selected[3],
                "price": selected[2],
                "qty": quantity,
                "total": item_total
            })

            print(f"\n✔ Added: {selected[1]} x{quantity} = ₱{item_total}")

            more = input("\nAdd more? (y/n): ").lower()
            if more != 'y':
                break

        # CHECKOUT
      
        grand_total = sum(item["total"] for item in cart)

        print("\n===== CART SUMMARY =====")
        for item in cart:
            print(f"{item['name']} x{item['qty']} = ₱{item['total']}")

        print("------------------------")
        print(f"TOTAL: ₱{grand_total}")

        cash, change = process_payment(grand_total)

        
        # TRANSACTION ID

        transaction_id = "TX-" + str(random.randint(10000, 99999))

        items_text = ", ".join(
            [f"{i['name']} x{i['qty']}" for i in cart]
        )

        print("\nDEBUG: Saving transactions...")  # 🔥 DEBUG

        
        # SAVE TO transactions1
        
        try:
            save_transaction1(
                transaction_id,
                items_text,
                grand_total,
                cash,
                change
            )
            print("✔ transactions1 saved")
        except Exception as e:
            print("❌ transactions1 ERROR:", e)

   
        # SAVE TO transactions (PER ITEM)
       
        for item in cart:
            print("DEBUG saving item ->", item["name"])  # 🔥 DEBUG

            try:
                save_transaction(
                    item["name"],
                    item["category"],
                    item["price"],
                    item["qty"],
                    item["total"],
                    cash,
                    change
                )
                print("✔ saved:", item["name"])
            except Exception as e:
                print("❌ transactions ERROR:", e)

     
        # RECEIPT
      
        print("\n======= RECEIPT =======")
        print(f"Transaction ID: {transaction_id}")

        for item in cart:
            print(f"{item['name']} x{item['qty']} = ₱{item['total']}")

        print("-----------------------")
        print(f"TOTAL: ₱{grand_total}")
        print(f"Cash: ₱{cash}")
        print(f"Change: ₱{change}")
        print("=======================")

        again = input("\nStart new order? (y/n): ").lower()
        if again != 'y':
            print("Thank you for ordering! ☕")
            break

if __name__ == "__main__":
    main()