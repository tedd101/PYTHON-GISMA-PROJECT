

import csv
from pathlib import Path

from car import Car
from customer import Customer
from rental import Rental


class CarRentalSystem:

    """Load, manage, and save cars, customers, and rental records."""

    def __init__(self, data_dir=None):
        self.data_dir = Path(data_dir) if data_dir else Path(__file__).parent / "data"
        self.cars_file = self.data_dir / "cars.csv"
        self.customers_file = self.data_dir / "customers.csv"
        self.rentals_file = self.data_dir / "rentals.csv"
        self.cars = {}
        self.customers = {}
        self.rentals = {}
        self.load_data()

    @staticmethod
    def _read_csv(path):

        """Read a CSV file; return an empty list if it is not present."""
        try:
            with path.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            return []

    @staticmethod
    def _write_csv(path, fieldnames, rows):

        """Write dictionaries to a CSV file, replacing its old contents."""
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def load_data(self):

        """Load all records from CSV files into objects."""

        self.cars = {
            row["car_id"]: Car(**row) for row in self._read_csv(self.cars_file)
        }
        self.customers = {
            row["customer_id"]: Customer(**row)
            for row in self._read_csv(self.customers_file)
        }
        self.rentals = {
            row["rental_id"]: Rental(**row)
            for row in self._read_csv(self.rentals_file)
        }

    def save_data(self):

        """Save all current records to their CSV files."""

        self._write_csv(self.cars_file,
                        ["car_id", "make", "model", "year", "daily_rate", "available"],
                        [item.to_dict() for item in self.cars.values()])
        self._write_csv(self.customers_file,
                        ["customer_id", "name", "phone", "email"],
                        [item.to_dict() for item in self.customers.values()])
        self._write_csv(self.rentals_file,
                        ["rental_id", "car_id", "customer_id", "start_date",
                         "days", "total_cost", "status"],
                        [item.to_dict() for item in self.rentals.values()])

    def list_cars(self, available_only=False):

        """Return cars, optionally limited to available cars."""

        cars = list(self.cars.values())
        return [car for car in cars if car.available] if available_only else cars

    def add_customer(self, name, phone, email):

        """Create and store a customer with a generated identifier."""

        if not name.strip() or not phone.strip() or "@" not in email:
            raise ValueError("Enter a name, phone number, and valid email.")
        customer_id = self._next_id("C", self.customers)
        customer = Customer(customer_id, name.strip(), phone.strip(), email.strip())
        self.customers[customer_id] = customer
        self.save_data()
        return customer

    def rent_car(self, car_id, customer_id, days):
        """Create a rental for an available car and known customer."""
        car_id = next(
            (key for key in self.cars if key.lower() == car_id.lower()),
            None,
        )
        if car_id is None:
            raise ValueError("Car ID was not found.")
        if customer_id not in self.customers:
            raise ValueError("Customer ID was not found.")
        car = self.cars[car_id]
        if not car.available:
            raise ValueError("That car is not available.")
        days = int(days)
        cost = car.rental_cost(days)
        rental_id = self._next_id("R", self.rentals)
        rental = Rental(rental_id, car_id, customer_id, Rental.today(), days, cost)
        car.mark_rented()
        self.rentals[rental_id] = rental
        self.save_data()
        return rental

    def return_car(self, rental_id):

        """Close an active rental and make its car available again."""

        if rental_id not in self.rentals:
            raise ValueError("Rental ID was not found.")
        rental = self.rentals[rental_id]
        if not rental.is_active():
            raise ValueError("That rental has already been returned.")
        rental.close()
        self.cars[rental.car_id].mark_returned()
        self.save_data()
        return rental

    def rental_report(self):

        """Return all rentals as display-ready lines."""

        return [rental.receipt() for rental in self.rentals.values()]

    @staticmethod
    def _next_id(prefix, records):

        """Create the next  identifier for a record collection."""
        
        numbers = [int(key[1:]) for key in records if key.startswith(prefix)]
        return f"{prefix}{max(numbers, default=0) + 1:03d}"
