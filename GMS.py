import csv
import os

class GroceryManagement:
    def __init__(self, filename='grocery_inventory.csv'):
        self.filename = filename
        self.inventory = self.load_inventory()

    def load_inventory(self):
        """Load grocery inventory from CSV file."""
        if not os.path.exists(self.filename):
            return []
        
        with open(self.filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            return [row for row in reader]

    def save_inventory(self):
        """Save grocery inventory to CSV file."""
        try:
            with open(self.filename, mode='w', newline='') as file:
                fieldnames = ['ItemID', 'ItemName', 'Quantity', 'Price']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.inventory)
        except Exception as e:
            print(f"Error saving grocery inventory: {e}")

    def add_item(self, item_id, item_name, quantity, price):
        """Add a new grocery item to the inventory."""
        for item in self.inventory:
            if item['ItemID'] == item_id:
                print("Item ID already exists.")
                return

        new_item = {
            'ItemID': item_id,
            'ItemName': item_name,
            'Quantity': quantity,
            'Price': price,
        }
        self.inventory.append(new_item)
        self.save_inventory()

    def update_item(self, item_id, quantity):
        """Update the quantity of a grocery item."""
        for item in self.inventory:
            if item['ItemID'] == item_id:
                item['Quantity'] = quantity
                self.save_inventory()
                return
        print("Item not found.")

    def remove_item(self, item_id):
        """Remove a grocery item from the inventory."""
        self.inventory = [item for item in self.inventory if item['ItemID'] != item_id]
        self.save_inventory()

    def display_inventory(self):
        """Display the current grocery inventory."""
        print(f"{'ItemID':<10}{'ItemName':<20}{'Quantity':<10}{'Price':<10}")
        for item in self.inventory:
            print(f"{item['ItemID']:<10}{item['ItemName']:<20}{item['Quantity']:<10}{item['Price']:<10}")

    def search_item(self, item_id):
        """Search for a grocery item in the inventory."""
        for item in self.inventory:
            if item['ItemID'] == item_id:
                print(f"Grocery item found: {item}")
                return
        print("Item not found.")

    def list_items_below_quantity(self, quantity_threshold):
        """List grocery items with quantity below threshold."""
        print(f"Grocery items with quantity below {quantity_threshold}:")
        for item in self.inventory:
            if int(item['Quantity']) < quantity_threshold:
                print(f"{item['ItemID']:<10}{item['ItemName']:<20}{item['Quantity']:<10}{item['Price']:<10}")

    def total_inventory_value(self):
        """Calculate total value of grocery inventory."""
        total_value = 0
        for item in self.inventory:
            total_value += int(item['Quantity']) * float(item['Price'])
        print(f"Total grocery inventory value: ₹{total_value:.2f}")

    def get_item_with_highest_quantity(self):
        """Get grocery item with highest quantity."""
        if self.inventory:
            max_item = max(self.inventory, key=lambda item: int(item['Quantity']))
            print(f"Item with highest quantity: {max_item['ItemName']} (ID: {max_item['ItemID']}) - Quantity: {max_item['Quantity']}")
        else:
            print("Inventory is empty.")

    def get_item_with_lowest_quantity(self):
        """Get grocery item with lowest quantity."""
        if self.inventory:
            min_item = min(self.inventory, key=lambda item: int(item['Quantity']))
            print(f"Item with lowest quantity: {min_item['ItemName']} (ID: {min_item['ItemID']}) - Quantity: {min_item['Quantity']}")
        else:
            print("Inventory is empty.")

    def sort_inventory_by_price(self):
        """Sort grocery inventory by price."""
        self.inventory.sort(key=lambda item: float(item['Price']))
        print("Grocery inventory sorted by price.")
        self.display_inventory()

def main():
    grocery_system = GroceryManagement()

    while True:
        print("\nGrocery Management System")
        print("1. Display Inventory")
        print("2. Add Grocery Item")
        print("3. Update Item Quantity")
        print("4. Remove Grocery Item")
        print("5. Search Grocery Item")
        print("6. List Items Below Quantity Threshold")
        print("7. Calculate Total Inventory Value")
        print("8. Item with Highest Quantity")
        print("9. Item with Lowest Quantity")
        print("10. Sort Inventory by Price")
        print("11. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            grocery_system.display_inventory()
        elif choice == '2':
            item_id = input("Enter Item ID: ")
            item_name = input("Enter Item Name: ")
            try:
                quantity = int(input("Enter Quantity: "))
                price = float(input("Enter Price: "))
                grocery_system.add_item(item_id, item_name, quantity, price)
            except ValueError:
                print("Invalid input. Quantity must be an integer, and price must be a number.")
        elif choice == '3':
            item_id = input("Enter Item ID to update: ")
            try:
                quantity = int(input("Enter new Quantity: "))
                grocery_system.update_item(item_id, quantity)
            except ValueError:
                print("Invalid quantity.")
        elif choice == '4':
            item_id = input("Enter Item ID to remove: ")
            grocery_system.remove_item(item_id)
        elif choice == '5':
            item_id = input("Enter Item ID to search: ")
            grocery_system.search_item(item_id)
        elif choice == '6':
            try:
                threshold = int(input("Enter quantity threshold: "))
                grocery_system.list_items_below_quantity(threshold)
            except ValueError:
                print("Invalid threshold.")
        elif choice == '7':
            grocery_system.total_inventory_value()
        elif choice == '8':
            grocery_system.get_item_with_highest_quantity()
        elif choice == '9':
            grocery_system.get_item_with_lowest_quantity()
        elif choice == '10':
            grocery_system.sort_inventory_by_price()
        elif choice == '11':
            print("Exiting Grocery Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()