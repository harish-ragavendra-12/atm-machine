# ATM Machine Simulation

A simple ATM machine simulation built using Python.  
This project allows users to perform basic banking operations through a command-line interface.

## Features

- User PIN authentication
- Maximum 3 login attempts
- Check account balance
- Deposit money
- Withdraw money
- Insufficient balance handling
- Invalid menu option handling
- Validation for negative deposit and withdrawal amounts
- Exception handling for invalid input

## Concepts Used

- Functions
- Loops
- Conditional statements
- Exception handling (`try-except`)
- Input validation
- Return values
- Menu-driven programming

## Technologies

- Python 3

## Project Structure

```text
atm_machine/
│
├── main.py
├── README.md
└── .gitignore
```

## How to Run

1. Clone the repository

```bash
git clone https://github.com/harish-ragavendra-12/atm-machine.git
```

2. Open the project folder

```bash
cd atm-machine
```

3. Run the program

```bash
python main.py
```

## Sample Output

```text
Enter your PIN number: 1234

Login successful

1.Check Balance
2.Deposit Money
3.Withdraw Money
4.Exit

Enter option: 1

Your balance is 10000
```

## Future Improvements

- Multiple user accounts
- PIN change feature
- Transaction history
- File handling/database integration
- Object-Oriented Programming (OOP) version

## Author

Harish Ragavendra