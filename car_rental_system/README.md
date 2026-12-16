# Car Rental Management System

A command-line application for managing cars, customers, and rentals using CSV files.

## Features

- View all cars or only cars that are available.
- Register customers with automatically generated customer IDs.
- Rent an available car for a specified number of days.
- Calculate rental totals from each car's daily rate.
- Return active rentals and restore vehicles to available status.
- View registered customers and rental reports.
- Automatically load and save records in CSV files.
- Validate missing IDs, unavailable cars, invalid rental periods, and user input.

## Requirements

- Python 3.8 or later
- A terminal or command prompt
- No third-party Python packages

## Installation

1. Download or clone this project.
2. Open a terminal in the project folder.
3. Verify that Python is installed:

   ```powershell
   python --version
   ```

The application uses only Python's standard library, so no package installation is required.

## Running the Program

Run the application from the project directory:

```powershell
python main.py
```

The main menu displays these options:

```text
1. List all cars
2. List available cars
3. Register a customer
4. Rent a car
5. Return a car
6. View customers
7. View rental report
0. Save and exit
```

Enter a menu number and follow the prompts. Choosing `0` saves all changes and closes the program.

## Example Usage

### Register a customer

```text
Choose an option: 3
Customer name: Alex Smith
Phone:   +254700123456
Email:   alex@example.com
Registered C006: Alex Smith | +254700123456 | alex@example.com
```

### Rent a car

```text
Choose an option: 4
Car ID: kdy123d
Customer ID: C006
Number of rental days: 3
Rental confirmed. Rental R002: car kdy123d, customer C006, 3 day(s), KSh 13,500.00, Active
```

For a return, choose option `5` and enter the rental ID. For example, entering `R002` changes it to `Returned` and makes `kdy123d` available again.

## Key Project Files

- `main.py` -this provides the interactive command-line menu and input handling.
- `car.py` - it defines the `Car` class and vehicle operations.
- `customer.py` - this defines the `Customer` class and customer details.
- `rental.py` - also defines the `Rental` class, status, and receipts.
- `car_rental_system.py` - it implements business logic and CSV data persistence.
- `data/cars.csv` - Stores the vehicle fleet.
- `data/customers.csv` - Stores customer records.
- `data/rentals.csv` - Stores rental records and statuses.

## Data Storage

The application reads and writes the three CSV files inside `data/`. Keep the `data` folder in the project directory. Records are loaded when the program starts and saved after customer registration, rental creation, rental return, or menu exit.

The included customer records use fictional names and dummy contact details for demonstration only. Replace them with authorized data for local use; do not publish personal customer information.

## Project Structure

```text
car_rental_system/
|-- main.py
|-- car_rental_system.py
|-- car.py
|-- customer.py
|-- rental.py
|-- README.md
`-- data/
    |-- cars.csv
    |-- customers.csv
    `-- rentals.csv

 


