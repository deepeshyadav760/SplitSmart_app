#!/usr/bin/env python3
"""
SplitSmart - CLI Expense Splitter

Features:
- Create Users
- Create Groups (with members)
- Add Expenses (equal / unequal / percent / shares)
- Maintain debts per group, simplify debts
- Record settlements (payments between users)
- Save / Load data to JSON
- Menu-driven interface
"""

from decimal import Decimal, ROUND_HALF_UP, getcontext
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Tuple
import json
import uuid
import sys

# set decimal precision
getcontext().prec = 12

def D(x) -> Decimal:
    return Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

@dataclass
class User:
    name: str
    email: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

@dataclass
class Expense:
    description: str
    payer_id: str
    total: Decimal
    shares: Dict[str, Decimal]  # user_id -> amount owed (positive)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

@dataclass
class Group:
    name: str
    member_ids: List[str]
    expenses: List[Expense] = field(default_factory=list)
    # debts: mapping creditor_id -> debtor_id -> amount (debtor owes creditor)
    debts: Dict[str, Dict[str, Decimal]] = field(default_factory=dict)

    def ensure_debtor_creditor(self, user_id):
        if user_id not in self.debts:
            self.debts[user_id] = {}

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)
        self.update_debts_from_expense(expense)
        self.simplify_debts()

    def update_debts_from_expense(self, exp: Expense):
        payer = exp.payer_id
        self.ensure_debtor_creditor(payer)
        for uid, share in exp.shares.items():
            share = D(share)
            if uid == payer:
                # payer's own share -> no debt between payer & payer
                continue
            # debtor uid owes payer 'share'
            # add to existing
            self.ensure_debtor_creditor(uid)
            prev = self.debts[payer].get(uid, D('0.00'))
            self.debts[payer][uid] = D(prev + share)

    def simplify_debts(self):
        """
        Convert debts so each pair has only one direction and collapse via transitive simplification.
        Approach:
          - Create net balances per user: positive means others owe them, negative means they owe others.
          - Then greedily match debtors to creditors to create simplified debts (minimal number of edges).
        """
        # compute net per user
        net: Dict[str, Decimal] = {uid: D('0.00') for uid in self.member_ids}
        for creditor, debtors in self.debts.items():
            for debtor, amt in debtors.items():
                amt = D(amt)
                net[creditor] = D(net[creditor] + amt)
                net[debtor] = D(net[debtor] - amt)

        # reset debts
        for uid in self.member_ids:
            self.debts[uid] = {}

        # lists of (user_id, amount)
        creditors = [(uid, amt) for uid, amt in net.items() if amt > 0]
        debtors = [(uid, -amt) for uid, amt in net.items() if amt < 0]

        # sort largest first (not required but stabilizes)
        creditors.sort(key=lambda x: x[1], reverse=True)
        debtors.sort(key=lambda x: x[1], reverse=True)

        i = j = 0
        while i < len(creditors) and j < len(debtors):
            cred_id, cred_amt = creditors[i]
            debt_id, debt_amt = debtors[j]
            x = min(cred_amt, debt_amt)
            x = D(x)
            if x > 0:
                self.debts[cred_id][debt_id] = D(self.debts[cred_id].get(debt_id, D('0.00')) + x)
                creditors[i] = (cred_id, D(cred_amt - x))
                debtors[j] = (debt_id, D(debt_amt - x))
            if creditors[i][1] == D('0.00'):
                i += 1
            if debtors[j][1] == D('0.00'):
                j += 1

        # Clean zeros
        for cred in list(self.debts.keys()):
            for deb in list(self.debts[cred].keys()):
                if self.debts[cred][deb] == D('0.00'):
                    del self.debts[cred][deb]

    def settle_payment(self, from_id: str, to_id: str, amount: Decimal) -> Tuple[bool, str]:
        amount = D(amount)
        if amount <= 0:
            return False, "Amount must be positive."
        # reduce debt where to_id is creditor and from_id is debtor
        self.ensure_debtor_creditor(to_id)
        existing = self.debts[to_id].get(from_id, D('0.00'))
        if existing >= amount:
            self.debts[to_id][from_id] = D(existing - amount)
            if self.debts[to_id][from_id] == D('0.00'):
                del self.debts[to_id][from_id]
            self.simplify_debts()
            return True, "Payment recorded."
        else:
            # Could be paying more than owed -> allow negative? We'll disallow overpayment.
            return False, f"Payment exceeds owed amount (owed {existing})."

    def get_readable_debts(self, users_map: Dict[str, User]) -> List[str]:
        lines = []
        for cred, debtors in self.debts.items():
            for deb, amt in debtors.items():
                if amt > 0:
                    cred_name = users_map[cred].name if cred in users_map else cred
                    deb_name = users_map[deb].name if deb in users_map else deb
                    lines.append(f"{deb_name} owes {cred_name} ₹{amt}")
        if not lines:
            lines = ["No debts."]
        return lines

class SplitSmart:
    def __init__(self):
        self.users: Dict[str, User] = {}
        self.groups: Dict[str, Group] = {}

    # --- user / group utilities ---
    def add_user(self, name: str, email: str) -> User:
        u = User(name=name.strip(), email=email.strip())
        self.users[u.id] = u
        return u

    def find_user_by_name(self, name: str) -> List[User]:
        name = name.strip().lower()
        return [u for u in self.users.values() if u.name.lower() == name]

    def find_user_by_email(self, email: str) -> List[User]:
        email = email.strip().lower()
        return [u for u in self.users.values() if u.email.lower() == email]

    def create_group(self, name: str, member_names: List[str]) -> Tuple[bool, str]:
        name = name.strip()
        if name in self.groups:
            return False, "Group with that name already exists."
        member_ids = []
        for nm in member_names:
            nm = nm.strip()
            matches = [u for u in self.users.values() if u.name.lower() == nm.lower()]
            if not matches:
                return False, f"User '{nm}' not found. Add user first."
            member_ids.append(matches[0].id)
        g = Group(name=name, member_ids=member_ids)
        self.groups[name] = g
        return True, "Group created."

    def add_expense_to_group(self, group_name: str, description: str, payer_name: str,
                             total_amount: Decimal, involved_names: List[str],
                             split_type: str, split_values: List[Decimal]=None) -> Tuple[bool, str]:
        if group_name not in self.groups:
            return False, "Group not found."
        group = self.groups[group_name]
        # find payer
        payer_matches = [u for u in self.users.values() if u.name.lower() == payer_name.strip().lower()]
        if not payer_matches:
            return False, "Payer not found."
        payer_id = payer_matches[0].id

        # involved members -> map to ids
        involved_ids = []
        for nm in involved_names:
            nm = nm.strip()
            matches = [u for u in self.users.values() if u.name.lower() == nm.lower()]
            if not matches:
                return False, f"Involved user '{nm}' not found."
            uid = matches[0].id
            if uid not in group.member_ids:
                return False, f"User '{nm}' not in group '{group_name}'."
            involved_ids.append(uid)

        total_amount = D(total_amount)
        shares: Dict[str, Decimal] = {}
        split_type = split_type.strip().lower()
        if split_type == 'equal':
            n = len(involved_ids)
            if n == 0:
                return False, "No involved members."
            raw = total_amount / Decimal(n)
            # to distribute rounding, compute for each and adjust last
            raw = raw.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            for uid in involved_ids[:-1]:
                shares[uid] = raw
            # last gets remainder
            sum_so_far = sum(shares.values(), D('0.00'))
            shares[involved_ids[-1]] = D(total_amount - sum_so_far)
        elif split_type in ('unequal', 'shares'):
            # split_values are exact amounts per involved member (length must match)
            if not split_values or len(split_values) != len(involved_ids):
                return False, "split_values length mismatch."
            # ensure they sum to total
            ssum = sum(D(x) for x in split_values)
            if D(ssum) != total_amount:
                return False, f"Sum of shares {ssum} != total {total_amount}."
            for uid, val in zip(involved_ids, split_values):
                shares[uid] = D(val)
        elif split_type in ('percent', 'percentage'):
            if not split_values or len(split_values) != len(involved_ids):
                return False, "percentages length mismatch."
            ssum = sum(D(x) for x in split_values)
            if D(ssum) != D('100'):
                return False, f"Sum of percentages {ssum} != 100."
            # compute amounts
            computed = []
            for pct in split_values:
                amt = (D(pct) * total_amount / D('100')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                computed.append(amt)
            # adjust last to match exactly
            sumc = sum(computed, D('0.00'))
            computed[-1] = D(total_amount - (sumc - computed[-1]))
            for uid, amt in zip(involved_ids, computed):
                shares[uid] = D(amt)
        else:
            return False, "Unknown split type."

        # create expense
        exp = Expense(description=description, payer_id=payer_id, total=total_amount, shares=shares)
        group.add_expense(exp)
        return True, "Expense recorded."

    def view_debts(self, group_name: str) -> Tuple[bool, List[str]]:
        if group_name not in self.groups:
            return False, ["Group not found."]
        g = self.groups[group_name]
        return True, g.get_readable_debts(self.users)

    def settle(self, group_name: str, from_name: str, to_name: str, amount: Decimal) -> Tuple[bool, str]:
        if group_name not in self.groups:
            return False, "Group not found."
        g = self.groups[group_name]
        matches_f = [u for u in self.users.values() if u.name.lower() == from_name.strip().lower()]
        matches_t = [u for u in self.users.values() if u.name.lower() == to_name.strip().lower()]
        if not matches_f or not matches_t:
            return False, "Users not found."
        return g.settle_payment(matches_f[0].id, matches_t[0].id, amount)

    # --- persistence ---
    def to_json(self) -> str:
        obj = {
            'users': [asdict(u) for u in self.users.values()],
            'groups': {}
        }
        for gname, g in self.groups.items():
            grp = {
                'name': g.name,
                'member_ids': g.member_ids,
                'expenses': [],
                'debts': {}
            }
            for e in g.expenses:
                grp['expenses'].append({
                    'id': e.id,
                    'description': e.description,
                    'payer_id': e.payer_id,
                    'total': str(e.total),
                    'shares': {uid: str(amt) for uid, amt in e.shares.items()}
                })
            for cred, debtors in g.debts.items():
                grp['debts'][cred] = {deb: str(amt) for deb, amt in debtors.items()}
            obj['groups'][gname] = grp
        return json.dumps(obj, indent=2)

    def save_to_file(self, path: str) -> Tuple[bool, str]:
        try:
            with open(path, 'w') as f:
                f.write(self.to_json())
            return True, "Saved."
        except Exception as e:
            return False, str(e)

    def load_from_file(self, path: str) -> Tuple[bool, str]:
        try:
            with open(path, 'r') as f:
                data = json.load(f)
            self.users.clear()
            for u in data.get('users', []):
                user = User(name=u['name'], email=u['email'], id=u['id'])
                self.users[user.id] = user
            self.groups.clear()
            for gname, g in data.get('groups', {}).items():
                grp = Group(name=g['name'], member_ids=g['member_ids'])
                # expenses
                for e in g.get('expenses', []):
                    exp = Expense(description=e['description'],
                                  payer_id=e['payer_id'],
                                  total=D(e['total']),
                                  shares={uid: D(v) for uid, v in e['shares'].items()},
                                  id=e['id'])
                    grp.expenses.append(exp)
                # debts
                for cred, debtors in g.get('debts', {}).items():
                    grp.debts[cred] = {deb: D(v) for deb, v in debtors.items()}
                self.groups[gname] = grp
            return True, "Loaded."
        except Exception as e:
            return False, str(e)


# --- CLI handling ---
def prompt_list(s: str) -> List[str]:
    return [x.strip() for x in s.split(',') if x.strip()]

def main():
    ss = SplitSmart()
    print("Welcome to SplitSmart (CLI).")
    while True:
        print("\nSplitSmart Menu")
        print("1. Add User")
        print("2. Create Group")
        print("3. Add Expense")
        print("4. View Debts")
        print("5. Settle Up")
        print("6. Save Data")
        print("7. Load Data")
        print("8. Exit")
        choice = input("Enter choice: ").strip()
        if choice == '1':
            name = input("Enter user name: ").strip()
            email = input("Enter email: ").strip()
            u = ss.add_user(name, email)
            print(f"User added: {u.name} (id: {u.id})")
        elif choice == '2':
            gname = input("Enter group name: ").strip()
            members = prompt_list(input("Add members (comma separated): "))
            ok, msg = ss.create_group(gname, members)
            print(msg)
        elif choice == '3':
            gname = input("Enter group name: ").strip()
            desc = input("Enter expense description: ").strip()
            amt = D(input("Enter total amount: ").strip())
            payer = input("Who paid? ").strip()
            inv = prompt_list(input("Members involved (comma separated): "))
            stype = input("Split type (equal / unequal / percent / shares): ").strip().lower()
            svals = None
            if stype in ('unequal', 'shares'):
                raw = prompt_list(input("Enter exact amounts for each involved (comma separated): "))
                svals = [D(x) for x in raw]
            elif stype in ('percent', 'percentage'):
                raw = prompt_list(input("Enter percentages for each involved (comma separated, sum=100): "))
                svals = [D(x) for x in raw]
            ok, msg = ss.add_expense_to_group(gname, desc, payer, amt, inv, stype, svals)
            print(msg)
            if ok:
                ok2, debts = ss.view_debts(gname)
                for line in debts:
                    print(line)
        elif choice == '4':
            gname = input("Enter group name: ").strip()
            ok, lines = ss.view_debts(gname)
            for l in lines:
                print(l)
        elif choice == '5':
            gname = input("Enter group name: ").strip()
            frm = input("Payer (who pays now): ").strip()
            to = input("Receiver (who should receive): ").strip()
            amt = D(input("Amount: ").strip())
            ok, msg = ss.settle(gname, frm, to, amt)
            print(msg)
            if ok:
                _, lines = ss.view_debts(gname)
                for l in lines:
                    print(l)
        elif choice == '6':
            path = input("Enter filename to save (e.g. data.json): ").strip()
            ok, msg = ss.save_to_file(path)
            print(msg)
        elif choice == '7':
            path = input("Enter filename to load (e.g. data.json): ").strip()
            ok, msg = ss.load_from_file(path)
            print(msg)
        elif choice == '8':
            print("Bye!")
            sys.exit(0)
        else:
            print("Unknown option. Try again.")

# Run CLI only when executed directly
if __name__ == '__main__':
    main()