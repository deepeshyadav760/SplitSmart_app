# 💰 SplitSmart - Smart Expense Splitter

A modern, user-friendly expense splitting application built with Python. SplitSmart helps you manage shared expenses with friends, family, or roommates with ease.

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Usage](#usage)
- [File Structure](#file-structure)
- [How It Works](#how-it-works)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### Core Functionality
- **👤 User Management**: Create and manage multiple users with names and email addresses
- **👥 Group Creation**: Organize users into groups for shared expenses
- **💵 Flexible Expense Splitting**: 
  - Equal split among all members
  - Unequal split with custom amounts
  - Percentage-based splitting
- **📊 Debt Tracking**: Automatic debt calculation and simplification
- **✅ Settlement Recording**: Record payments between users to settle debts
- **💾 Data Persistence**: Save and load your data in JSON format

### Advanced Features
- **Smart Debt Simplification**: Minimizes the number of transactions needed to settle all debts
- **Precise Decimal Handling**: Uses Python's Decimal class for accurate financial calculations
- **Two Interfaces**: Choose between CLI (Command Line) or modern GUI

## 🖼️ Screenshots

### Modern GUI Interface
The application features a beautiful, modern interface with:
- Clean card-based layout
- Professional color scheme
- Intuitive navigation with tabbed interface
- Emoji icons for better visual recognition
- Responsive design with hover effects

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- tkinter (usually comes pre-installed with Python)

### Setup

1. **Clone or download the repository**
```bash
git clone https://github.com/yourusername/splitsmart.git
cd splitsmart
```

2. **Verify Python installation**
```bash
python --version
```

3. **Run the application**

For GUI version:
```bash
python splitsmart_gui.py
```

For CLI version:
```bash
python splitsmart.py
```

### No Additional Dependencies Required!
SplitSmart uses only Python standard library modules, so no pip installations are needed.

## 📖 Usage

### GUI Version (Recommended)

1. **Launch the application**
   ```bash
   python splitsmart_gui.py
   ```

2. **Add Users**
   - Navigate to the "👤 Users" tab
   - Enter name and email
   - Click "Add User"

3. **Create Groups**
   - Go to "👥 Groups" tab
   - Enter group name
   - Add comma-separated member names
   - Click "Create Group"

4. **Add Expenses**
   - Switch to "💵 Expenses" tab
   - Fill in expense details:
     - Group name
     - Description
     - Total amount
     - Who paid
     - Who's involved
     - Split type (equal/unequal/percent)
   - Click "Add Expense"

5. **View Debts**
   - Open "📊 Debts" tab
   - Enter group name
   - Click "Show Debts"

6. **Settle Payments**
   - Go to "✅ Settle" tab
   - Enter settlement details
   - Click "Settle Payment"

7. **Save/Load Data**
   - Use "💾 Data" tab
   - Save to continue later
   - Load previous sessions

### CLI Version

Run `python splitsmart.py` and follow the menu-driven interface:

```
SplitSmart Menu
1. Add User
2. Create Group
3. Add Expense
4. View Debts
5. Settle Up
6. Save Data
7. Load Data
8. Exit
```

## 📁 File Structure

```
splitsmart/
├── splitsmart.py           # Core logic and CLI interface
├── splitsmart_gui.py       # Modern GUI application
├── README.md               # This file
└── data.json              # Saved data (created on first save)
```

### File Descriptions

- **splitsmart.py**: Contains all the core classes (`User`, `Group`, `Expense`, `SplitSmart`) and CLI interface
- **splitsmart_gui.py**: Tkinter-based graphical user interface with modern design
- **data.json**: JSON file where your data is persisted (created when you save)

## 🔧 How It Works

### Data Models

#### User
```python
@dataclass
class User:
    name: str        # User's name
    email: str       # User's email
    id: str         # Unique identifier (UUID)
```

#### Expense
```python
@dataclass
class Expense:
    description: str           # What was the expense for
    payer_id: str             # Who paid
    total: Decimal            # Total amount
    shares: Dict[str, Decimal] # How much each person owes
    id: str                   # Unique identifier
```

#### Group
```python
@dataclass
class Group:
    name: str                          # Group name
    member_ids: List[str]              # List of user IDs
    expenses: List[Expense]            # All expenses
    debts: Dict[str, Dict[str, Decimal]] # Simplified debts
```

### Debt Simplification Algorithm

SplitSmart uses a sophisticated debt simplification algorithm:

1. **Calculate Net Balances**: For each user, calculate how much they're owed (positive) or owe (negative)
2. **Separate Creditors and Debtors**: Create two lists based on net balances
3. **Greedy Matching**: Match the largest creditor with the largest debtor
4. **Minimize Transactions**: Reduce the number of payments needed to settle all debts

**Example:**
- Before: A→B: $10, B→C: $10, C→A: $10 (3 transactions)
- After: No transactions needed (all cancel out)

### Split Types

1. **Equal Split**: Divides total equally, handles rounding by adjusting the last person's share

2. **Unequal Split**: You specify exact amounts for each person
   - Must sum to total amount

3. **Percentage Split**: You specify percentages for each person
   - Must sum to 100%
   - Amounts calculated with proper rounding

## 💡 Examples

### Example 1: Simple Equal Split

**Scenario**: Three friends go to dinner

```
Users: Alice, Bob, Charlie
Group: "Dinner Squad"
Expense: "Italian Restaurant"
Total: $90
Paid by: Alice
Split between: Alice, Bob, Charlie
Type: Equal

Result:
- Bob owes Alice: $30.00
- Charlie owes Alice: $30.00
```

### Example 2: Unequal Split

**Scenario**: Roommates splitting utilities

```
Users: Alice, Bob, Charlie
Group: "Apartment 4B"
Expense: "Monthly Utilities"
Total: $150
Paid by: Bob
Split between: Alice, Bob, Charlie
Type: Unequal
Values: 40, 50, 60

Result:
- Alice owes Bob: $40.00
- Charlie owes Bob: $60.00
```

### Example 3: Percentage Split

**Scenario**: Business partners sharing office rent

```
Users: Alice, Bob, Charlie
Group: "Startup Office"
Expense: "Office Rent"
Total: $3000
Paid by: Alice
Split between: Alice, Bob, Charlie
Type: Percent
Values: 50, 30, 20

Result:
- Bob owes Alice: $900.00
- Charlie owes Alice: $600.00
```

### Example 4: Complex Multiple Expenses

```
Group: "Vacation Friends"
Members: Alice, Bob, Charlie, David

Expense 1: Hotel ($400 by Alice, split equally)
Expense 2: Gas ($80 by Bob, split equally)
Expense 3: Dinner ($120 by Charlie, only Alice, Bob, Charlie)

After Simplification:
- Bob owes Alice: $60.00
- Charlie owes Alice: $20.00
- David owes Alice: $100.00
```

## 🎯 Key Features Explained

### 1. Precise Decimal Calculations
Uses Python's `Decimal` class to avoid floating-point errors common in financial applications.

```python
from decimal import Decimal, ROUND_HALF_UP
getcontext().prec = 12  # 12 decimal places precision
```

### 2. Smart Debt Simplification
Automatically reduces complex debt networks to minimum transactions:
- Uses net balance calculation
- Implements greedy matching algorithm
- Minimizes number of payments needed

### 3. Data Persistence
Saves all data in human-readable JSON format:
```json
{
  "users": [...],
  "groups": {
    "Group Name": {
      "expenses": [...],
      "debts": {...}
    }
  }
}
```

### 4. Error Handling
- Validates all inputs
- Prevents overpayment in settlements
- Ensures expense shares sum to total
- Checks user existence before operations

## 🐛 Troubleshooting

### Import Error
If you get `ImportError: cannot import name 'SplitSmart'`:

```bash
# Delete Python cache
rm -rf __pycache__
rm -f *.pyc

# Run with no cache
python -B splitsmart_gui.py
```

### GUI Not Opening
Ensure tkinter is installed:

```bash
# On Ubuntu/Debian
sudo apt-get install python3-tk

# On macOS (with Homebrew)
brew install python-tk

# On Windows
# Usually pre-installed, reinstall Python if needed
```

### Decimal/Rounding Issues
The app uses `Decimal` with `ROUND_HALF_UP` for financial accuracy. All amounts are automatically rounded to 2 decimal places.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Feature Ideas
- Export to PDF/Excel
- Multi-currency support
- Email notifications
- Mobile app version
- Expense categories and analytics
- Receipt photo attachment
- Recurring expenses
- Group expense history visualization

## 📝 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2024 SplitSmart

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 👨‍💻 Author

**SplitSmart Development Team**

## 🙏 Acknowledgments

- Built with Python's standard library
- UI designed with Tkinter
- Inspired by apps like Splitwise and Settle Up

---

**Made with ❤️ for splitting expenses fairly**

⭐ If you find this project useful, please give it a star on GitHub!