"""Customer model used by the rental system."""


class Customer:
    """Represent a person who can rent a car."""

    def __init__(self, customer_id, name, phone, email):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email

    def update_phone(self, phone):
        """Update the customer's phone number."""
        if not phone.strip():
            raise ValueError("Phone number cannot be blank.")
        self.phone = phone.strip()

    def update_email(self, email):
        """Update the customer's email address."""
        if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
            raise ValueError("Enter a valid email address.")
        self.email = email.strip()

    def to_dict(self):
        """Return customer data in a CSV-friendly dictionary."""
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
        }

    def summary(self):
        """Return a readable customer summary."""
        return f"{self.customer_id}: {self.name} | {self.phone} | {self.email}"

    def __str__(self):
        """Return the customer summary for display."""
        return self.summary()
