# 💰 Smart Finance – Personal Finance Management Suite

An advanced, cross-platform personal finance management application featuring a **Python (PyQt5) Desktop Application** and a **React 18 Web Application** powered by **Supabase Authentication** and **PostgreSQL**.

The project provides real-time expense tracking, interactive analytics, cloud synchronization, PDF/Excel reports, customizable themes, and powerful filtering tools for managing personal finances efficiently.

---

## 🌐 Live Demo

* 🚀 **Live Website:** https://smart-finance-sharath.netlify.app
* 📦 **GitHub Repository:** https://github.com/sharathgowdaur-jpg/smart-finance-supabase
* 📄 **Project Documentation:** PROJECT_DOCUMENTATION.md

---

# ✨ Features

## 📊 Interactive Analytics Dashboard

Create custom financial charts using:

### X-Axis

* Category
* Month Timeline (YYYY-MM)
* Payment Method
* Day of Week

### Y-Axis

* Total Spending (₹)
* Average Expense
* Transaction Count

### Chart Types

* 📈 Line Chart
* 📊 Bar Chart
* 🥧 Pie Chart

### Visualization Engines

**Web**

* Chart.js
* React ChartJS 2

**Desktop**

* Matplotlib

---

# 📅 Global Date & Category Filtering

Filter the entire application instantly.

Supports:

* This Month
* Last Month
* This Year
* All Time
* Custom Date Range
* Category Filter

Features

* Sticky global filter bar
* Real-time updates
* Date validation
* Maximum date capped to today's date

---

# 📂 Category Breakdown

Analyze spending by category.

Displays

* Total Spending
* Transaction Count
* Percentage Share
* Horizontal Spending Chart
* Click-to-filter transaction list

---

# 💰 Salary & Savings Tracker

Track monthly income and savings.

Features

* Monthly Salary
* Total Expenses
* Net Savings
* Savings Rate
* Salary Utilization Progress Bar

---

# 🎨 Theme Engine

Switch themes instantly across the application.

| Theme             | Style               |
| ----------------- | ------------------- |
| 🌃 Midnight Neon  | Dark Cyan/Purple    |
| 🌿 Emerald Ledger | Clean Finance Green |
| 🌅 Sunset Coral   | Dark Coral          |
| 🌊 Ocean Slate    | Slate Blue          |
| 🍃 Sage Minimal   | Soft Minimal        |
| 👑 Royal Violet   | Purple Gradient     |

---

# 📊 Sample Dataset

Includes over **1,000+ realistic transactions**

Coverage

* Jan 2025 → Aug 2026

Categories

* Food
* Shopping
* Grocery
* Transport
* Bills
* Entertainment
* Healthcare
* Education
* Investment
* Salary
* Travel
* Utilities
* Miscellaneous

Example Merchants

* Swiggy
* Zomato
* D-Mart
* Big Bazaar
* Uber
* Cult.fit
* Airtel Fiber
* Sony

---

# 🔐 Authentication & Cloud Sync

Powered by **Supabase**

Features

* Email Authentication
* Password Login
* OTP Login
* PostgreSQL Database
* Row Level Security (RLS)
* Secure User Isolation
* Cross-device Sync
* Offline Local Storage Mode

---

# 🏗️ Technology Stack

## 🌐 Web Application

| Technology      | Purpose      |
| --------------- | ------------ |
| React 18        | Frontend     |
| Vite            | Build Tool   |
| Vanilla CSS     | Styling      |
| Chart.js        | Charts       |
| React ChartJS 2 | React Charts |
| Lucide React    | Icons        |
| Supabase        | Backend      |
| PostgreSQL      | Database     |
| Netlify         | Deployment   |

---

## 🖥 Desktop Application

| Technology  | Purpose       |
| ----------- | ------------- |
| Python 3.8+ | Core Language |
| PyQt5       | Desktop UI    |
| Matplotlib  | Graphs        |
| ReportLab   | PDF Export    |
| OpenPyXL    | Excel Export  |

---

# 📂 Project Structure

```text
smart-finance-supabase/
│
├── expense_tracker_app/
│   ├── main.py
│   ├── ui/
│   ├── charts/
│   ├── reports/
│   └── database/
│
├── web_app/
│   ├── src/
│   ├── components/
│   ├── pages/
│   ├── assets/
│   └── public/
│
├── tests/
├── README.md
├── requirements.txt
└── PROJECT_DOCUMENTATION.md
```

---

# 🗄 Database Schema

```sql
CREATE TABLE expenses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    amount NUMERIC(10,2) NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    date DATE NOT NULL,
    payment_method TEXT DEFAULT 'Cash',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

ALTER TABLE expenses
ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users manage own expenses"
ON expenses
FOR ALL
USING (auth.uid() = user_id);
```

---

# 🚀 Getting Started

## 1️⃣ Clone Repository

```bash
git clone https://github.com/sharathgowdaur-jpg/smart-finance-supabase.git

cd smart-finance-supabase
```

---

## 2️⃣ Run Desktop Application

```bash
pip install -r requirements.txt

python -m expense_tracker_app.main
```

---

## 3️⃣ Run React Web App

```bash
cd web_app

npm install

npm run dev
```

---

## 4️⃣ Build for Production

```bash
npm run build
```

---

## 5️⃣ Deploy to Netlify

```bash
npx netlify-cli deploy --dir=dist --prod
```

---

# 🧪 Testing

Run all tests

```bash
python -m unittest \
tests/test_global_date_filtering.py \
tests/test_category_breakdown.py \
tests/test_theme_manager.py
```

---

# 📸 Screenshots

You can add screenshots here.

```
docs/screenshots/dashboard.png
docs/screenshots/charts.png
docs/screenshots/category-breakdown.png
docs/screenshots/themes.png
```

---

# 🎯 Future Improvements

* 🤖 AI Expense Insights
* 📱 Android App
* 🍎 iOS App
* 🔔 Budget Notifications
* 💳 Bank API Integration
* 📈 Investment Portfolio Tracking
* 📊 Forecasting & Predictions
* 🌍 Multi-currency Support
* 🧾 OCR Receipt Scanner
* 📤 CSV Import & Export

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

# 👨‍💻 Author

**Sharath U R, Hanumanth, Sandesh B M, Akash J**

* GitHub: https://github.com/sharathgowdaur-jpg
* Project: Smart Finance

---


## Acknowledgements / Credits

This project is built upon the original **Expense Tracker Pro** created by 
[JopsJopsJops](https://github.com/JopsJopsJops). 

Original repository: [python-project](https://github.com/JopsJopsJops/python-project)

The core expense tracking, budgeting, charting, and reporting functionality 
was developed by the original author. This fork/version extends the project 
with additional features including:
- User authentication with Supabase (sign up, login, OTP verification)
- Global date-range filtering across all sections
- Category-wise expense breakdown
- Multiple theme options
- [add any other features you've added]

All credit for the original architecture and core functionality goes to 
the original author. Please check out their repository if you'd like to 
see the base project this was built from.

## ⭐ If you found this project useful, consider giving it a Star on GitHub!

Built with ❤️ using **React • Python • PyQt5 • Supabase • PostgreSQL • Chart.js • Matplotlib**



