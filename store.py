import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("products.json")

def load_products():

    if not DATA_FILE.exists():
        return[]

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            products = json.load(file)
            return products if isinstance(products, list) else []
    except (json.JSONDecodeError,OSError):
        print("Error: Data file could not load to the file.")
        return []

def save_products(products):

    try:
        with DATA_FILE.open("W", encoding="utf-8") as file:
            json.dump(products, file, ensure_ascii=False, indent=2)
    except OSError:
        print("Error: Data could not save from the file.")

def add_products(products):
    name = input("Enter product name: ").strip()
    if not name:
        print("Error: Product name cannot be empty.")
        return

    try:
        code = int(input("Enter product code number: ").strip())
        if not code:
            print("Error: Product code cannot be empty.")
            return
    except ValueError:
        print("Error: Please provide a valid integer.")
        return

    try:
        price = float(input("Enter product price: "))
        if price <= 0:
            print("Error: Product price must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid amount.")
        return

    try:
        stock = int(input("Enter product stock: ").strip())
        if stock <= 0:
            print("Error: Product stock must be greater than zero")
            return
    except ValueError:
        print("Error: Please provide a valid integer.")

        product = {
            "name": name,
            "code": code,
            "price": round(price, 2),
            "stock": stock,
            "avaelable": True,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }

        products.append(product)
        save_products(products)
        print("Product added successfully!")

def view_products(products):
    if not products:
        print("No product found!")
        return

    print("\n---- PRODUCT LIST ---")
    for index, product in enumerate(products, start=1):
        satatus = ["In stock✔"] if product.get("availabe") else ["Out of stock"]
        print(f"Product name: {product('name')} - Product code: {product('code')} - Product price: {product('price')} - In stock: [{product['stock']}] - [{satatus}] - [{product('date')}] ")

def search_products(products):
    if not products:
        print("No product found!")
        return

    keyword = int(input("Enter product code to serach: ").strip())
    if not keyword:
        print("Error: Keyword cannot be empty.")
        return

    found = False

    print(f"Search result for '{keyword}'")

    for product in products:
        if keyword in product.get("code", ""):
            satatus = ["In stock✔"] if product.get("availabe") else ["Out of stock"]
            print(f"Product name: {product('name')} - Code: [{product('code')}]")
            print(f"Product price: {product('price')}")
            print(f"Product stock: {product('stock')}")
            print(f"{satatus} [{product('date')}]")

            found = True
    if not found:
        print("No product found!")

def sell_products(products):
    if not products:
        print("No product found")
        return

    code_number = int(input("Enter product code to sell: ").strip())
    if not code_number:
        print(" Error: Please enter product code to sell.")
        return

def main():
    products = load_products()


    while True:
        print("\nLibrary Mnagement System")
        print("1. Add products.")
        print("2. View products.")
        print("3. Search products.")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_products(products)
        elif choice == "2":
            view_products(products)
        elif choice == "3":
            search_products(products)

if __name__ == "__main__":
    main()
    
        
     



