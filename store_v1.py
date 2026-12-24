# store_v1.py - final version 1 (section A, step 6)

TAX_PERCENT = 10      # tax rate in percent (a made-up number)

subtotal = 0          # total of all lines, before discount
item_count = 0        # total quantity of items

print("=" * 40)
print("   Small Shop Cash Register - v1")
print("=" * 40)

while True:
    print()
    print("1) Add item")
    print("2) Show current total")
    print("3) Print invoice and finish")
    print("0) Exit without invoice")
    choice = input("Choice: ").strip()

    match choice:
        case "1":
            name = input("Item name: ").strip()

            # ask until the price is a positive whole number
            while True:
                text = input("Unit price (Toman): ").strip()
                if text.isdecimal() and int(text) > 0:
                    price = int(text)
                    break
                print("Please enter a positive whole number.")

            # ask until the quantity is a positive whole number
            while True:
                text = input("Quantity: ").strip()
                if text.isdecimal() and int(text) > 0:
                    qty = int(text)
                    break
                print("Please enter a positive whole number.")

            line_total = price * qty
            subtotal += line_total
            item_count += qty
            print(f"{name}: {qty} x {price:,} = {line_total:,} Toman")

        case "2":
            print(f"Items: {item_count}   Current total: {subtotal:,} Toman")

        case "3":
            if item_count == 0:
                print("No items yet.")
            else:
                # bigger limit must be checked first
                if subtotal >= 2_000_000:
                    percent = 10
                elif subtotal >= 500_000:
                    percent = 5
                else:
                    percent = 0

                discount = subtotal * percent // 100
                after_discount = subtotal - discount
                tax = after_discount * TAX_PERCENT // 100
                total = after_discount + tax

                print()
                print("=" * 40)
                print("                INVOICE")
                print("=" * 40)
                print(f"{'Items':<14}: {item_count:>12}")
                print(f"{'Subtotal':<14}: {subtotal:>12,} Toman")
                print(f"{'Discount':<14}: {discount:>12,} Toman ({percent}%)")
                print(f"{'Tax':<14}: {tax:>12,} Toman ({TAX_PERCENT}%)")
                print("-" * 40)
                print(f"{'Total to pay':<14}: {total:>12,} Toman")
                break

        case "0":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice.")
