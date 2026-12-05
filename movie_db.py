import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
import uuid

# ==========================================
# MYSQL DATABASE CONFIGURATION
# ==========================================
DB_CONFIG = {
    "host": "localhost",
    "user": "root",          # Replace with your MySQL username
    "password": "jivi@2007",  # Replace with your MySQL password
    "database": "movie_booking_db"
}

# ==========================================
# MODERN CINEMA THEME PALETTE
# ==========================================
COLORS = {
    "bg": "#0F172A",          # Deep Midnight Slate
    "card": "#1E293B",        # Elevated Card Slate
    "card_light": "#334155",  # Hover / Secondary Surface
    "primary": "#E11D48",     # Cinema Crimson
    "primary_hover": "#BE123C",
    "accent": "#F59E0B",      # Gold / Amber
    "success": "#10B981",     # Emerald Green
    "booked": "#475569",      # Muted Slate
    "text": "#F8FAFC",        # Crisp White
    "text_muted": "#94A3B8",  # Muted Gray
    "border": "#334155"
}


def get_db_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        messagebox.showerror("Database Error", f"Failed to connect to MySQL:\n{e}")
        return None


class MovieBookingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CINEPASS — Online Movie Ticket Booking")
        self.root.geometry("960x660")
        self.root.configure(bg=COLORS["bg"])
        self.root.resizable(False, False)

        self.current_user = None
        self.selected_show = None
        self.selected_seats = {}
        self.seat_buttons = {}

        self.setup_styles()
        self.show_login_screen()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Treeview styling
        style.configure(
            "Cinema.Treeview",
            background=COLORS["card"],
            foreground=COLORS["text"],
            fieldbackground=COLORS["card"],
            rowheight=36,
            borderwidth=0,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Cinema.Treeview.Heading",
            background="#020617",
            foreground=COLORS["accent"],
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padding=(8, 8)
        )
        style.map(
            "Cinema.Treeview",
            background=[("selected", COLORS["primary"])],
            foreground=[("selected", "white")]
        )

        # Combobox styling
        style.configure(
            "Cinema.TCombobox",
            fieldbackground=COLORS["card_light"],
            background=COLORS["card_light"],
            foreground=COLORS["text"],
            arrowcolor="white",
            borderwidth=0
        )

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_button(self, parent, text, command, bg=COLORS["primary"], fg="white", width=16, pady=8, font_size=10):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=COLORS["primary_hover"] if bg == COLORS["primary"] else COLORS["card_light"],
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=width,
            pady=pady,
            font=("Segoe UI", font_size, "bold")
        )
        return btn

    # ==========================================
    # 1. LOGIN & REGISTRATION SCREENS
    # ==========================================
    def show_login_screen(self):
        self.clear_window()

        wrapper = tk.Frame(self.root, bg=COLORS["bg"])
        wrapper.pack(expand=True)

        # Brand Banner
        tk.Label(
            wrapper, text="🎬 CINEPASS", bg=COLORS["bg"], fg=COLORS["primary"],
            font=("Segoe UI", 26, "bold")
        ).pack(pady=(0, 4))
        tk.Label(
            wrapper, text="Book seats in seconds. Experience cinema seamlessly.",
            bg=COLORS["bg"], fg=COLORS["text_muted"], font=("Segoe UI", 10)
        ).pack(pady=(0, 22))

        # Login Card
        card = tk.Frame(wrapper, bg=COLORS["card"], padx=36, pady=30, highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack()

        tk.Label(card, text="Sign In to Your Account", bg=COLORS["card"], fg=COLORS["text"],
                 font=("Segoe UI", 14, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 18))

        tk.Label(card, text="EMAIL ADDRESS", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 4))
        self.email_entry = tk.Entry(
            card, width=34, bg=COLORS["card_light"], fg=COLORS["text"], insertbackground="white",
            relief="flat", font=("Segoe UI", 11)
        )
        self.email_entry.grid(row=2, column=0, columnspan=2, ipady=7, pady=(0, 14))
        self.email_entry.insert(0, "jivitesh@example.com")

        tk.Label(card, text="PASSWORD", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).grid(row=3, column=0, columnspan=2, sticky="w", pady=(0, 4))
        self.pass_entry = tk.Entry(
            card, width=34, show="•", bg=COLORS["card_light"], fg=COLORS["text"], insertbackground="white",
            relief="flat", font=("Segoe UI", 11)
        )
        self.pass_entry.grid(row=4, column=0, columnspan=2, ipady=7, pady=(0, 20))
        self.pass_entry.insert(0, "pass123")

        self.make_button(card, "SIGN IN", self.login_user, width=30, pady=9).grid(row=5, column=0, columnspan=2, pady=(0, 12))

        footer = tk.Frame(card, bg=COLORS["card"])
        footer.grid(row=6, column=0, columnspan=2)
        tk.Label(footer, text="New to CinePass?", bg=COLORS["card"], fg=COLORS["text_muted"], font=("Segoe UI", 9)).pack(side="left")
        reg_link = tk.Button(
            footer, text="Create Account", bg=COLORS["card"], fg=COLORS["accent"],
            activebackground=COLORS["card"], activeforeground=COLORS["accent"],
            relief="flat", cursor="hand2", font=("Segoe UI", 9, "bold"), command=self.show_register_screen
        )
        reg_link.pack(side="left", padx=4)

    def show_register_screen(self):
        self.clear_window()

        wrapper = tk.Frame(self.root, bg=COLORS["bg"])
        wrapper.pack(expand=True)

        tk.Label(wrapper, text="🎬 CINEPASS", bg=COLORS["bg"], fg=COLORS["primary"],
                 font=("Segoe UI", 22, "bold")).pack(pady=(0, 14))

        card = tk.Frame(wrapper, bg=COLORS["card"], padx=36, pady=26, highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack()

        tk.Label(card, text="Create New Account", bg=COLORS["card"], fg=COLORS["text"],
                 font=("Segoe UI", 14, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        fields = [("FULL NAME", "name"), ("EMAIL ADDRESS", "email"), ("PHONE NUMBER", "phone"), ("PASSWORD", "password")]
        self.reg_entries = {}
        row_num = 1
        for label_text, key in fields:
            tk.Label(card, text=label_text, bg=COLORS["card"], fg=COLORS["text_muted"],
                     font=("Segoe UI", 8, "bold")).grid(row=row_num, column=0, columnspan=2, sticky="w", pady=(4, 2))
            row_num += 1
            entry = tk.Entry(
                card, width=34, bg=COLORS["card_light"], fg=COLORS["text"], insertbackground="white",
                relief="flat", font=("Segoe UI", 10), show="•" if key == "password" else ""
            )
            entry.grid(row=row_num, column=0, columnspan=2, ipady=6, pady=(0, 8))
            self.reg_entries[key] = entry
            row_num += 1

        self.make_button(card, "REGISTER", self.register_user, width=30, pady=8).grid(row=row_num, column=0, columnspan=2, pady=(10, 8))
        row_num += 1
        self.make_button(card, "← BACK TO LOGIN", self.show_login_screen, bg=COLORS["card_light"], width=30, pady=6, font_size=9).grid(row=row_num, column=0, columnspan=2)

    def login_user(self):
        email = self.email_entry.get().strip()
        password = self.pass_entry.get().strip()
        conn = get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM Users WHERE email = %s AND password = %s", (email, password))
            user = cursor.fetchone()
            if user:
                self.current_user = user
                self.show_dashboard()
            else:
                messagebox.showwarning("Login Failed", "Invalid email or password.")
        finally:
            conn.close()

    def register_user(self):
        data = {k: v.get().strip() for k, v in self.reg_entries.items()}
        if not all(data.values()):
            messagebox.showwarning("Missing Fields", "Please fill in all fields.")
            return

        conn = get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Users (name, email, phone, password) VALUES (%s, %s, %s, %s)",
                (data["name"], data["email"], data["phone"], data["password"])
            )
            conn.commit()
            messagebox.showinfo("Account Created", "Registration successful! Please sign in.")
            self.show_login_screen()
        except Error as e:
            messagebox.showerror("Registration Error", f"Could not register user:\n{e}")
        finally:
            conn.close()

    # ==========================================
    # 2. TOP NAVIGATION BAR & SHOW DASHBOARD
    # ==========================================
    def build_navbar(self):
        nav = tk.Frame(self.root, bg="#020617", height=58, padx=24)
        nav.pack(fill="x")
        nav.pack_propagate(False)

        tk.Label(nav, text="🎬 CINEPASS", bg="#020617", fg=COLORS["primary"],
                 font=("Segoe UI", 15, "bold")).pack(side="left")

        right_box = tk.Frame(nav, bg="#020617")
        right_box.pack(side="right")

        tk.Label(right_box, text=f"👤 {self.current_user['name']}", bg="#020617", fg=COLORS["text"],
                 font=("Segoe UI", 10, "bold")).pack(side="left", padx=(0, 14))

        self.make_button(right_box, "My Bookings", self.show_my_bookings, bg=COLORS["card_light"], width=12, pady=4, font_size=9).pack(side="left", padx=4)
        self.make_button(right_box, "Logout", self.show_login_screen, bg=COLORS["primary"], width=8, pady=4, font_size=9).pack(side="left", padx=(4, 0))

    def show_dashboard(self):
        self.clear_window()
        self.build_navbar()

        body = tk.Frame(self.root, bg=COLORS["bg"], padx=28, pady=20)
        body.pack(fill="both", expand=True)

        # Header Row
        top_row = tk.Frame(body, bg=COLORS["bg"])
        top_row.pack(fill="x", pady=(0, 14))

        tk.Label(top_row, text="Now Showing", bg=COLORS["bg"], fg=COLORS["text"],
                 font=("Segoe UI", 18, "bold")).pack(side="left")
        tk.Label(top_row, text="Select a showtime below to choose your seats", bg=COLORS["bg"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 10)).pack(side="left", padx=14, pady=(6, 0))

        # Table Container Card
        table_card = tk.Frame(body, bg=COLORS["card"], padx=2, pady=2)
        table_card.pack(fill="both", expand=True)

        columns = ("show_id", "title", "genre", "language", "theater", "city", "date", "time", "price")
        self.shows_tree = ttk.Treeview(table_card, columns=columns, show="headings", style="Cinema.Treeview", height=11)

        headings = {
            "show_id": ("ID", 45),
            "title": ("Movie Title", 175),
            "genre": ("Genre", 110),
            "language": ("Language", 85),
            "theater": ("Theater", 120),
            "city": ("City", 95),
            "date": ("Show Date", 95),
            "time": ("Time", 80),
            "price": ("Price (₹)", 85),
        }
        for col, (text, width) in headings.items():
            self.shows_tree.heading(col, text=text)
            self.shows_tree.column(col, width=width, anchor="center")

        self.shows_tree.pack(fill="both", expand=True)
        self.load_shows()

        # Bottom CTA Bar
        cta_bar = tk.Frame(body, bg=COLORS["bg"], pady=16)
        cta_bar.pack(fill="x")
        self.make_button(cta_bar, "PROCEED TO SEAT SELECTION →", self.proceed_to_seats, width=28, pady=10, font_size=11).pack(side="right")

    def load_shows(self):
        conn = get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT s.show_id, m.title, m.genre, m.duration, m.language,
                       t.name AS theater_name, t.city,
                       s.show_date, s.start_time, s.ticket_price, s.theater_id
                FROM Shows s
                JOIN Movies m ON s.movie_id = m.movie_id
                JOIN Theaters t ON s.theater_id = t.theater_id
                ORDER BY s.show_date, s.start_time
            """
            cursor.execute(query)
            self.shows_data = {}
            for row in cursor.fetchall():
                self.shows_data[row["show_id"]] = row
                self.shows_tree.insert("", "end", values=(
                    row["show_id"], row["title"], row["genre"], row["language"],
                    row["theater_name"], row["city"], str(row["show_date"]),
                    str(row["start_time"])[:5], f"₹{row['ticket_price']:.2f}"
                ))
        finally:
            conn.close()

    def proceed_to_seats(self):
        selected = self.shows_tree.focus()
        if not selected:
            messagebox.showwarning("No Show Selected", "Please click on a movie show row first.")
            return
        show_id = self.shows_tree.item(selected)["values"][0]
        self.selected_show = self.shows_data[show_id]
        self.show_seat_selection()

    # ==========================================
    # 3. MY BOOKINGS HISTORY VIEW
    # ==========================================
    def show_my_bookings(self):
        self.clear_window()
        self.build_navbar()

        body = tk.Frame(self.root, bg=COLORS["bg"], padx=28, pady=20)
        body.pack(fill="both", expand=True)

        top = tk.Frame(body, bg=COLORS["bg"])
        top.pack(fill="x", pady=(0, 14))
        tk.Label(top, text="My Booking History", bg=COLORS["bg"], fg=COLORS["text"],
                 font=("Segoe UI", 18, "bold")).pack(side="left")
        self.make_button(top, "← Back to Movies", self.show_dashboard, bg=COLORS["card_light"], width=16, pady=6, font_size=9).pack(side="right")

        cols = ("booking_id", "movie", "theater", "date", "seats", "amount", "txn", "mode")
        tree = ttk.Treeview(body, columns=cols, show="headings", style="Cinema.Treeview", height=12)

        headers = {
            "booking_id": ("Booking #", 80),
            "movie": ("Movie", 160),
            "theater": ("Theater", 130),
            "date": ("Show Date", 95),
            "seats": ("Seats", 110),
            "amount": ("Paid", 85),
            "txn": ("Transaction Ref", 130),
            "mode": ("Mode", 95)
        }
        for c, (txt, w) in headers.items():
            tree.heading(c, text=txt)
            tree.column(c, width=w, anchor="center")
        tree.pack(fill="both", expand=True)

        conn = get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT b.booking_id, m.title, t.name AS theater, s.show_date,
                       GROUP_CONCAT(CONCAT(st.`row_number`, st.seat_number) ORDER BY st.`row_number`, st.seat_number SEPARATOR ', ') AS seat_list,
                       b.total_amount, p.transaction_ref, p.payment_mode
                FROM Bookings b
                JOIN Shows s ON b.show_id = s.show_id
                JOIN Movies m ON s.movie_id = m.movie_id
                JOIN Theaters t ON s.theater_id = t.theater_id
                JOIN Booking_Seats bs ON b.booking_id = bs.booking_id
                JOIN Seats st ON bs.seat_id = st.seat_id
                LEFT JOIN Payments p ON b.booking_id = p.booking_id
                WHERE b.user_id = %s
                GROUP BY b.booking_id, m.title, t.name, s.show_date, b.total_amount, p.transaction_ref, p.payment_mode
                ORDER BY b.booking_id DESC
            """, (self.current_user["user_id"],))
            for r in cursor.fetchall():
                tree.insert("", "end", values=(
                    f"#{r['booking_id']}", r["title"], r["theater"], str(r["show_date"]),
                    r["seat_list"], f"₹{r['total_amount']:.2f}", r["transaction_ref"], r["payment_mode"]
                ))
        finally:
            conn.close()

    # ==========================================
    # 4. INTERACTIVE CINEMA SEAT MAP & SUMMARY
    # ==========================================
    def show_seat_selection(self):
        self.clear_window()
        self.build_navbar()
        self.selected_seats = {}
        self.seat_buttons = {}

        show = self.selected_show
        main = tk.Frame(self.root, bg=COLORS["bg"], padx=28, pady=18)
        main.pack(fill="both", expand=True)

        # Left Panel: Auditorium Screen + Seat Grid
        left_panel = tk.Frame(main, bg=COLORS["card"], padx=24, pady=20, highlightbackground=COLORS["border"], highlightthickness=1)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 16))

        tk.Label(left_panel, text=show["title"], bg=COLORS["card"], fg=COLORS["text"],
                 font=("Segoe UI", 16, "bold")).pack(anchor="w")
        tk.Label(
            left_panel,
            text=f"{show['theater_name']} • {show['city']}  |  {show['show_date']} at {str(show['start_time'])[:5]}",
            bg=COLORS["card"], fg=COLORS["text_muted"], font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(2, 16))

        # Glowing Screen Bar
        screen_bar = tk.Frame(left_panel, bg="#38BDF8", height=6)
        screen_bar.pack(fill="x", padx=30)
        tk.Label(left_panel, text="ALL EYES THIS WAY — SCREEN", bg=COLORS["card"], fg="#38BDF8",
                 font=("Segoe UI", 8, "bold")).pack(pady=(4, 20))

        # Seat Grid
        seat_grid = tk.Frame(left_panel, bg=COLORS["card"])
        seat_grid.pack(expand=True)

        conn = get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM Seats WHERE theater_id = %s ORDER BY `row_number`, seat_number",
                (show["theater_id"],)
            )
            all_seats = cursor.fetchall()
            cursor.execute("SELECT seat_id FROM Booking_Seats WHERE show_id = %s", (show["show_id"],))
            booked_ids = {r["seat_id"] for r in cursor.fetchall()}
        finally:
            conn.close()

        rows = {}
        for seat in all_seats:
            rows.setdefault(seat["row_number"], []).append(seat)

        for r_idx, (row_label, seats) in enumerate(rows.items()):
            tk.Label(seat_grid, text=row_label, bg=COLORS["card"], fg=COLORS["accent"],
                     font=("Segoe UI", 11, "bold"), width=3).grid(row=r_idx, column=0, padx=(0, 12))
            for c_idx, seat in enumerate(seats, start=1):
                sid = seat["seat_id"]
                is_booked = sid in booked_ids
                tag = "REC" if seat["seat_type"] == "Recliner" else "STD"
                btn = tk.Button(
                    seat_grid,
                    text=f"{seat['row_number']}{seat['seat_number']}\n{tag}",
                    width=8,
                    height=2,
                    bg=COLORS["booked"] if is_booked else COLORS["success"],
                    fg="white",
                    disabledforeground="#94A3B8",
                    relief="flat",
                    cursor="arrow" if is_booked else "hand2",
                    font=("Segoe UI", 9, "bold"),
                    state="disabled" if is_booked else "normal",
                    command=lambda s=seat: self.toggle_seat(s)
                )
                btn.grid(row=r_idx, column=c_idx, padx=8, pady=8)
                self.seat_buttons[sid] = btn

        # Legend
        legend = tk.Frame(left_panel, bg=COLORS["card"], pady=14)
        legend.pack(side="bottom")
        for color, label in [(COLORS["success"], "Available"), (COLORS["accent"], "Selected"), (COLORS["booked"], "Sold Out")]:
            box = tk.Frame(legend, bg=color, width=14, height=14)
            box.pack(side="left", padx=(12, 5))
            tk.Label(legend, text=label, bg=COLORS["card"], fg=COLORS["text_muted"], font=("Segoe UI", 9)).pack(side="left")

        # Right Panel: Checkout Summary Card
        right_panel = tk.Frame(main, bg=COLORS["card"], width=300, padx=22, pady=20, highlightbackground=COLORS["border"], highlightthickness=1)
        right_panel.pack(side="right", fill="y")
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="BOOKING SUMMARY", bg=COLORS["card"], fg=COLORS["accent"],
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 14))

        tk.Label(right_panel, text="SELECTED SEATS", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        self.seats_display = tk.Label(right_panel, text="None selected", bg=COLORS["card"], fg=COLORS["text"],
                                      font=("Segoe UI", 11, "bold"), wraplength=250, justify="left")
        self.seats_display.pack(anchor="w", pady=(2, 14))

        tk.Label(right_panel, text="TICKET PRICE", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(right_panel, text=f"₹{show['ticket_price']:.2f} × 0", bg=COLORS["card"], fg=COLORS["text"],
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(2, 14))
        self.count_label = right_panel.winfo_children()[-1]

        tk.Frame(right_panel, bg=COLORS["border"], height=1).pack(fill="x", pady=8)

        tk.Label(right_panel, text="TOTAL PAYABLE", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(6, 0))
        self.total_display = tk.Label(right_panel, text="₹0.00", bg=COLORS["card"], fg=COLORS["success"],
                                      font=("Segoe UI", 20, "bold"))
        self.total_display.pack(anchor="w", pady=(2, 16))

        tk.Label(right_panel, text="PAYMENT METHOD", bg=COLORS["card"], fg=COLORS["text_muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 6))
        self.payment_mode = ttk.Combobox(
            right_panel,
            values=["UPI", "Credit Card", "Debit Card", "Net Banking"],
            state="readonly",
            style="Cinema.TCombobox",
            font=("Segoe UI", 10)
        )
        self.payment_mode.current(0)
        self.payment_mode.pack(fill="x", pady=(0, 22))

        self.make_button(right_panel, "CONFIRM & PAY", self.confirm_booking, width=24, pady=10, font_size=10).pack(fill="x", pady=(0, 8))
        self.make_button(right_panel, "← CHANGE SHOW", self.show_dashboard, bg=COLORS["card_light"], width=24, pady=7, font_size=9).pack(fill="x")

    def toggle_seat(self, seat):
        sid = seat["seat_id"]
        if sid in self.selected_seats:
            del self.selected_seats[sid]
            self.seat_buttons[sid].config(bg=COLORS["success"])
        else:
            self.selected_seats[sid] = f"{seat['row_number']}{seat['seat_number']}"
            self.seat_buttons[sid].config(bg=COLORS["accent"])

        count = len(self.selected_seats)
        price = float(self.selected_show["ticket_price"])
        total = count * price
        seat_names = ", ".join(self.selected_seats.values()) if count else "None selected"

        self.seats_display.config(text=seat_names)
        self.count_label.config(text=f"₹{price:.2f} × {count} seat(s)")
        self.total_display.config(text=f"₹{total:.2f}")

    def confirm_booking(self):
        if not self.selected_seats:
            messagebox.showwarning("Select Seats", "Please select at least one green seat before paying.")
            return

        conn = get_db_connection()
        if not conn:
            return

        total_seats = len(self.selected_seats)
        total_amount = total_seats * float(self.selected_show["ticket_price"])
        txn_ref = f"TXN{uuid.uuid4().hex[:10].upper()}"
        mode = self.payment_mode.get()
        booked_seat_str = ", ".join(self.selected_seats.values())

        try:
            cursor = conn.cursor()
            conn.start_transaction()

            cursor.execute(
                "INSERT INTO Bookings (user_id, show_id, total_seats, total_amount) VALUES (%s, %s, %s, %s)",
                (self.current_user["user_id"], self.selected_show["show_id"], total_seats, total_amount)
            )
            booking_id = cursor.lastrowid

            for sid in self.selected_seats:
                cursor.execute(
                    "INSERT INTO Booking_Seats (booking_id, show_id, seat_id) VALUES (%s, %s, %s)",
                    (booking_id, self.selected_show["show_id"], sid)
                )

            cursor.execute(
                "INSERT INTO Payments (booking_id, transaction_ref, payment_status, payment_mode) VALUES (%s, %s, 'Completed', %s)",
                (booking_id, txn_ref, mode)
            )

            conn.commit()
            self.show_digital_ticket(booking_id, txn_ref, booked_seat_str, total_amount, mode)

        except Error as e:
            conn.rollback()
            messagebox.showerror("Booking Failed", f"Transaction rolled back:\n{e}")
        finally:
            conn.close()

    # ==========================================
    # 5. DIGITAL TICKET POP-UP WINDOW
    # ==========================================
    def show_digital_ticket(self, booking_id, txn_ref, seats_str, total_amount, mode):
        ticket_win = tk.Toplevel(self.root)
        ticket_win.title("E-Ticket Confirmed")
        ticket_win.geometry("400x480")
        ticket_win.configure(bg=COLORS["bg"])
        ticket_win.resizable(False, False)
        ticket_win.grab_set()

        card = tk.Frame(ticket_win, bg=COLORS["card"], padx=24, pady=20, highlightbackground=COLORS["accent"], highlightthickness=2)
        card.pack(fill="both", expand=True, padx=18, pady=18)

        tk.Label(card, text="✅ BOOKING CONFIRMED", bg=COLORS["card"], fg=COLORS["success"],
                 font=("Segoe UI", 12, "bold")).pack()
        tk.Label(card, text=self.selected_show["title"], bg=COLORS["card"], fg=COLORS["text"],
                 font=("Segoe UI", 16, "bold")).pack(pady=(8, 2))
        tk.Label(card, text=f"{self.selected_show['theater_name']} • {self.selected_show['city']}",
                 bg=COLORS["card"], fg=COLORS["text_muted"], font=("Segoe UI", 10)).pack()

        tk.Label(card, text="- - - - - - - - - - - - - - - - - - - - - - - -", bg=COLORS["card"],
                 fg=COLORS["border"], font=("Consolas", 11)).pack(pady=10)

        details = [
            ("Booking ID", f"#{booking_id}"),
            ("Transaction Ref", txn_ref),
            ("Guest Name", self.current_user["name"]),
            ("Date & Time", f"{self.selected_show['show_date']} | {str(self.selected_show['start_time'])[:5]}"),
            ("Seats", seats_str),
            ("Amount Paid", f"₹{total_amount:.2f} ({mode})")
        ]
        for k, v in details:
            row = tk.Frame(card, bg=COLORS["card"])
            row.pack(fill="x", pady=4)
            tk.Label(row, text=k, bg=COLORS["card"], fg=COLORS["text_muted"], font=("Segoe UI", 9)).pack(side="left")
            tk.Label(row, text=v, bg=COLORS["card"], fg=COLORS["text"], font=("Segoe UI", 9, "bold")).pack(side="right")

        tk.Label(card, text="- - - - - - - - - - - - - - - - - - - - - - - -", bg=COLORS["card"],
                 fg=COLORS["border"], font=("Consolas", 11)).pack(pady=10)

        def close_and_refresh():
            ticket_win.destroy()
            self.show_dashboard()

        self.make_button(card, "DONE", close_and_refresh, width=22, pady=8).pack(pady=(6, 0))


if __name__ == "__main__":
    root = tk.Tk()
    app = MovieBookingApp(root)
    root.mainloop()