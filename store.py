import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).resolve().parent / "products.json"


def load_products():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            products = json.load(file)
            return products if isinstance(products, list) else []
    except (json.JSONDecodeError, OSError):
        print("Error: Data file could not load.")
        return []


def save_products(products):
    try:
        # ১. বড় হাতের 'W' ঠিক করে ছোট হাতের 'w' দেওয়া হয়েছে
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(products, file, ensure_ascii=False, indent=2)
    except OSError:
        print("Error: Data could not be saved to the file.")


def add_products(products):
    name = input("Enter product name: ").strip()
    if not name:
        print("Error: Product name cannot be empty.")
        return

    try:
        code = int(input("Enter product code number: ").strip())
        if code <= 0:
            print("Error: Product code must be greater than zero.")
            return
        # একই কোড আগে থেকে আছে কি না চেক করা (বোনাস সেফটি)
        if any(p.get("code") == code for p in products):
            print(f"Error: Product code {code} already exists!")
            return
    except ValueError:
        print("Error: Please provide a valid integer.")
        return

    try:
        price = float(input("Enter product price: ").strip())
        if price <= 0:
            print("Error: Product price must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid amount.")
        return

    try:
        stock = int(input("Enter product stock: ").strip())
        if stock <= 0:
            print("Error: Product stock must be greater than zero.")
            return
    except ValueError:
        print("Error: Please provide a valid integer.")
        return  # ২. এখানে return যোগ করা হয়েছে

    # ৩. এটিকে except ব্লকের বাইরে আনা হয়েছে এবং 'available' বানান ঠিক করা হয়েছে
    product = {
        "name": name,
        "code": code,
        "price": round(price, 2),
        "stock": stock,
        "available": True,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    products.append(product)
    save_products(products)
    print("Product added successfully!")


def view_products(products):
    if not products:
        print("No product found!")
        return

    print("\n---- PRODUCT LIST ----")
    for index, product in enumerate(products, start=1):
        status = "In stock ✔" if product.get("available") else "Out of stock ❌"
        # ৪. product('name') এর বদলে product.get('name') দেওয়া হয়েছে
        print(
            f"{index}. Name: {product.get('name')} | Code: {product.get('code')} | "
            f"Price: {product.get('price')} tk | Stock: {product.get('stock')} | "
            f"[{status}] | ({product.get('date')})"
        )


def search_products(products):
    if not products:
        print("No product found!")
        return

    try:
        keyword = int(input("Enter product code to search: ").strip())
    except ValueError:
        print("Error: Please enter a valid numeric product code.")
        return

    found = False
    print(f"\n---- Search result for code '{keyword}' ----")

    for product in products:
        # ৫. সংখ্যার ক্ষেত্রে 'in' এর বদলে '==' ব্যবহার করা হয়েছে
        if keyword == product.get("code"):
            status = "In stock ✔" if product.get("available") else "Out of stock ❌"
            print(f"Product name: {product.get('name')} - Code: [{product.get('code')}]")
            print(f"Product price: {product.get('price')} tk")
            print(f"Product stock: {product.get('stock')}")
            print(f"[{status}] - ({product.get('date')})")
            found = True
            break

    if not found:
        print("No matching product found!")


def sell_products(products):
    if not products:
        print("No product found!")
        return

    try:
        code_number = int(input("Enter product code to sell: ").strip())
    except ValueError:
        print("Error: Please enter a valid numeric product code.")
        return

    # কোড দিয়ে প্রোডাক্ট খুঁজে বের করা
    selected_product = None
    for product in products:
        if product.get("code") == code_number:
            selected_product = product
            break

    if not selected_product:
        print(f"No product found with code {code_number}!")
        return

    if selected_product["stock"] <= 0:
        print(f"Sorry! '{selected_product['name']}' is out of stock.")
        return

    try:
        quantity = int(input(f"Enter quantity to sell (Available: {selected_product['stock']}): ").strip())
        if quantity <= 0:
            print("Error: Quantity must be greater than zero.")
            return
        if quantity > selected_product["stock"]:
            print(f"Error: Not enough stock! Only {selected_product['stock']} available.")
            return
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    selected_product["stock"] -= quantity
    if selected_product["stock"] == 0:
        selected_product["available"] = False

    total_bill = round(selected_product["price"] * quantity, 2)
    save_products(products)
    print(f"Sold {quantity} unit(s) of '{selected_product['name']}'! Total Bill: {total_bill} tk")


def main():
    products = load_products()

    while True:
        print("\n==== STORE MANAGEMENT SYSTEM ====")
        print("1. Add products")
        print("2. View products")
        print("3. Search products")
        print("4. Sell products")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_products(products)
        elif choice == "2":
            view_products(products)
        elif choice == "3":
            search_products(products)
        elif choice == "4":
            sell_products(products)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
