""" record model."""

from datetime import date


class Rental:
    """Represent a car rental and its payment status."""

    def __init__(self, rental_id, car_id, customer_id, start_date, days,
                 total_cost, status="Active"):
        self.rental_id = rental_id
        self.car_id = car_id
        self.customer_id = customer_id
        self.start_date = start_date
        self.days = int(days)
        self.total_cost = float(total_cost)
        self.status = status

    def close(self):
        """Mark the rental as returned."""
        if self.status != "Active":
            raise ValueError("This rental is already closed.")
        self.status = "Returned"

    def is_active(self):
        """Return whether the rental is currently active."""
        return self.status == "Active"

    def to_dict(self):
        """Return rental data in a CSV-friendly dictionary."""
        return {
            "rental_id": self.rental_id,
            "car_id": self.car_id,
            "customer_id": self.customer_id,
            "start_date": self.start_date,
            "days": self.days,
            "total_cost": f"{self.total_cost:.2f}",
            "status": self.status,
        }

    def receipt(self):
        """Return a simple rental receipt."""
        return (f"Rental {self.rental_id}: car {self.car_id}, customer "
                f"{self.customer_id}, {self.days} day(s), "
                f"KSh {self.total_cost:,.2f}, {self.status}")

    @staticmethod
    def today():
        """Return today's date in ISO format."""
        return date.today().isoformat()

    def __str__(self):
        """Return the receipt for display."""
        return self.receipt()
