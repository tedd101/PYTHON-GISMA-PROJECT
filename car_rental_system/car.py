"""Car model used by the rental system."""


class Car:
    """Represent a car available for rental."""

    def __init__(self, car_id, make, model, year, daily_rate, available=True):
        self.car_id = car_id
        self.make = make
        self.model = model
        self.year = int(year)
        self.daily_rate = float(daily_rate)
        self.available = str(available).lower() in ("true", "1", "yes")

    def mark_rented(self):
        """Mark this car unavailable."""
        if not self.available:
            raise ValueError("That car is already rented.")
        self.available = False

    def mark_returned(self):
        """Mark this car available after a return."""
        if self.available:
            raise ValueError("That car is already available.")
        self.available = True

    def rental_cost(self, days):
        """Calculate the rental cost for a positive number of days."""
        if int(days) <= 0:
            raise ValueError("Rental days must be greater than zero.")
        return self.daily_rate * int(days)

    def to_dict(self):
        """Return car data in a CSV-friendly dictionary."""
        return {
            "car_id": self.car_id,
            "make": self.make,
            "model": self.model,
            "year": self.year,
            "daily_rate": f"{self.daily_rate:.2f}",
            "available": self.available,
        }

    def __str__(self):
        """Return a readable summary of the car."""
        status = "Available" if self.available else "Rented"
        return (f"{self.car_id}: {self.year} {self.make} {self.model} | "
                f"KSh {self.daily_rate:,.2f}/day | {status}")
