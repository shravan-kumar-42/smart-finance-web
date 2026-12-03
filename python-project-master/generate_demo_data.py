import json
import random
from datetime import datetime, timedelta

def generate_1000_demo_dataset():
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2026, 8, 7) # Up to today
    
    categories_data = {
        "Housing & Rent": [
            ("Monthly Apartment Rent Payment (Net Banking)", 18500.0, 18500.0, "monthly_fixed_1")
        ],
        "Utilities & Bills": [
            ("BESCOM Electricity Bill", 1800.0, 2800.0, "monthly_fixed_5"),
            ("Airtel Fiber Broadband Bill", 1199.0, 1199.0, "monthly_fixed_7"),
            ("Indane Gas Cylinder Refill", 950.0, 1150.0, "random"),
            ("Water Supply & Maintenance Bill", 650.0, 950.0, "random")
        ],
        "Food & Dining": [
            ("Swiggy Lunch Order", 180.0, 480.0, "random"),
            ("Zomato Dinner Delivery", 250.0, 750.0, "random"),
            ("Big Bazaar Weekly Groceries", 1200.0, 3200.0, "random"),
            ("D-Mart Monthly Stockup", 2800.0, 5200.0, "random"),
            ("Starbucks Coffee & Muffin", 350.0, 780.0, "random"),
            ("Weekend Family Dinner at BBQ Nation", 1800.0, 3600.0, "random"),
            ("Reliance Fresh Fruits & Veggies", 220.0, 750.0, "random"),
            ("Local Bakery & Snacks", 120.0, 350.0, "random")
        ],
        "Transportation": [
            ("Uber Auto to Office", 90.0, 240.0, "random"),
            ("Uber Cab Return Ride", 180.0, 450.0, "random"),
            ("Indian Oil Petrol Refill", 1500.0, 2800.0, "random"),
            ("Shell Super Petrol Station", 1400.0, 2500.0, "random"),
            ("Namma Metro Pass Recharge", 200.0, 600.0, "random"),
            ("Fastag Highway Toll Payment", 150.0, 450.0, "random")
        ],
        "Shopping & Apparel": [
            ("Myntra Fashion Order", 899.0, 3999.0, "random"),
            ("Amazon India Shopping", 450.0, 3200.0, "random"),
            ("Zara Clothing & Accessories", 1990.0, 5990.0, "random"),
            ("Decathlon Fitness Wear", 799.0, 2899.0, "random"),
            ("Diwali Festive Shopping", 4500.0, 12500.0, "diwali")
        ],
        "Electronics & Gadgets": [
            ("Sony WH-1000XM5 Headphones", 18999.0, 18999.0, "spike"),
            ("Apple iPad Air & Pencil", 45999.0, 45999.0, "spike"),
            ("Logitech Wireless Keyboard & Mouse", 2499.0, 4999.0, "random"),
            ("Boat Bluetooth Speaker", 1499.0, 2999.0, "random")
        ],
        "Entertainment": [
            ("PVR Cinema Movie Tickets & Snacks", 600.0, 1600.0, "random"),
            ("BookMyShow Live Concert Ticket", 1500.0, 3500.0, "random"),
            ("PlayStation Digital Store Purchase", 999.0, 3999.0, "random"),
            ("Weekend Bowling & Gaming Arcade", 450.0, 1200.0, "random")
        ],
        "Subscriptions": [
            ("Netflix 4K Monthly Subscription", 649.0, 649.0, "monthly_fixed_2"),
            ("Spotify Premium Family Plan", 179.0, 179.0, "monthly_fixed_3"),
            ("YouTube Premium Plan", 189.0, 189.0, "monthly_fixed_4"),
            ("Amazon Prime Annual Membership", 1499.0, 1499.0, "random")
        ],
        "Health & Medical": [
            ("Apollo Pharmacy Medicines", 250.0, 1400.0, "random"),
            ("Cult.fit Gym Monthly Membership", 1500.0, 2000.0, "monthly_fixed_10"),
            ("Practo Doctor Specialist Consultation", 600.0, 1200.0, "random"),
            ("Full Body Diagnostic Health Checkup", 1500.0, 3500.0, "random")
        ],
        "Investments & SIP": [
            ("Monthly Mutual Fund SIP (Nifty 50 Index)", 5000.0, 5000.0, "monthly_fixed_5"),
            ("PPF Monthly Deposit", 3000.0, 3000.0, "monthly_fixed_10")
        ],
        "Travel & Vacations": [
            ("MakeMyTrip Flight Booking to Goa", 4800.0, 8500.0, "random"),
            ("Luxury Beach Resort Weekend Stay", 4500.0, 9500.0, "random"),
            ("New Year Vacation Package", 12000.0, 22000.0, "random")
        ],
        "Education & Books": [
            ("Udemy Full-Stack Development Course", 499.0, 1499.0, "random"),
            ("Crossword Bookstore Novels", 350.0, 1200.0, "random"),
            ("Technical Book Purchase", 650.0, 1800.0, "random")
        ],
        "Miscellaneous": [
            ("Laundry & Dry Cleaning Service", 250.0, 750.0, "random"),
            ("Home Repairs & Hardware", 350.0, 1800.0, "random"),
            ("Pet Supplies & Grooming", 450.0, 1500.0, "random")
        ]
    }

    expenses_output = {}
    total_generated = 0
    entry_id = 1001

    total_days = (end_date - start_date).days
    
    # 1. Add recurring monthly items for all 20 months (Jan 2025 to Aug 2026)
    current = datetime(2025, 1, 1)
    while current <= end_date:
        y, m = current.year, current.month

        # Rent on 1st
        r_dt = f"{y:04d}-{m:02d}-01"
        if r_dt <= end_date.strftime("%Y-%m-%d"):
            expenses_output.setdefault("Housing & Rent", []).append({
                "id": entry_id,
                "amount": 18500.0,
                "date": r_dt,
                "description": "Monthly Apartment Rent Payment (Net Banking)"
            })
            entry_id += 1
            total_generated += 1

        # Electricity on 5th
        e_dt = f"{y:04d}-{m:02d}-05"
        if e_dt <= end_date.strftime("%Y-%m-%d"):
            expenses_output.setdefault("Utilities & Bills", []).append({
                "id": entry_id,
                "amount": float(random.randint(1800, 2700)),
                "date": e_dt,
                "description": "BESCOM Electricity Bill"
            })
            entry_id += 1
            total_generated += 1

        # Fiber Internet on 7th
        b_dt = f"{y:04d}-{m:02d}-07"
        if b_dt <= end_date.strftime("%Y-%m-%d"):
            expenses_output.setdefault("Utilities & Bills", []).append({
                "id": entry_id,
                "amount": 1199.0,
                "date": b_dt,
                "description": "Airtel Fiber Broadband Bill"
            })
            entry_id += 1
            total_generated += 1

        # Netflix on 2nd
        n_dt = f"{y:04d}-{m:02d}-02"
        if n_dt <= end_date.strftime("%Y-%m-%d"):
            expenses_output.setdefault("Subscriptions", []).append({
                "id": entry_id,
                "amount": 649.0,
                "date": n_dt,
                "description": "Netflix 4K Monthly Subscription"
            })
            entry_id += 1
            total_generated += 1

        # SIP on 5th
        sip_dt = f"{y:04d}-{m:02d}-05"
        if sip_dt <= end_date.strftime("%Y-%m-%d"):
            expenses_output.setdefault("Investments & SIP", []).append({
                "id": entry_id,
                "amount": 5000.0,
                "date": sip_dt,
                "description": "Monthly Mutual Fund SIP (Nifty 50 Index)"
            })
            entry_id += 1
            total_generated += 1

        # Move to next month
        if m == 12:
            current = datetime(y + 1, 1, 1)
        else:
            current = datetime(y, m + 1, 1)

    # 2. Add randomized daily and weekly transactions to reach ~1000 total records
    payment_methods = ["UPI / GPay / PhonePe", "Credit Card", "Debit Card", "Net Banking", "Cash"]
    flat_web_expenses = []

    while total_generated < 1000:
        day_offset = random.randint(0, total_days)
        gen_dt = start_date + timedelta(days=day_offset)
        date_str = gen_dt.strftime("%Y-%m-%d")

        cat_keys = list(categories_data.keys())
        cat = random.choice(cat_keys)
        items = categories_data[cat]
        selected_item = random.choice(items)
        desc, min_a, max_a, item_type = selected_item

        if item_type == "spike" and random.random() > 0.05:
            continue
        if item_type == "diwali" and not (gen_dt.month == 11 or gen_dt.month == 10):
            continue

        amount = round(random.uniform(min_a, max_a), 2)
        pm = random.choice(payment_methods)

        expenses_output.setdefault(cat, []).append({
            "id": entry_id,
            "amount": amount,
            "date": date_str,
            "description": desc
        })

        flat_web_expenses.append({
            "id": f"exp-{entry_id}",
            "date": date_str,
            "category": cat,
            "amount": amount,
            "description": desc,
            "paymentMethod": pm
        })

        entry_id += 1
        total_generated += 1

    # Sort entries descending by date in each category
    for cat in expenses_output:
        expenses_output[cat].sort(key=lambda x: x["date"], reverse=True)

    # Category Budgets Config
    budgets_output = {
        "budgets": {
            "Housing & Rent": 20000.0,
            "Utilities & Bills": 5000.0,
            "Food & Dining": 12000.0,
            "Transportation": 5000.0,
            "Shopping & Apparel": 8000.0,
            "Electronics & Gadgets": 10000.0,
            "Entertainment": 4000.0,
            "Subscriptions": 2000.0,
            "Health & Medical": 4000.0,
            "Investments & SIP": 12000.0,
            "Travel & Vacations": 10000.0,
            "Education & Books": 4000.0,
            "Miscellaneous": 3000.0
        },
        "last_updated": end_date.isoformat(),
        "budget_period": "monthly",
        "version": "1.0"
    }

    final_expenses_json = {"expenses": expenses_output}

    # Write Desktop Python JSON files
    for path in ["expenses.json", "expense_tracker_app/expenses.json"]:
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(final_expenses_json, f, indent=4)
        except Exception:
            pass

    for path in ["budgets.json", "expense_tracker_app/budgets.json"]:
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(budgets_output, f, indent=4)
        except Exception:
            pass

    # Build web_app/src/initialData.js JS File
    web_initial_data_content = f"""export const INITIAL_EXPENSES = {json.dumps(flat_web_expenses[:350], indent=2)};

export const INITIAL_BUDGETS = {json.dumps(budgets_output["budgets"], indent=2)};

export const CATEGORIES = [
  "Housing & Rent",
  "Utilities & Bills",
  "Food & Dining",
  "Transportation",
  "Shopping & Apparel",
  "Electronics & Gadgets",
  "Entertainment",
  "Subscriptions",
  "Health & Medical",
  "Investments & SIP",
  "Travel & Vacations",
  "Education & Books",
  "Miscellaneous"
];

export const PAYMENT_METHODS = [
  "UPI / GPay / PhonePe",
  "Credit Card",
  "Debit Card",
  "Net Banking",
  "Cash"
];

export const DEFAULT_MONTHLY_SALARY = 65000.00;
"""
    try:
        with open("web_app/src/initialData.js", "w", encoding="utf-8") as f:
            f.write(web_initial_data_content)
    except Exception:
        pass

    print(f"[OK] Successfully generated {total_generated} realistic expense records across {len(expenses_output)} categories!")
    print(f"[INFO] Date range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')} (2025 to 2026 up to today)")

if __name__ == "__main__":
    generate_1000_demo_dataset()
