# 📄 Project Documentation: Smart Finance — Sharath Personal Ledger

---

## 📌 Executive Summary

**Smart Finance (Sharath Personal Ledger)** is an advanced, cross-platform personal finance management suite featuring a **Python PyQt5 Desktop Application** and a **React 18 Web Application**. The system provides real-time income tracking, category budget management, dynamic date-range filtering, custom interactive graph building, multi-theme customization, and secure cloud authentication with Supabase PostgreSQL database sync.

- **🌐 Production Live Web URL**: [https://smart-finance-sharath.netlify.app](https://smart-finance-sharath.netlify.app)
- **📦 GitHub Repository**: [https://github.com/sharathgowdaur-jpg/smart-finance-supabase](https://github.com/sharathgowdaur-jpg/smart-finance-supabase)
- **💻 Desktop Platform**: Python 3.8+ / PyQt5 / Matplotlib

---

## 🎯 1. Problem Statement & Objectives

### **Problem Statement**
Managing personal finances effectively presents several key challenges:
1. **Static & Rigid Reporting**: Most traditional expense trackers only display all-time totals without allowing flexible, real-time date-range filtering (e.g. weekly, monthly, custom dates).
2. **Lack of Custom Analytical Dimensions**: Standard expense applications force fixed charts without letting users select custom X and Y axes (e.g., comparing spending by day of week or payment method).
3. **Data Lock-in & Privacy Concerns**: Users need both an offline local storage mode for instant privacy and cloud synchronization to access their financial ledger across multiple devices.
4. **Opaque Budget Alerts**: Budgeting tools frequently fail to warn users before they exceed category limits.
5. **Unrealistic Sample Data**: Demo datasets are often static, repetitive, or out-of-date, making financial visualization unconvincing.

### **Key Objectives**
- **Unified Dual Architecture**: Build a high-performance PyQt5 desktop application alongside a responsive React web app.
- **Dynamic Real-Time Filtering**: Implement sticky global filter bars for date ranges (*This Month, Last Month, This Year, All Time*) and categories.
- **Custom Interactive Graph Builder**: Enable users to dynamically pick X-Axis (*Category, Month Timeline, Payment Method, Day of Week*), Y-Axis (*Total Spent, Avg Amount, Count*), and Chart Type (*Bar, Line, Pie*).
- **Comprehensive Category Breakdown**: Provide sorted summary tables, Matplotlib charts, and clickable transaction drill-downs.
- **Multi-Theme Engine**: Support 6 curated color themes (*Midnight Neon, Emerald Ledger, Sunset Coral, Ocean Slate, Sage Minimal, Royal Violet*) with instant live switching.
- **Cloud & Offline Flexibility**: Integrate Supabase Auth and Row Level Security (RLS) PostgreSQL database sync alongside offline local storage.

---

## 🛠️ 2. Technology Stack & Frameworks

### **Web Application Stack**
- **Core Framework**: React 18 (Vite Bundler)
- **Styling**: Modern Vanilla CSS, Glassmorphism, CSS Custom Tokens (Dark/Light Modes)
- **Icons & Visualization**: Lucide React, Chart.js, React-ChartJS-2
- **Backend & DB**: Supabase JS Client, Supabase Auth (OTP / Password), PostgreSQL
- **Hosting & CI/CD**: Netlify Production CI/CD (Vite bundle minification)

### **Desktop Application Stack**
- **Core Language**: Python 3.8+
- **GUI Framework**: PyQt5 (`QMainWindow`, `QTabWidget`, `QTableWidget`, `QDateEdit`, `QComboBox`, `QSplitter`)
- **Data Visualization**: Matplotlib (`FigureCanvasQTAgg`, interactive pickers)
- **Report Generation**: ReportLab (PDF Export engine), OpenPyXL / CSV (Excel exports)
- **Testing**: Python `unittest` framework

---

## 📐 3. System Architecture & Component Design

```
┌────────────────────────────────────────────────────────────────────────┐
│               Global Header / Toolbar (Date & Category Filter)          │
│         [From Date] [To Date] [Category Selector] [Theme Picker]       │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
                       (Live State & Signal Sync)
                                    │
       ┌────────────────────────────┼────────────────────────────┐
       ▼                            ▼                            ▼
💼 Expenses Manager          📊 Dashboard & Analytics     📂 Category Breakdown
├── Transaction Table        ├── Salary Utilization Card  ├── Sorted Summary Table
├── Add/Edit/Delete Form     ├── Custom Graph Builder     ├── Horizontal Bar Chart
└── CSV/Excel Importer       └── Budget Alert Cards       └── Transaction Drill-down
```

---

## 📊 4. Data Models & Database Schemas

### **A. Supabase Cloud PostgreSQL Schema (`expenses`)**
```sql
CREATE TABLE expenses (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  amount NUMERIC(10, 2) NOT NULL,
  category TEXT NOT NULL,
  description TEXT,
  date DATE NOT NULL,
  payment_method TEXT DEFAULT 'Cash',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Row Level Security (RLS) Policy
ALTER TABLE expenses ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users access own expenses" ON expenses 
  FOR ALL USING (auth.uid() = user_id);
```

### **B. Supabase Cloud PostgreSQL Schema (`budgets`)**
```sql
CREATE TABLE budgets (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  category TEXT UNIQUE NOT NULL,
  monthly_limit NUMERIC(10, 2) NOT NULL,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Row Level Security (RLS) Policy
ALTER TABLE budgets ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users access own budgets" ON budgets 
  FOR ALL USING (auth.uid() = user_id);
```

### **C. Local JSON Storage Model (`expenses.json`)**
```json
{
  "expenses": {
    "Food & Dining": [
      {
        "id": 101,
        "amount": 1450.0,
        "date": "2026-08-02",
        "description": "Weekly Groceries at Big Bazaar"
      }
    ]
  }
}
```

---

## ✨ 5. Detailed Feature Implementations

### **1. Custom Interactive Graph Builder**
- **Component**: [`CustomChartBuilder.jsx`](file:///d:/Antigravity/python-project-master%20%281%29/python-project-master/web_app/src/components/CustomChartBuilder.jsx)
- **Functionality**: Users select custom X-Axis dimensions (*Category, Month Timeline YYYY-MM, Payment Method, Day of Week*), Y-Axis metrics (*Total Spent ₹, Average Expense Amount ₹, Transaction Count*), and Chart Types (*Bar Chart, Line Graph, Pie Chart*).

### **2. Global Date & Category Range Filtering**
- **Components**: [`DateFilterHeader.jsx`](file:///d:/Antigravity/python-project-master%20%281%29/python-project-master/web_app/src/components/DateFilterHeader.jsx) & `main.py` Global Date Bar.
- **Functionality**: Sticky toolbar filtering transactions across all app tabs in real time. Date pickers are capped up to today's date (`2026-08-07`).

### **3. Category-Wise Breakdown & Drill-Down**
- **Component**: `CategoryBreakdownWidget` in [`expense_tracker_app/widgets.py`](file:///d:/Antigravity/python-project-master%20%281%29/python-project-master/expense_tracker_app/widgets.py)
- **Functionality**: Sorted summary table of spending per category, Matplotlib horizontal distribution chart, and clickable transaction drill-down table.

### **4. Monthly Salary & Savings Manager**
- **Components**: `SalaryModal.jsx` & `DashboardWidget`
- **Functionality**: Sets income baseline (default ₹65,000.00), calculates Net Savings (`Salary - Spent`), Savings Rate %, and displays a color-coded Salary Utilization Progress Bar.

### **5. Centralized 6-Theme System**
- **Engine**: [`expense_tracker_app/themes.py`](file:///d:/Antigravity/python-project-master%20%281%29/python-project-master/expense_tracker_app/themes.py)
- **Themes Supported**: *Midnight Neon, Emerald Ledger, Sunset Coral, Ocean Slate, Sage Minimal, Royal Violet*.
- **Functionality**: Instant live theme switching without restarting + Matplotlib chart color palette adaptation + local persistence in `theme_config.json`.

### **6. 1,000+ Real-World Transactions Dataset**
- **Script**: [`generate_demo_data.py`](file:///d:/Antigravity/python-project-master%20%281%29/python-project-master/generate_demo_data.py)
- **Functionality**: Generates 1,000+ realistic transaction entries spanning Jan 2025 to Aug 2026 (up to today) across 13 financial categories with authentic Indian merchant descriptions (*Swiggy, Zomato, Big Bazaar, D-Mart, Uber, Airtel Fiber, Sony Headphones*).

---

## 🧪 6. Verification & Test Suite

The project includes an automated test suite executed via Python `unittest`:

| Test Suite File | Features Tested | Test Result |
| :--- | :--- | :--- |
| **`tests/test_report_date_filtering.py`** | Reports date range filtering, empty state handling, resetting | `PASSED (OK)` |
| **`tests/test_global_date_filtering.py`** | Global date bar initialization, preset buttons, date capping | `PASSED (OK)` |
| **`tests/test_category_breakdown.py`** | Category summary table sorting, drill-down table populating | `PASSED (OK)` |
| **`tests/test_theme_manager.py`** | Theme switching, stylesheet generation, config persistence | `PASSED (OK)` |

---

## 🚀 7. Installation & Deployment Guide

### **A. Run PyQt5 Desktop App**
```bash
pip install -r requirements.txt
python -m expense_tracker_app.main
```

### **B. Run Web App Locally**
```bash
cd web_app
npm install
npm run dev
```

### **C. Deploy Web App to Netlify**
```bash
npm run build
npx netlify-cli deploy --dir=web_app/dist --prod
```
- **Live Production Deployment**: **[https://smart-finance-sharath.netlify.app](https://smart-finance-sharath.netlify.app)**
