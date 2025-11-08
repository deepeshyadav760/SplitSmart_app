# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog, font
# from decimal import Decimal

# # Import from splitsmart module
# from splitsmart import SplitSmart, D


# class ModernButton(tk.Button):
#     """Custom styled button"""
#     def __init__(self, parent, **kwargs):
#         super().__init__(parent, **kwargs)
#         self.configure(
#             relief=tk.FLAT,
#             borderwidth=0,
#             padx=20,
#             pady=10,
#             cursor="hand2",
#             font=("Segoe UI", 10, "bold")
#         )
#         self.bind("<Enter>", self.on_enter)
#         self.bind("<Leave>", self.on_leave)
        
#     def on_enter(self, e):
#         self['background'] = self['activebackground']
        
#     def on_leave(self, e):
#         self['background'] = self.default_bg
        

# class SplitSmartApp(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("SplitSmart - Smart Expense Splitter")
#         self.geometry("900x700")
        
#         # Color scheme
#         self.colors = {
#             'primary': '#2E86AB',      # Blue
#             'primary_dark': '#1C5A7A',
#             'secondary': '#06D6A0',    # Teal
#             'accent': '#F77F00',       # Orange
#             'danger': '#EF476F',       # Red
#             'success': '#06D6A0',      # Green
#             'bg': '#F8F9FA',           # Light gray
#             'card': '#FFFFFF',         # White
#             'text': '#2B2D42',         # Dark gray
#             'text_light': '#6C757D'    # Medium gray
#         }
        
#         self.configure(bg=self.colors['bg'])
#         self.ss = SplitSmart()
        
#         # Configure styles
#         self.setup_styles()
        
#         # Create header
#         self.create_header()
        
#         # Create notebook with custom styling
#         self.notebook = ttk.Notebook(self)
#         self.notebook.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
#         self.create_user_tab()
#         self.create_group_tab()
#         self.create_expense_tab()
#         self.create_debt_tab()
#         self.create_settle_tab()
#         self.create_data_tab()
        
#     def setup_styles(self):
#         """Configure ttk styles"""
#         style = ttk.Style()
#         style.theme_use('clam')
        
#         # Notebook style
#         style.configure('TNotebook', background=self.colors['bg'], borderwidth=0)
#         style.configure('TNotebook.Tab', 
#                        background=self.colors['card'],
#                        foreground=self.colors['text'],
#                        padding=[20, 10],
#                        font=('Segoe UI', 10))
#         style.map('TNotebook.Tab',
#                  background=[('selected', self.colors['primary'])],
#                  foreground=[('selected', 'white')])
        
#         # Frame style
#         style.configure('Card.TFrame', background=self.colors['card'], relief=tk.FLAT)
#         style.configure('TFrame', background=self.colors['bg'])
        
#         # Label style
#         style.configure('TLabel', background=self.colors['card'], 
#                        foreground=self.colors['text'],
#                        font=('Segoe UI', 10))
#         style.configure('Header.TLabel', 
#                        font=('Segoe UI', 24, 'bold'),
#                        foreground=self.colors['primary'])
#         style.configure('Subheader.TLabel',
#                        font=('Segoe UI', 12),
#                        foreground=self.colors['text_light'])
        
#     def create_header(self):
#         """Create application header"""
#         header = tk.Frame(self, bg=self.colors['primary'], height=100)
#         header.pack(fill=tk.X, pady=(0, 20))
#         header.pack_propagate(False)
        
#         title = tk.Label(header, text="💰 SplitSmart", 
#                         bg=self.colors['primary'],
#                         fg='white',
#                         font=('Segoe UI', 28, 'bold'))
#         title.pack(pady=10)
        
#         subtitle = tk.Label(header, text="Split expenses smartly with friends and family",
#                           bg=self.colors['primary'],
#                           fg='white',
#                           font=('Segoe UI', 11))
#         subtitle.pack()
        
#     def create_card_frame(self, parent):
#         """Create a card-style frame"""
#         card = tk.Frame(parent, bg=self.colors['card'], relief=tk.FLAT, bd=0)
#         card.configure(highlightbackground=self.colors['text_light'], 
#                       highlightthickness=1)
#         return card
        
#     def create_styled_button(self, parent, text, command, bg_color=None):
#         """Create a styled button"""
#         if bg_color is None:
#             bg_color = self.colors['primary']
            
#         btn = ModernButton(parent, text=text, command=command,
#                           bg=bg_color,
#                           fg='white',
#                           activebackground=self.colors['primary_dark'])
#         btn.default_bg = bg_color
#         return btn
        
#     def create_styled_entry(self, parent, width=30):
#         """Create a styled entry"""
#         entry = tk.Entry(parent, 
#                         font=('Segoe UI', 11),
#                         relief=tk.FLAT,
#                         bg='white',
#                         fg=self.colors['text'],
#                         insertbackground=self.colors['primary'])
#         entry.configure(highlightbackground=self.colors['text_light'],
#                        highlightthickness=1,
#                        highlightcolor=self.colors['primary'])
#         return entry

#     # ---------------- TAB 1: Users -----------------
#     def create_user_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="👤 Users")
        
#         # Create card
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         # Title
#         title = tk.Label(card, text="Add New User", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(20, 10))
        
#         # Input frame
#         input_frame = tk.Frame(card, bg=self.colors['card'])
#         input_frame.pack(pady=10)
        
#         tk.Label(input_frame, text="Name:", 
#                 bg=self.colors['card'],
#                 fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
#         self.user_name = self.create_styled_entry(input_frame, width=30)
#         self.user_name.grid(row=0, column=1, padx=10, pady=10)
        
#         tk.Label(input_frame, text="Email:", 
#                 bg=self.colors['card'],
#                 fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="e")
#         self.user_email = self.create_styled_entry(input_frame, width=30)
#         self.user_email.grid(row=1, column=1, padx=10, pady=10)
        
#         btn = self.create_styled_button(card, "➕ Add User", self.add_user)
#         btn.pack(pady=15)
        
#         # User list
#         list_label = tk.Label(card, text="Registered Users", 
#                              bg=self.colors['card'],
#                              fg=self.colors['text'],
#                              font=('Segoe UI', 14, 'bold'))
#         list_label.pack(pady=(20, 5))
        
#         list_frame = tk.Frame(card, bg=self.colors['card'])
#         list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
#         scrollbar = tk.Scrollbar(list_frame)
#         scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
#         self.user_list = tk.Listbox(list_frame, 
#                                     font=('Segoe UI', 10),
#                                     bg='white',
#                                     fg=self.colors['text'],
#                                     relief=tk.FLAT,
#                                     yscrollcommand=scrollbar.set,
#                                     selectmode=tk.SINGLE)
#         self.user_list.pack(fill=tk.BOTH, expand=True)
#         scrollbar.config(command=self.user_list.yview)

#     def add_user(self):
#         name = self.user_name.get().strip()
#         email = self.user_email.get().strip()
#         if not name or not email:
#             messagebox.showerror("Error", "Name and Email required.")
#             return
#         u = self.ss.add_user(name, email)
#         self.user_list.insert(tk.END, f"👤 {u.name} - {u.email}")
#         self.user_name.delete(0, tk.END)
#         self.user_email.delete(0, tk.END)
#         messagebox.showinfo("Success", f"User '{u.name}' added successfully! ✓")

#     # ---------------- TAB 2: Groups -----------------
#     def create_group_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="👥 Groups")
        
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         title = tk.Label(card, text="Create New Group", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(20, 10))
        
#         input_frame = tk.Frame(card, bg=self.colors['card'])
#         input_frame.pack(pady=10)
        
#         tk.Label(input_frame, text="Group Name:", 
#                 bg=self.colors['card'],
#                 fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
#         self.group_name = self.create_styled_entry(input_frame, width=35)
#         self.group_name.grid(row=0, column=1, padx=10, pady=10)
        
#         tk.Label(input_frame, text="Members:", 
#                 bg=self.colors['card'],
#                 fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="ne")
#         self.group_members = self.create_styled_entry(input_frame, width=35)
#         self.group_members.grid(row=1, column=1, padx=10, pady=10)
        
#         hint = tk.Label(input_frame, text="Comma separated names", 
#                        bg=self.colors['card'],
#                        fg=self.colors['text_light'],
#                        font=('Segoe UI', 9, 'italic'))
#         hint.grid(row=2, column=1, sticky="w", padx=10)
        
#         btn = self.create_styled_button(card, "➕ Create Group", self.create_group)
#         btn.pack(pady=15)
        
#         list_label = tk.Label(card, text="Your Groups", 
#                              bg=self.colors['card'],
#                              fg=self.colors['text'],
#                              font=('Segoe UI', 14, 'bold'))
#         list_label.pack(pady=(20, 5))
        
#         list_frame = tk.Frame(card, bg=self.colors['card'])
#         list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
#         scrollbar = tk.Scrollbar(list_frame)
#         scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
#         self.group_list = tk.Listbox(list_frame,
#                                      font=('Segoe UI', 10),
#                                      bg='white',
#                                      fg=self.colors['text'],
#                                      relief=tk.FLAT,
#                                      yscrollcommand=scrollbar.set)
#         self.group_list.pack(fill=tk.BOTH, expand=True)
#         scrollbar.config(command=self.group_list.yview)

#     def create_group(self):
#         gname = self.group_name.get().strip()
#         members = [x.strip() for x in self.group_members.get().split(",") if x.strip()]
#         ok, msg = self.ss.create_group(gname, members)
#         if ok:
#             self.group_list.insert(tk.END, f"👥 {gname} - {len(members)} members")
#             self.group_name.delete(0, tk.END)
#             self.group_members.delete(0, tk.END)
#             messagebox.showinfo("Success", f"Group '{gname}' created successfully! ✓")
#         else:
#             messagebox.showerror("Error", msg)

#     # ---------------- TAB 3: Expenses -----------------
#     def create_expense_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="💵 Expenses")
        
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         title = tk.Label(card, text="Add New Expense", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(20, 10))
        
#         input_frame = tk.Frame(card, bg=self.colors['card'])
#         input_frame.pack(pady=10)
        
#         row = 0
#         tk.Label(input_frame, text="Group:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_group = self.create_styled_entry(input_frame, width=30)
#         self.exp_group.grid(row=row, column=1, padx=10, pady=8)
        
#         row += 1
#         tk.Label(input_frame, text="Description:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_desc = self.create_styled_entry(input_frame, width=30)
#         self.exp_desc.grid(row=row, column=1, padx=10, pady=8)
        
#         row += 1
#         tk.Label(input_frame, text="Total Amount:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_total = self.create_styled_entry(input_frame, width=30)
#         self.exp_total.grid(row=row, column=1, padx=10, pady=8)
        
#         row += 1
#         tk.Label(input_frame, text="Paid By:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_payer = self.create_styled_entry(input_frame, width=30)
#         self.exp_payer.grid(row=row, column=1, padx=10, pady=8)
        
#         row += 1
#         tk.Label(input_frame, text="Split Between:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_involved = self.create_styled_entry(input_frame, width=30)
#         self.exp_involved.grid(row=row, column=1, padx=10, pady=8)
        
#         row += 1
#         tk.Label(input_frame, text="Split Type:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_type = ttk.Combobox(input_frame, 
#                                     values=["equal", "unequal", "percent"],
#                                     font=('Segoe UI', 10),
#                                     state='readonly',
#                                     width=27)
#         self.exp_type.grid(row=row, column=1, padx=10, pady=8)
#         self.exp_type.current(0)
        
#         row += 1
#         tk.Label(input_frame, text="Split Values:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
#         self.exp_values = self.create_styled_entry(input_frame, width=30)
#         self.exp_values.grid(row=row, column=1, padx=10, pady=8)
        
#         hint = tk.Label(input_frame, text="Only for unequal/percent splits", 
#                        bg=self.colors['card'],
#                        fg=self.colors['text_light'],
#                        font=('Segoe UI', 9, 'italic'))
#         hint.grid(row=row+1, column=1, sticky="w", padx=10)
        
#         btn = self.create_styled_button(card, "➕ Add Expense", self.add_expense, 
#                                        bg_color=self.colors['accent'])
#         btn.pack(pady=15)
        
#         result_label = tk.Label(card, text="Result", 
#                                bg=self.colors['card'],
#                                fg=self.colors['text'],
#                                font=('Segoe UI', 12, 'bold'))
#         result_label.pack(pady=(10, 5))
        
#         self.exp_result = tk.Text(card, height=8, width=70,
#                                  font=('Segoe UI', 10),
#                                  bg='#F8F9FA',
#                                  fg=self.colors['text'],
#                                  relief=tk.FLAT,
#                                  padx=10, pady=10)
#         self.exp_result.pack(padx=20, pady=(0, 20))

#     def add_expense(self):
#         gname = self.exp_group.get().strip()
#         desc = self.exp_desc.get().strip()
#         payer = self.exp_payer.get().strip()
#         try:
#             total = D(self.exp_total.get().strip())
#         except:
#             messagebox.showerror("Error", "Invalid total amount.")
#             return
#         involved = [x.strip() for x in self.exp_involved.get().split(",") if x.strip()]
#         stype = self.exp_type.get().strip().lower()
#         svals = None
#         if stype in ("unequal", "percent"):
#             vals = [x.strip() for x in self.exp_values.get().split(",") if x.strip()]
#             try:
#                 svals = [D(v) for v in vals]
#             except:
#                 messagebox.showerror("Error", "Invalid split values.")
#                 return

#         ok, msg = self.ss.add_expense_to_group(gname, desc, payer, total, involved, stype, svals)
#         self.exp_result.delete(1.0, tk.END)
#         self.exp_result.insert(tk.END, f"✓ {msg}\n\n")
#         if ok:
#             _, lines = self.ss.view_debts(gname)
#             self.exp_result.insert(tk.END, "Current Debts:\n")
#             for line in lines:
#                 self.exp_result.insert(tk.END, f"  • {line}\n")

#     # ---------------- TAB 4: View Debts -----------------
#     def create_debt_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="📊 Debts")
        
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         title = tk.Label(card, text="View Group Debts", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(20, 10))
        
#         input_frame = tk.Frame(card, bg=self.colors['card'])
#         input_frame.pack(pady=10)
        
#         tk.Label(input_frame, text="Group Name:", 
#                 bg=self.colors['card'],
#                 fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10)
#         self.debt_group = self.create_styled_entry(input_frame, width=30)
#         self.debt_group.grid(row=0, column=1, padx=10, pady=10)
        
#         btn = self.create_styled_button(card, "📊 Show Debts", self.show_debts,
#                                        bg_color=self.colors['secondary'])
#         btn.pack(pady=15)
        
#         self.debt_text = tk.Text(card, height=15, width=70,
#                                 font=('Segoe UI', 11),
#                                 bg='#F8F9FA',
#                                 fg=self.colors['text'],
#                                 relief=tk.FLAT,
#                                 padx=15, pady=15)
#         self.debt_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

#     def show_debts(self):
#         gname = self.debt_group.get().strip()
#         ok, lines = self.ss.view_debts(gname)
#         self.debt_text.delete(1.0, tk.END)
#         if ok:
#             self.debt_text.insert(tk.END, f"Debts in '{gname}':\n\n")
#             for l in lines:
#                 self.debt_text.insert(tk.END, f"  💰 {l}\n")
#         else:
#             self.debt_text.insert(tk.END, "\n".join(lines))

#     # ---------------- TAB 5: Settle -----------------
#     def create_settle_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="✅ Settle")
        
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         title = tk.Label(card, text="Settle Payment", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(20, 10))
        
#         input_frame = tk.Frame(card, bg=self.colors['card'])
#         input_frame.pack(pady=10)
        
#         tk.Label(input_frame, text="Group:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
#         self.set_group = self.create_styled_entry(input_frame)
#         self.set_group.grid(row=0, column=1, padx=10, pady=10)
        
#         tk.Label(input_frame, text="From (Payer):", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="e")
#         self.set_from = self.create_styled_entry(input_frame)
#         self.set_from.grid(row=1, column=1, padx=10, pady=10)
        
#         tk.Label(input_frame, text="To (Receiver):", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=2, column=0, padx=10, pady=10, sticky="e")
#         self.set_to = self.create_styled_entry(input_frame)
#         self.set_to.grid(row=2, column=1, padx=10, pady=10)
        
#         tk.Label(input_frame, text="Amount:", 
#                 bg=self.colors['card'], fg=self.colors['text'],
#                 font=('Segoe UI', 11, 'bold')).grid(row=3, column=0, padx=10, pady=10, sticky="e")
#         self.set_amt = self.create_styled_entry(input_frame)
#         self.set_amt.grid(row=3, column=1, padx=10, pady=10)
        
#         btn = self.create_styled_button(card, "✅ Settle Payment", self.settle_payment,
#                                        bg_color=self.colors['success'])
#         btn.pack(pady=15)
        
#         self.settle_result = tk.Text(card, height=10, width=70,
#                                     font=('Segoe UI', 11),
#                                     bg='#F8F9FA',
#                                     fg=self.colors['text'],
#                                     relief=tk.FLAT,
#                                     padx=15, pady=15)
#         self.settle_result.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

#     def settle_payment(self):
#         gname = self.set_group.get().strip()
#         from_n = self.set_from.get().strip()
#         to_n = self.set_to.get().strip()
#         try:
#             amt = D(self.set_amt.get().strip())
#         except:
#             messagebox.showerror("Error", "Invalid amount.")
#             return
#         ok, msg = self.ss.settle(gname, from_n, to_n, amt)
#         self.settle_result.delete(1.0, tk.END)
#         if ok:
#             self.settle_result.insert(tk.END, f"✓ {msg}\n\n")
#             _, lines = self.ss.view_debts(gname)
#             self.settle_result.insert(tk.END, "Updated Debts:\n")
#             for l in lines:
#                 self.settle_result.insert(tk.END, f"  • {l}\n")
#         else:
#             self.settle_result.insert(tk.END, f"✗ {msg}")

#     # ---------------- TAB 6: Save / Load -----------------
#     def create_data_tab(self):
#         frame = tk.Frame(self.notebook, bg=self.colors['bg'])
#         self.notebook.add(frame, text="💾 Data")
        
#         card = self.create_card_frame(frame)
#         card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
#         title = tk.Label(card, text="Data Management", 
#                         bg=self.colors['card'],
#                         fg=self.colors['text'],
#                         font=('Segoe UI', 18, 'bold'))
#         title.pack(pady=(40, 20))
        
#         subtitle = tk.Label(card, 
#                           text="Save your data to continue later or load previous sessions",
#                           bg=self.colors['card'],
#                           fg=self.colors['text_light'],
#                           font=('Segoe UI', 11))
#         subtitle.pack(pady=(0, 30))
        
#         btn_frame = tk.Frame(card, bg=self.colors['card'])
#         btn_frame.pack(pady=20)
        
#         save_btn = self.create_styled_button(btn_frame, "💾 Save Data", self.save_data,
#                                             bg_color=self.colors['primary'])
#         save_btn.pack(side=tk.LEFT, padx=15)
        
#         load_btn = self.create_styled_button(btn_frame, "📂 Load Data", self.load_data,
#                                             bg_color=self.colors['secondary'])
#         load_btn.pack(side=tk.LEFT, padx=15)
        
#         info_text = """
#         💡 Tips:
#         • Save your data regularly to avoid losing information
#         • Saved files are in JSON format
#         • You can share data files with others
#         • Load previous sessions to continue where you left off
#         """
        
#         info = tk.Label(card, text=info_text,
#                        bg=self.colors['card'],
#                        fg=self.colors['text_light'],
#                        font=('Segoe UI', 10),
#                        justify=tk.LEFT)
#         info.pack(pady=30)

#     def save_data(self):
#         path = filedialog.asksaveasfilename(
#             defaultextension=".json", 
#             filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
#             title="Save SplitSmart Data"
#         )
#         if not path: 
#             return
#         ok, msg = self.ss.save_to_file(path)
#         if ok:
#             messagebox.showinfo("Success", f"Data saved successfully! ✓\n\nFile: {path}")
#         else:
#             messagebox.showerror("Error", f"Failed to save data:\n{msg}")

#     def load_data(self):
#         path = filedialog.askopenfilename(
#             filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
#             title="Load SplitSmart Data"
#         )
#         if not path: 
#             return
#         ok, msg = self.ss.load_from_file(path)
#         if ok:
#             messagebox.showinfo("Success", f"Data loaded successfully! ✓\n\nFile: {path}")
#             # Refresh all lists
#             self.refresh_all_lists()
#         else:
#             messagebox.showerror("Error", f"Failed to load data:\n{msg}")
    
#     def refresh_all_lists(self):
#         """Refresh all listboxes after loading data"""
#         # Refresh user list
#         self.user_list.delete(0, tk.END)
#         for user in self.ss.users.values():
#             self.user_list.insert(tk.END, f"👤 {user.name} - {user.email}")
        
#         # Refresh group list
#         self.group_list.delete(0, tk.END)
#         for gname, group in self.ss.groups.items():
#             member_count = len(group.member_ids)
#             self.group_list.insert(tk.END, f"👥 {gname} - {member_count} members")

# if __name__ == "__main__":
#     app = SplitSmartApp()
#     app.mainloop()





import tkinter as tk
from tkinter import ttk, messagebox, filedialog, font
from decimal import Decimal

# Import from splitsmart module
from splitsmart import SplitSmart, D


class ModernButton(tk.Button):
    """Custom styled button"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(
            relief=tk.FLAT,
            borderwidth=0,
            padx=20,
            pady=10,
            cursor="hand2",
            font=("Segoe UI", 10, "bold")
        )
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        
    def on_enter(self, e):
        self['background'] = self['activebackground']
        
    def on_leave(self, e):
        self['background'] = self.default_bg
        

class SplitSmartApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SplitSmart - Smart Expense Splitter")
        self.geometry("900x700")
        
        # Color scheme
        self.colors = {
            'primary': '#2E86AB',      # Blue
            'primary_dark': '#1C5A7A',
            'secondary': '#06D6A0',    # Teal
            'accent': '#F77F00',       # Orange
            'danger': '#EF476F',       # Red
            'success': '#06D6A0',      # Green
            'bg': '#F8F9FA',           # Light gray
            'card': '#FFFFFF',         # White
            'text': '#2B2D42',         # Dark gray
            'text_light': '#6C757D'    # Medium gray
        }
        
        self.configure(bg=self.colors['bg'])
        self.ss = SplitSmart()
        
        # Configure styles
        self.setup_styles()
        
        # Create header
        self.create_header()
        
        # Create notebook with custom styling
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.create_user_tab()
        self.create_group_tab()
        self.create_expense_tab()
        self.create_debt_tab()
        self.create_settle_tab()
        self.create_data_tab()
        
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Notebook style
        style.configure('TNotebook', background=self.colors['bg'], borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background=self.colors['card'],
                       foreground=self.colors['text'],
                       padding=[20, 10],
                       font=('Segoe UI', 10))
        style.map('TNotebook.Tab',
                 background=[('selected', self.colors['primary'])],
                 foreground=[('selected', 'white')])
        
        # Frame style
        style.configure('Card.TFrame', background=self.colors['card'], relief=tk.FLAT)
        style.configure('TFrame', background=self.colors['bg'])
        
        # Label style
        style.configure('TLabel', background=self.colors['card'], 
                       foreground=self.colors['text'],
                       font=('Segoe UI', 10))
        style.configure('Header.TLabel', 
                       font=('Segoe UI', 24, 'bold'),
                       foreground=self.colors['primary'])
        style.configure('Subheader.TLabel',
                       font=('Segoe UI', 12),
                       foreground=self.colors['text_light'])
        
    def create_header(self):
        """Create application header"""
        header = tk.Frame(self, bg=self.colors['primary'], height=100)
        header.pack(fill=tk.X, pady=(0, 20))
        header.pack_propagate(False)
        
        title = tk.Label(header, text="💰 SplitSmart", 
                        bg=self.colors['primary'],
                        fg='white',
                        font=('Segoe UI', 28, 'bold'))
        title.pack(pady=10)
        
        subtitle = tk.Label(header, text="Split expenses smartly with friends and family",
                          bg=self.colors['primary'],
                          fg='white',
                          font=('Segoe UI', 11))
        subtitle.pack()
        
    def create_card_frame(self, parent):
        """Create a card-style frame"""
        card = tk.Frame(parent, bg=self.colors['card'], relief=tk.FLAT, bd=0)
        card.configure(highlightbackground=self.colors['text_light'], 
                      highlightthickness=1)
        return card
        
    def create_styled_button(self, parent, text, command, bg_color=None):
        """Create a styled button"""
        if bg_color is None:
            bg_color = self.colors['primary']
            
        btn = ModernButton(parent, text=text, command=command,
                          bg=bg_color,
                          fg='white',
                          activebackground=self.colors['primary_dark'])
        btn.default_bg = bg_color
        return btn
        
    def create_styled_entry(self, parent, width=30):
        """Create a styled entry"""
        entry = tk.Entry(parent, 
                        font=('Segoe UI', 11),
                        relief=tk.FLAT,
                        bg='white',
                        fg=self.colors['text'],
                        insertbackground=self.colors['primary'])
        entry.configure(highlightbackground=self.colors['text_light'],
                       highlightthickness=1,
                       highlightcolor=self.colors['primary'])
        return entry

    # ---------------- TAB 1: Users -----------------
    def create_user_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="👤 Users")
        
        # Create card
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(card, text="Add New User", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(20, 10))
        
        # Input frame
        input_frame = tk.Frame(card, bg=self.colors['card'])
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Name:", 
                bg=self.colors['card'],
                fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.user_name = self.create_styled_entry(input_frame, width=30)
        self.user_name.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(input_frame, text="Email:", 
                bg=self.colors['card'],
                fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.user_email = self.create_styled_entry(input_frame, width=30)
        self.user_email.grid(row=1, column=1, padx=10, pady=10)
        
        btn = self.create_styled_button(card, "➕ Add User", self.add_user)
        btn.pack(pady=15)
        
        # User list
        list_label = tk.Label(card, text="Registered Users", 
                             bg=self.colors['card'],
                             fg=self.colors['text'],
                             font=('Segoe UI', 14, 'bold'))
        list_label.pack(pady=(20, 5))
        
        list_frame = tk.Frame(card, bg=self.colors['card'])
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.user_list = tk.Listbox(list_frame, 
                                    font=('Segoe UI', 10),
                                    bg='white',
                                    fg=self.colors['text'],
                                    relief=tk.FLAT,
                                    yscrollcommand=scrollbar.set,
                                    selectmode=tk.SINGLE)
        self.user_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.user_list.yview)

    def add_user(self):
        name = self.user_name.get().strip()
        email = self.user_email.get().strip()
        if not name or not email:
            messagebox.showerror("Error", "Name and Email required.")
            return
        u = self.ss.add_user(name, email)
        self.user_list.insert(tk.END, f"👤 {u.name} - {u.email}")
        self.user_name.delete(0, tk.END)
        self.user_email.delete(0, tk.END)
        messagebox.showinfo("Success", f"User '{u.name}' added successfully! ✓")

    # ---------------- TAB 2: Groups -----------------
    def create_group_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="👥 Groups")
        
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(card, text="Create New Group", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(20, 10))
        
        input_frame = tk.Frame(card, bg=self.colors['card'])
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Group Name:", 
                bg=self.colors['card'],
                fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.group_name = self.create_styled_entry(input_frame, width=35)
        self.group_name.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(input_frame, text="Members:", 
                bg=self.colors['card'],
                fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="ne")
        self.group_members = self.create_styled_entry(input_frame, width=35)
        self.group_members.grid(row=1, column=1, padx=10, pady=10)
        
        hint = tk.Label(input_frame, text="Comma separated names", 
                       bg=self.colors['card'],
                       fg=self.colors['text_light'],
                       font=('Segoe UI', 9, 'italic'))
        hint.grid(row=2, column=1, sticky="w", padx=10)
        
        btn = self.create_styled_button(card, "➕ Create Group", self.create_group)
        btn.pack(pady=15)
        
        list_label = tk.Label(card, text="Your Groups", 
                             bg=self.colors['card'],
                             fg=self.colors['text'],
                             font=('Segoe UI', 14, 'bold'))
        list_label.pack(pady=(20, 5))
        
        list_frame = tk.Frame(card, bg=self.colors['card'])
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.group_list = tk.Listbox(list_frame,
                                     font=('Segoe UI', 10),
                                     bg='white',
                                     fg=self.colors['text'],
                                     relief=tk.FLAT,
                                     yscrollcommand=scrollbar.set)
        self.group_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.group_list.yview)

    def create_group(self):
        gname = self.group_name.get().strip()
        members = [x.strip() for x in self.group_members.get().split(",") if x.strip()]
        ok, msg = self.ss.create_group(gname, members)
        if ok:
            self.group_list.insert(tk.END, f"👥 {gname} - {len(members)} members")
            self.group_name.delete(0, tk.END)
            self.group_members.delete(0, tk.END)
            messagebox.showinfo("Success", f"Group '{gname}' created successfully! ✓")
        else:
            messagebox.showerror("Error", msg)

    # ---------------- TAB 3: Expenses -----------------
    def create_expense_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="💵 Expenses")
        
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(card, text="Add New Expense", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(20, 10))
        
        input_frame = tk.Frame(card, bg=self.colors['card'])
        input_frame.pack(pady=10)
        
        row = 0
        tk.Label(input_frame, text="Group:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_group = self.create_styled_entry(input_frame, width=30)
        self.exp_group.grid(row=row, column=1, padx=10, pady=8)
        
        row += 1
        tk.Label(input_frame, text="Description:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_desc = self.create_styled_entry(input_frame, width=30)
        self.exp_desc.grid(row=row, column=1, padx=10, pady=8)
        
        row += 1
        tk.Label(input_frame, text="Total Amount:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_total = self.create_styled_entry(input_frame, width=30)
        self.exp_total.grid(row=row, column=1, padx=10, pady=8)
        
        row += 1
        tk.Label(input_frame, text="Paid By:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_payer = self.create_styled_entry(input_frame, width=30)
        self.exp_payer.grid(row=row, column=1, padx=10, pady=8)
        
        row += 1
        tk.Label(input_frame, text="Split Between:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_involved = self.create_styled_entry(input_frame, width=30)
        self.exp_involved.grid(row=row, column=1, padx=10, pady=8)
        
        row += 1
        tk.Label(input_frame, text="Split Type:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_type = ttk.Combobox(input_frame, 
                                    values=["equal", "unequal", "percent"],
                                    font=('Segoe UI', 10),
                                    state='readonly',
                                    width=27)
        self.exp_type.grid(row=row, column=1, padx=10, pady=8)
        self.exp_type.current(0)
        
        row += 1
        tk.Label(input_frame, text="Split Values:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 10, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky="e")
        self.exp_values = self.create_styled_entry(input_frame, width=30)
        self.exp_values.grid(row=row, column=1, padx=10, pady=8)
        
        hint = tk.Label(input_frame, text="Only for unequal/percent splits", 
                       bg=self.colors['card'],
                       fg=self.colors['text_light'],
                       font=('Segoe UI', 9, 'italic'))
        hint.grid(row=row+1, column=1, sticky="w", padx=10)
        
        btn = self.create_styled_button(card, "➕ Add Expense", self.add_expense, 
                                       bg_color=self.colors['accent'])
        btn.pack(pady=15)
        
        result_label = tk.Label(card, text="Result", 
                               bg=self.colors['card'],
                               fg=self.colors['text'],
                               font=('Segoe UI', 12, 'bold'))
        result_label.pack(pady=(10, 5))
        
        # Frame for text widget with border
        text_frame = tk.Frame(card, bg=self.colors['text_light'], bd=1, relief=tk.SOLID)
        text_frame.pack(padx=20, pady=(0, 20), fill=tk.BOTH, expand=True)
        
        # Scrollbar for result text
        result_scroll = tk.Scrollbar(text_frame)
        result_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.exp_result = tk.Text(text_frame, height=8, width=70,
                                 font=('Segoe UI', 10),
                                 bg='white',
                                 fg=self.colors['text'],
                                 relief=tk.FLAT,
                                 padx=10, pady=10,
                                 wrap=tk.WORD,
                                 yscrollcommand=result_scroll.set)
        self.exp_result.pack(fill=tk.BOTH, expand=True)
        result_scroll.config(command=self.exp_result.yview)

    def add_expense(self):
        gname = self.exp_group.get().strip()
        desc = self.exp_desc.get().strip()
        payer = self.exp_payer.get().strip()
        try:
            total = D(self.exp_total.get().strip())
        except:
            messagebox.showerror("Error", "Invalid total amount.")
            return
        involved = [x.strip() for x in self.exp_involved.get().split(",") if x.strip()]
        stype = self.exp_type.get().strip().lower()
        svals = None
        if stype in ("unequal", "percent"):
            vals = [x.strip() for x in self.exp_values.get().split(",") if x.strip()]
            try:
                svals = [D(v) for v in vals]
            except:
                messagebox.showerror("Error", "Invalid split values.")
                return

        ok, msg = self.ss.add_expense_to_group(gname, desc, payer, total, involved, stype, svals)
        self.exp_result.delete(1.0, tk.END)
        self.exp_result.insert(tk.END, f"✓ {msg}\n\n")
        if ok:
            _, lines = self.ss.view_debts(gname)
            self.exp_result.insert(tk.END, "Current Debts:\n")
            for line in lines:
                self.exp_result.insert(tk.END, f"  • {line}\n")

    # ---------------- TAB 4: View Debts -----------------
    def create_debt_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="📊 Debts")
        
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(card, text="View Group Debts", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(20, 10))
        
        input_frame = tk.Frame(card, bg=self.colors['card'])
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Group Name:", 
                bg=self.colors['card'],
                fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10)
        self.debt_group = self.create_styled_entry(input_frame, width=30)
        self.debt_group.grid(row=0, column=1, padx=10, pady=10)
        
        btn = self.create_styled_button(card, "📊 Show Debts", self.show_debts,
                                       bg_color=self.colors['secondary'])
        btn.pack(pady=15)
        
        self.debt_text = tk.Text(card, height=15, width=70,
                                font=('Segoe UI', 11),
                                bg='#F8F9FA',
                                fg=self.colors['text'],
                                relief=tk.FLAT,
                                padx=15, pady=15)
        self.debt_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

    def show_debts(self):
        gname = self.debt_group.get().strip()
        ok, lines = self.ss.view_debts(gname)
        self.debt_text.delete(1.0, tk.END)
        if ok:
            self.debt_text.insert(tk.END, f"Debts in '{gname}':\n\n")
            for l in lines:
                self.debt_text.insert(tk.END, f"  💰 {l}\n")
        else:
            self.debt_text.insert(tk.END, "\n".join(lines))

    # ---------------- TAB 5: Settle -----------------
    def create_settle_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="✅ Settle")
        
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(card, text="Settle Payment", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(20, 10))
        
        input_frame = tk.Frame(card, bg=self.colors['card'])
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Group:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.set_group = self.create_styled_entry(input_frame)
        self.set_group.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(input_frame, text="From (Payer):", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.set_from = self.create_styled_entry(input_frame)
        self.set_from.grid(row=1, column=1, padx=10, pady=10)
        
        tk.Label(input_frame, text="To (Receiver):", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.set_to = self.create_styled_entry(input_frame)
        self.set_to.grid(row=2, column=1, padx=10, pady=10)
        
        tk.Label(input_frame, text="Amount:", 
                bg=self.colors['card'], fg=self.colors['text'],
                font=('Segoe UI', 11, 'bold')).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.set_amt = self.create_styled_entry(input_frame)
        self.set_amt.grid(row=3, column=1, padx=10, pady=10)
        
        btn = self.create_styled_button(card, "✅ Settle Payment", self.settle_payment,
                                       bg_color=self.colors['success'])
        btn.pack(pady=15)
        
        self.settle_result = tk.Text(card, height=10, width=70,
                                    font=('Segoe UI', 11),
                                    bg='#F8F9FA',
                                    fg=self.colors['text'],
                                    relief=tk.FLAT,
                                    padx=15, pady=15)
        self.settle_result.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

    def settle_payment(self):
        gname = self.set_group.get().strip()
        from_n = self.set_from.get().strip()
        to_n = self.set_to.get().strip()
        try:
            amt = D(self.set_amt.get().strip())
        except:
            messagebox.showerror("Error", "Invalid amount.")
            return
        ok, msg = self.ss.settle(gname, from_n, to_n, amt)
        self.settle_result.delete(1.0, tk.END)
        if ok:
            self.settle_result.insert(tk.END, f"✓ {msg}\n\n")
            _, lines = self.ss.view_debts(gname)
            self.settle_result.insert(tk.END, "Updated Debts:\n")
            for l in lines:
                self.settle_result.insert(tk.END, f"  • {l}\n")
        else:
            self.settle_result.insert(tk.END, f"✗ {msg}")

    # ---------------- TAB 6: Save / Load -----------------
    def create_data_tab(self):
        frame = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(frame, text="💾 Data")
        
        card = self.create_card_frame(frame)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(card, text="Data Management", 
                        bg=self.colors['card'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 18, 'bold'))
        title.pack(pady=(40, 20))
        
        subtitle = tk.Label(card, 
                          text="Save your data to continue later or load previous sessions",
                          bg=self.colors['card'],
                          fg=self.colors['text_light'],
                          font=('Segoe UI', 11))
        subtitle.pack(pady=(0, 30))
        
        btn_frame = tk.Frame(card, bg=self.colors['card'])
        btn_frame.pack(pady=20)
        
        save_btn = self.create_styled_button(btn_frame, "💾 Save Data", self.save_data,
                                            bg_color=self.colors['primary'])
        save_btn.pack(side=tk.LEFT, padx=15)
        
        load_btn = self.create_styled_button(btn_frame, "📂 Load Data", self.load_data,
                                            bg_color=self.colors['secondary'])
        load_btn.pack(side=tk.LEFT, padx=15)
        
        info_text = """
        💡 Tips:
        • Save your data regularly to avoid losing information
        • Saved files are in JSON format
        • You can share data files with others
        • Load previous sessions to continue where you left off
        """
        
        info = tk.Label(card, text=info_text,
                       bg=self.colors['card'],
                       fg=self.colors['text_light'],
                       font=('Segoe UI', 10),
                       justify=tk.LEFT)
        info.pack(pady=30)

    def save_data(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".json", 
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Save SplitSmart Data"
        )
        if not path: 
            return
        ok, msg = self.ss.save_to_file(path)
        if ok:
            messagebox.showinfo("Success", f"Data saved successfully! ✓\n\nFile: {path}")
        else:
            messagebox.showerror("Error", f"Failed to save data:\n{msg}")

    def load_data(self):
        path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Load SplitSmart Data"
        )
        if not path: 
            return
        ok, msg = self.ss.load_from_file(path)
        if ok:
            messagebox.showinfo("Success", f"Data loaded successfully! ✓\n\nFile: {path}")
            # Refresh all lists
            self.refresh_all_lists()
        else:
            messagebox.showerror("Error", f"Failed to load data:\n{msg}")
    
    def refresh_all_lists(self):
        """Refresh all listboxes after loading data"""
        # Refresh user list
        self.user_list.delete(0, tk.END)
        for user in self.ss.users.values():
            self.user_list.insert(tk.END, f"👤 {user.name} - {user.email}")
        
        # Refresh group list
        self.group_list.delete(0, tk.END)
        for gname, group in self.ss.groups.items():
            member_count = len(group.member_ids)
            self.group_list.insert(tk.END, f"👥 {gname} - {member_count} members")


if __name__ == "__main__":
    app = SplitSmartApp()
    app.mainloop()