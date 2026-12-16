

from car_rental_system import CarRentalSystem


def show_menu():
    """Display the available actions."""
    print("\n=== Car Rental Management System ===")
    print("1. List all cars")
    print("2. List available cars")
    print("3. Register a customer")
    print("4. Rent a car")
    print("5. Return a car")
    print("6. View customers")
    print("7. View rental report")
    print("0. Save and exit")


def run_app():
    """Run the menu until the user chooses to exit."""
    system = CarRentalSystem()
    actions = {
        "1": lambda: print_lines(str(car) for car in system.list_cars()),
        "2": lambda: print_lines(str(car) for car in system.list_cars(True)),
        "3": lambda: register_customer(system),
        "4": lambda: rent_car(system),
        "5": lambda: return_car(system),
        "6": lambda: print_lines(c.summary() for c in system.customers.values()),
        "7": lambda: print_lines(system.rental_report()),
    }
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            system.save_data()
            print("Data saved. Goodbye!")
            break
        try:
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Please choose a listed option.")
        except (ValueError, KeyError, OSError) as error:
            # Keep the menu running when user input or file operations fail.
            print(f"Could not complete that action: {error}")


def print_lines(lines):
    """Print lines or a friendly message when there are no records."""
    found = False
    for line in lines:
        print(line)
        found = True
    if not found:
        print("No records to display.")


def register_customer( system):
    """Collect customer details and register a customer."""
    customer = system.add_customer(
        input("Customer name: "), input("Phone:   "), input("Email:   "))
    print(f"Registered { customer}")





def rent_car(system):
    """Collect rental details and show a receipt."""
    car_id = input("Car ID: ").strip().upper()
    customer_id = input(" Customer ID: ").strip().upper()
    days = input("Number of rental days: ").strip()
    rental = system.rent_car(car_id, customer_id, days)
    print(f"Rental confirmed. {  rental.receipt ()}")



def return_car(system):
    """Collect a rental ID and process its return."""
    rental_id = input("Rental ID: ").strip().upper()
    rental = system.return_car(rental_id)
    print(f"Return processed. {rental.receipt()}")


if __name__ == "__main__":
    run_app()
