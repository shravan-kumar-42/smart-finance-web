# 💰 Smart Finance – Personal Finance Management Suite

An advanced, cross-platform personal finance management application featuring a **Python (PyQt5) Desktop Application** and a **React 18 Web Application** powered by **Supabase Authentication** and **PostgreSQL**.

The project provides real-time expense tracking, interactive analytics, cloud synchronization, PDF/Excel reports, customizable themes, and powerful filtering tools for managing personal finances efficiently.

---

## 🌐 Live Demo

- 🚀 **Live Website:** https://smart-finance-sharath.netlify.app
- 📦 **GitHub Repository:** https://github.com/shravan-kumar-42/smart-finance-web
- 📄 **Project Documentation:** `PROJECT_DOCUMENTATION.md`

---

# ✨ Features

## 📊 Interactive Analytics Dashboard

Create custom financial charts using different parameters.

### X-Axis
- Category
- Month Timeline (YYYY-MM)
- Payment Method
- Day of Week

### Y-Axis
- Total Spending (₹)
- Average Expense
- Transaction Count

### Chart Types
- 📈 Line Chart
- 📊 Bar Chart
- 🥧 Pie Chart

### Visualization Engines

**Web**
- Chart.js
- React ChartJS 2

**Desktop**
- Matplotlib

---

## 📅 Global Date & Category Filtering

Filter the entire application instantly.

### Supported Filters
- This Month
- Last Month
- This Year
- All Time
- Custom Date Range
- Category Filter

### Features
- Sticky global filter bar
- Real-time updates
- Date validation
- Maximum date capped to today's date

---

## 📂 Category Breakdown

Analyze spending by category.

### Features
- Total Spending
- Transaction Count
- Percentage Share
- Horizontal Spending Chart
- Click-to-filter Transaction List

---

## 💰 Salary & Savings Tracker

Track monthly income and savings.

### Features
- Monthly Salary
- Total Expenses
- Net Savings
- Savings Rate
- Salary Utilization Progress Bar

---

## 🎨 Theme Engine

Switch themes instantly across the application.

| Theme | Style |
|---|---|
| 🌃 Midnight Neon | Dark Cyan/Purple |
| 🌿 Emerald Ledger | Clean Finance Green |
| 🌅 Sunset Coral | Dark Coral |
| 🌊 Ocean Slate | Slate Blue |
| 🍃 Sage Minimal | Soft Minimal |
| 👑 Royal Violet | Purple Gradient |

---

## 📊 Sample Dataset

Includes over **1,000+ realistic sample transactions**.

### Coverage
January 2025 – August 2026

### Categories
- Food
- Shopping
- Grocery
- Transport
- Bills
- Entertainment
- Healthcare
- Education
- Investment
- Salary
- Travel
- Utilities
- Miscellaneous

### Example Merchants
- Swiggy
- Zomato
- D-Mart
- Big Bazaar
- Uber
- Cult.fit
- Airtel Fiber
- Sony

---

## 🔐 Authentication & Cloud Sync

Powered by **Supabase**.

### Features
- Email Authentication
- Password Login
- OTP Login
- PostgreSQL Database
- Row Level Security (RLS)
- Secure User Isolation
- Cross-Device Synchronization
- Offline Local Storage Mode

---

# 🏗️ Technology Stack

## 🌐 Web Application

| Technology | Purpose |
|---|---|
| React 18 | Frontend |
| Vite | Build Tool |
| Vanilla CSS | Styling |
| Chart.js | Data Visualization |
| React ChartJS 2 | React Chart Integration |
| Lucide React | Icons |
| Supabase | Backend Services |
| PostgreSQL | Database |
| Netlify | Deployment |

## 🖥️ Desktop Application

| Technology | Purpose |
|---|---|
| Python 3.8+ | Core Programming Language |
| PyQt5 | Desktop User Interface |
| Matplotlib | Data Visualization |
| ReportLab | PDF Report Generation |
| OpenPyXL | Excel Report Generation |

---

# 📂 Project Structure

```text
smart-finance-web/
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
│
├── README.md
├── requirements.txt
└── PROJECT_DOCUMENTATION.md
```

---

## 🗄️ Database Schema

The application uses **PostgreSQL through Supabase**.

### Expenses Table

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

### Database Features

- UUID-based transaction identification.
- User-specific expense records.
- PostgreSQL relational database.
- Automatic creation timestamps.
- Row Level Security (RLS).
- User-level data isolation.

---

## 🚀 Getting Started

Follow these steps to set up and run the project locally.

### 1️⃣ Clone Repository

```bash
git clone https://github.com/shravan-kumar-42/smart-finance-web.git

cd smart-finance-web
```

### 2️⃣ Run Desktop Application

Install the required Python dependencies.

```bash
pip install -r requirements.txt
```

Start the desktop application.

```bash
python -m expense_tracker_app.main
```

### 3️⃣ Run React Web Application

Navigate to the web application directory.

```bash
cd web_app
```

Install dependencies.

```bash
npm install
```

Start the development server.

```bash
npm run dev
```

### 4️⃣ Build for Production

Generate the production build.

```bash
npm run build
```

### 5️⃣ Deploy to Netlify

Deploy the production build using Netlify CLI.

```bash
npx netlify-cli deploy --dir=dist --prod
```

---

## 🧪 Testing

Run the application tests using Python's built-in unittest framework.

```bash
python -m unittest \
tests/test_global_date_filtering.py \
tests/test_category_breakdown.py \
tests/test_theme_manager.py
```

### Test Coverage

- Global Date Filtering
- Category Breakdown
- Theme Manager

---

## 📸 Screenshots

Application screenshots can be added to showcase the user interface and major functionalities.

```text
docs/
└── screenshots/
    ├── dashboard.png
    ├── charts.png
    ├── category-breakdown.png
    └── themes.png
```

---

## 🎯 Future Improvements

The following features are planned for future versions.

- 🤖 AI-Powered Expense Insights
- 📱 Android Application
- 🍎 iOS Application
- 🔔 Budget Notifications
- 💳 Bank API Integration
- 📈 Investment Portfolio Tracking
- 📊 Financial Forecasting and Predictions
- 🌍 Multi-Currency Support
- 🧾 OCR-Based Receipt Scanner
- 📤 CSV Import and Export

---

## 🤝 Contributing

Contributions and suggestions are welcome.

### How to Contribute

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Commit your changes.
5. Push your branch.
6. Open a Pull Request.

---

## 👨‍💻 Authors

### 1. Shravan Kumar G

- GitHub: [@shravan-kumar-42](https://github.com/shravan-kumar-42)

### 2. Sharath U R

- GitHub: [@sharathgowdaur-jpg](https://github.com/sharathgowdaur-jpg)


---

## 🙏 Acknowledgements / Credits

This project is built upon the original **Expense Tracker Pro** created by [JopsJopsJops](https://github.com/JopsJopsJops).

**Original Repository:** [JopsJopsJops/python-project](https://github.com/JopsJopsJops/python-project)

The original project provided the foundation for expense tracking, budgeting, charting, and reporting functionality.

This version extends the original project with additional features, including:

- Supabase Authentication (Sign Up, Login, OTP Verification)
- Global Date-Range Filtering
- Category-Wise Expense Breakdown
- Multiple Custom Themes
- Supabase Cloud Database Integration
- Cross-Device Data Synchronization

All credit for the original architecture and core functionality goes to the original author.

Please check out the original repository to explore the foundation of this project.

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!

---

<div align="center">

# 💰 Smart Finance

### Simplifying Personal Finance Management Through Technology.

Built with ❤️ using

**Python • React • PyQt5 • Supabase • PostgreSQL • Chart.js • Matplotlib**

Developed by ** Shravan Kumar G & Sharath U R **

</div>
