import tracker_utils

def run_tracker():
    # Load existing data at startup
    category_totals = tracker_utils.load_data()
    
    print("--- Welcome to Python Finance Tracker ---")
    
    while True:
        print("\nOptions: 1. Add Expense | 2. Show Summary | 3. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            category = input("Enter category (e.g., Food, Rent): ").capitalize()
            try:
                price = float(input("Enter amount: "))
                # Update local dictionary
                category_totals[category] = category_totals.get(category, 0) + price
                # Save to file
                tracker_utils.save_data(category, price)
                print("Expense saved!")
            except ValueError:
                print("Invalid input! Please enter a number for the price.")

        elif choice == "2":
            print("\n--- Spending Summary ---")
            for cat, amt in category_totals.items():
                print(f"{cat}: ${amt:.2f}")
            print(f"Total: ${tracker_utils.calculate_total(category_totals):.2f}")

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    run_tracker()