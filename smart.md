# SplitSmart - Technical Analysis

## 1. 🎯 OOP Concepts Implementation

### ✅ **YES, this project follows OOP concepts extensively**

#### **Encapsulation**
```python
class SplitSmart:
    def __init__(self):
        self.users: Dict[str, User] = {}      # Private data
        self.groups: Dict[str, Group] = {}    # Private data
    
    # Public interface methods
    def add_user(self, name: str, email: str) -> User:
        # Internal implementation hidden from users
```
- **Private Data**: Internal dictionaries (`users`, `groups`) are accessed only through methods
- **Public Interface**: Methods like `add_user()`, `create_group()` provide controlled access
- **Data Hiding**: Implementation details hidden from external code

#### **Abstraction**
```python
# High-level interface - users don't need to know debt calculation details
ok, msg = ss.add_expense_to_group(gname, desc, payer, total, involved, stype, svals)

# Complex logic hidden inside
def simplify_debts(self):
    # Complex algorithm abstracted away
    # Users just call the method, don't worry about implementation
```
- Users interact with simple methods
- Complex debt simplification logic is abstracted
- Implementation details hidden behind method names

#### **Inheritance**
```python
class SplitSmartApp(tk.Tk):  # Inherits from Tkinter's Tk class
    def __init__(self):
        super().__init__()    # Calls parent constructor
        self.title("SplitSmart")
```
- GUI class inherits from `tk.Tk`
- Custom button class `ModernButton` inherits from `tk.Button`
- Reuses parent functionality

#### **Polymorphism**
```python
# Method overriding in GUI
class ModernButton(tk.Button):
    def on_enter(self, e):  # Custom behavior
        self['background'] = self['activebackground']
    
    def on_leave(self, e):  # Custom behavior
        self['background'] = self.default_bg
```
- Method overriding in custom button class
- Same interface, different behavior

#### **Composition**
```python
@dataclass
class Group:
    name: str
    member_ids: List[str]
    expenses: List[Expense]  # Group HAS-A list of Expenses
    debts: Dict[str, Dict[str, Decimal]]
```
- `Group` class contains `Expense` objects (composition)
- `SplitSmart` class contains `User` and `Group` objects
- "HAS-A" relationships clearly defined

---

## 2. 🏗️ SOLID Principles Analysis

### ✅ **S - Single Responsibility Principle (SRP)**

**FOLLOWED - Each class has ONE clear responsibility:**

```python
# User class - ONLY manages user data
@dataclass
class User:
    name: str
    email: str
    id: str

# Expense class - ONLY manages expense data
@dataclass
class Expense:
    description: str
    payer_id: str
    total: Decimal
    shares: Dict[str, Decimal]

# Group class - ONLY manages group operations and debts
class Group:
    def add_expense(self, expense: Expense)
    def simplify_debts(self)
    def settle_payment(self, from_id, to_id, amount)
    
# SplitSmart class - ONLY orchestrates overall operations
class SplitSmart:
    def add_user(...)
    def create_group(...)
    def add_expense_to_group(...)
```

**Separation of Concerns:**
- `User` → User data only
- `Expense` → Expense data only
- `Group` → Group logic and debt management
- `SplitSmart` → High-level coordination
- `SplitSmartApp` → UI/presentation layer

---

### ✅ **O - Open/Closed Principle (OCP)**

**FOLLOWED - Classes are open for extension, closed for modification:**

```python
# Can extend split types without modifying core logic
def add_expense_to_group(self, ..., split_type: str, split_values=None):
    if split_type == 'equal':
        # Equal split logic
    elif split_type in ('unequal', 'shares'):
        # Unequal split logic
    elif split_type in ('percent', 'percentage'):
        # Percentage split logic
    # Easy to add new split types here without changing existing code
```

**Extensibility:**
- New split types can be added without modifying existing code
- New UI components can be added to GUI without changing core logic
- Debt simplification algorithm can be swapped out
- New data formats can be added (currently JSON, could add XML, CSV)

---

### ⚠️ **L - Liskov Substitution Principle (LSP)**

**PARTIALLY FOLLOWED:**

```python
# GUI inheritance follows LSP
class SplitSmartApp(tk.Tk):
    # Can be used anywhere a Tk object is expected
    # Doesn't break parent class contract

class ModernButton(tk.Button):
    # Can substitute tk.Button anywhere
    # Adds behavior without breaking existing functionality
```

**Where it applies:**
- GUI components properly extend Tkinter classes
- Subclasses maintain parent class behavior

**Where it's not applicable:**
- Core business classes (User, Expense, Group) use composition instead of inheritance
- This is actually good design - favoring composition over inheritance

---

### ✅ **I - Interface Segregation Principle (ISP)**

**FOLLOWED - Classes have focused, client-specific interfaces:**

```python
# Group class has specific methods for different clients
class Group:
    # For adding expenses
    def add_expense(self, expense: Expense)
    
    # For settling debts
    def settle_payment(self, from_id, to_id, amount)
    
    # For viewing debts
    def get_readable_debts(self, users_map)
    
    # Internal use only
    def simplify_debts(self)
    def update_debts_from_expense(self, exp)
```

**No Fat Interfaces:**
- Each method serves a specific purpose
- Clients only use methods they need
- No forced implementation of unused methods

---

### ✅ **D - Dependency Inversion Principle (DIP)**

**PARTIALLY FOLLOWED:**

**Good aspects:**
```python
# High-level GUI depends on abstraction (SplitSmart class)
class SplitSmartApp(tk.Tk):
    def __init__(self):
        self.ss = SplitSmart()  # Depends on interface, not implementation
```

**Could be improved:**
- Could use interfaces/protocols for better testability
- Could inject dependencies instead of creating them
- Could use dependency injection for better modularity

**Improvement suggestion:**
```python
# Better DIP approach (not implemented currently)
from abc import ABC, abstractmethod

class ExpenseManager(ABC):
    @abstractmethod
    def add_user(self, name, email): pass
    
    @abstractmethod
    def create_group(self, name, members): pass

class SplitSmart(ExpenseManager):
    # Implementation
    pass

class SplitSmartApp(tk.Tk):
    def __init__(self, manager: ExpenseManager):  # Depends on abstraction
        self.ss = manager
```

---

## 3. 🔄 Flow & Logic Explanation

### **Overall Architecture Flow**

```
┌─────────────────────────────────────────────────────┐
│                  USER INTERFACE                      │
│  (splitsmart_gui.py OR splitsmart.py CLI)           │
└──────────────────────┬──────────────────────────────┘
                       │
                       │ User Actions
                       ▼
┌─────────────────────────────────────────────────────┐
│              SplitSmart Controller                   │
│  • add_user()                                        │
│  • create_group()                                    │
│  • add_expense_to_group()                           │
│  • view_debts()                                     │
│  • settle()                                         │
│  • save_to_file() / load_from_file()               │
└──────────────────────┬──────────────────────────────┘
                       │
                       │ Manages
                       ▼
┌─────────────────────────────────────────────────────┐
│                  Data Models                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │   User   │  │  Group   │  │ Expense  │         │
│  └──────────┘  └──────────┘  └──────────┘         │
└─────────────────────────────────────────────────────┘
                       │
                       │ Persists to
                       ▼
┌─────────────────────────────────────────────────────┐
│               JSON Storage (data.json)               │
└─────────────────────────────────────────────────────┘
```

---

### **Detailed Flow for Adding an Expense**

```
1. USER INPUT (GUI/CLI)
   ├─> Group name
   ├─> Description
   ├─> Total amount
   ├─> Payer name
   ├─> Involved members
   ├─> Split type
   └─> Split values (if needed)

2. VALIDATION PHASE
   ├─> Check if group exists
   ├─> Find payer user by name
   ├─> Validate payer exists
   ├─> Find all involved users by name
   ├─> Validate all users exist
   └─> Validate all users are in the group

3. SHARE CALCULATION
   │
   ├─> IF split_type == 'equal':
   │   ├─> Divide total by number of people
   │   ├─> Round each share to 2 decimals
   │   └─> Adjust last person's share to match total exactly
   │
   ├─> IF split_type == 'unequal':
   │   ├─> Use provided amounts
   │   └─> Validate sum equals total
   │
   └─> IF split_type == 'percent':
       ├─> Validate percentages sum to 100
       ├─> Calculate amount per percentage
       └─> Adjust last person's share for rounding

4. CREATE EXPENSE OBJECT
   Expense(
       description,
       payer_id,
       total,
       shares = {user_id: amount, ...}
   )

5. UPDATE GROUP DEBTS
   ├─> Add expense to group.expenses list
   ├─> Call update_debts_from_expense()
   │   ├─> For each person's share:
   │   │   ├─> If person != payer:
   │   │   └─> Add debt: person owes payer the share amount
   └─> Call simplify_debts()

6. DEBT SIMPLIFICATION
   ├─> Calculate net balance for each user
   │   ├─> Net = (money owed to user) - (money user owes)
   │   └─> Positive = creditor, Negative = debtor
   │
   ├─> Create creditor list (positive balances)
   ├─> Create debtor list (negative balances)
   │
   └─> Greedy matching algorithm:
       ├─> Match largest creditor with largest debtor
       ├─> Transfer minimum of the two amounts
       ├─> Update balances
       └─> Repeat until all balanced

7. RETURN RESULT
   └─> Return success message and current debts
```

---

### **Debt Simplification Algorithm (Detailed)**

```python
# EXAMPLE: Complex debt network
Initial debts:
  Alice paid $100, Bob owes $30, Charlie owes $30, David owes $40

Step 1: Calculate net balances
  Alice: +100 - 0 = +100 (creditor)
  Bob: 0 - 30 = -30 (debtor)
  Charlie: 0 - 30 = -30 (debtor)
  David: 0 - 40 = -40 (debtor)

Step 2: Separate and sort
  Creditors: [(Alice, 100)]
  Debtors: [(David, 40), (Bob, 30), (Charlie, 30)]

Step 3: Greedy matching
  Match Alice (100) with David (40)
    → David owes Alice $40
    → Alice remaining: 60
  
  Match Alice (60) with Bob (30)
    → Bob owes Alice $30
    → Alice remaining: 30
  
  Match Alice (30) with Charlie (30)
    → Charlie owes Alice $30
    → Alice remaining: 0

Final result: 3 transactions instead of potentially many more
```

---

### **Settlement Flow**

```
1. USER INITIATES SETTLEMENT
   ├─> Group name
   ├─> From user (payer)
   ├─> To user (receiver)
   └─> Amount

2. VALIDATION
   ├─> Check group exists
   ├─> Check both users exist
   ├─> Check amount > 0
   └─> Check debt exists and amount <= owed amount

3. UPDATE DEBTS
   ├─> Reduce debt by payment amount
   ├─> If debt becomes 0, remove it
   └─> Call simplify_debts() again

4. RESULT
   └─> Return updated debt status
```

---

### **Data Persistence Flow**

```
SAVE:
1. Collect all data from memory
   ├─> All users (with IDs)
   ├─> All groups (with member IDs)
   ├─> All expenses (with payer and shares)
   └─> All debts (creditor → debtor → amount)

2. Convert Decimal to string (for JSON)
3. Serialize to JSON
4. Write to file

LOAD:
1. Read JSON file
2. Parse JSON data
3. Reconstruct objects
   ├─> Create User objects
   ├─> Create Expense objects
   ├─> Create Group objects
   └─> Convert strings back to Decimal
4. Populate dictionaries in SplitSmart instance
```

---

### **Key Design Decisions**

1. **Why Decimal instead of float?**
   ```python
   # Float precision issues
   0.1 + 0.2 == 0.3  # False in float!
   
   # Decimal is precise
   Decimal('0.1') + Decimal('0.2') == Decimal('0.3')  # True!
   ```

2. **Why simplify debts?**
   - Minimizes transactions
   - Easier to settle
   - Clearer view of obligations

3. **Why separate GUI and logic?**
   - Reusability (can add web interface)
   - Testability (test logic without GUI)
   - Maintainability (change UI without touching logic)

4. **Why use dataclasses?**
   ```python
   @dataclass
   class User:
       name: str
       email: str
       id: str = field(default_factory=lambda: str(uuid.uuid4()))
   ```
   - Less boilerplate code
   - Automatic `__init__`, `__repr__`, `__eq__`
   - Type hints built-in

---

## Summary

### **OOP Score: 9/10** ✅
- Strong encapsulation
- Good abstraction
- Proper inheritance where needed
- Composition over inheritance
- Clear object relationships

### **SOLID Score: 7.5/10** ✅
- ✅ SRP: Excellent
- ✅ OCP: Very Good
- ⚠️ LSP: Limited applicability (good where used)
- ✅ ISP: Good
- ⚠️ DIP: Could be improved with interfaces

### **Code Quality: 8.5/10** ✅
- Clean architecture
- Well-documented
- Type hints used
- Good error handling
- Maintainable structure

### **Potential Improvements**
1. Add abstract base classes/protocols
2. Implement dependency injection
3. Add unit tests
4. Add logging
5. Implement observer pattern for UI updates
6. Add validation layer
7. Consider repository pattern for data persistence