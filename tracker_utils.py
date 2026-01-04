def calculate_total(expense_dict):
    """Calculates total from a dictionary."""
    return sum(expense_dict.values())

def save_data(category, price):
    """Appends data to a text file."""
    with open("expenses.txt", "a") as file:
        file.write(f"{category}:{price}\n")

def load_data():
    """Reads the file and returns a dictionary of totals."""
    totals = {}
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                # Splits "Food:10.5" into ["Food", "10.5"]
                category, amount = line.strip().split(":")
                totals[category] = totals.get(category, 0) + float(amount)
    except FileNotFoundError:
        return {} # Return empty if file doesn't exist yet
    return totals