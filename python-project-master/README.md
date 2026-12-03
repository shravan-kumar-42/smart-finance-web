<div align="center">

# 💰 Smart Finance — Sharath Personal Ledger

An advanced, cross-platform personal finance management suite featuring a **Python PyQt5 Desktop Application** and a **React 18 Web Application** with live Supabase authentication, PostgreSQL sync, custom interactive graph building, dynamic date-range filtering, and 1-click Netlify deployment.

[![Live Netlify Web App](https://img.shields.io/badge/Netlify-Live_Production-10B981?style=for-the-badge&logo=netlify)](https://smart-finance-sharath.netlify.app)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/sharathgowdaur-jpg/smart-finance-supabase)
[![React 18](https://img.shields.io/badge/React-18.x-61DAFB?style=for-the-badge&logo=react)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-8.x-646CFF?style=for-the-badge&logo=vite)](https://vitejs.dev)
[![Python Version](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![PyQt5](https://img.shields.io/badge/PyQt-5.15-41CD52?style=for-the-badge&logo=qt)](https://riverbankcomputing.com/software/pyqt/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](#)

[🌐 **Live Web App**](https://smart-finance-sharath.netlify.app) • [📦 **GitHub Repository**](https://github.com/sharathgowdaur-jpg/smart-finance-supabase) • [📄 **Full Project Documentation**](PROJECT_DOCUMENTATION.md)

</div>

---

## 🌟 Key Features & Capabilities

### 📊 **Custom Interactive Graph Builder**
- **Dynamic Controls**: Pick your own **X-Axis** (*Category, Month Timeline YYYY-MM, Payment Method, Day of Week*), **Y-Axis** (*Total Spent ₹, Average Expense Amount ₹, Transaction Count*), and **Chart Type** (*Bar Chart, Line Curve, Pie Chart*).
- **Interactive Visualizations**: Powered by Chart.js in the Web App and Matplotlib in the Desktop App.

### 📅 **Live App-Wide Date Range & Category Filter Header**
- **Sticky Filter Bar**: Filter transactions across all tabs in real-time by date presets (*This Month, Last Month, This Year, All Time*) and categories.
- **Edge-Case Capping**: All date pickers default to today's date (`2026-08-07`) and cap maximum selection up to today so analytics stay realistic.

### 📂 **Category-Wise Expense Breakdown & Drill-Down**
- Dedicated **Category Breakdown** view displaying:
  - Summary table sorted high-to-low by spend (`Category`, `Total Spent ₹`, `Transaction Count`, `% Share`).
  - Matplotlib horizontal spend distribution chart.
  - Interactive click-to-filter transaction drill-down table.

### 💰 **Monthly Salary & Savings Manager**
- Set your monthly income baseline (default ₹65,000.00).
- Calculates **Net Savings** (`Salary - Total Spent`), **Savings Rate %**, and displays a color-coded **Salary Utilization Progress Bar**.

### 🎨 **Centralized 6-Theme Engine**
Switch themes dynamically across the whole application with instant zero-latency updates:
- 🌃 **Midnight Neon**: Dark theme *(bg `#1A1A2E`, primary `#00E5FF`, secondary `#A855F7`)*
- 🌿 **Emerald Ledger**: Light finance theme *(bg `#F8FAFC`, primary `#10B981`, text `#1E293B`)*
- 🌅 **Sunset Coral**: Dark coral theme *(bg `#1A1A2E`, primary `#FF6B6B`, accent `#FFD93D`)*
- 🌊 **Ocean Slate**: Dark teal/slate theme *(bg `#0F172A`, primary `#14B8A6`, accent `#38BDF8`)*
- 🍃 **Sage Minimal**: Light sage theme *(bg `#FDFCF9`, primary `#84A98C`, text `#2F3E2E`)*
- 👑 **Royal Violet**: Dark violet theme *(bg `#1B1035`, primary `#8B5CF6`, accent `#EC4899`)*

### 📊 **1,000+ Real-World Transactions Dataset**
- Realistic sample dataset covering **Jan 1, 2025 to Aug 7, 2026** across 13 financial categories with authentic merchant descriptions (*Swiggy, Zomato, Big Bazaar, D-Mart, Uber, Airtel Fiber, Cult.fit, Sony Headphones*).

### 🔐 **Supabase Cloud Database & RLS Authentication**
- Sign in with Supabase Auth (OTP / Password) to sync live transactions across devices with PostgreSQL Row Level Security (RLS) enforcement, or use your personal offline local storage ledger.

---

## 🛠️ Architecture & Technology Stack

### **React Web Application (`web_app/`)**
- **Frontend Core**: React 18, Vite
- **UI & Styling**: Vanilla CSS Design System, Glassmorphism, CSS Tokens
- **Icons & Charts**: Lucide React, Chart.js, React-ChartJS-2
- **Hosting & CI/CD**: Netlify Production Build Pipeline

### **Python Desktop Application (`expense_tracker_app/`)**
- **GUI Engine**: Python 3.8+, PyQt5 (`QMainWindow`, `QTabWidget`, `QTableWidget`, `QDateEdit`)
- **Data Visualization**: Matplotlib (`FigureCanvasQTAgg`)
- **Report Generation**: ReportLab (PDF Exporting Engine), OpenPyXL (Excel Exporting Engine)

---

## 📊 Database Schema (Supabase PostgreSQL)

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

-- Row Level Security (RLS)
ALTER TABLE expenses ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users manage own expenses" ON expenses FOR ALL USING (auth.uid() = user_id);
```

---

## 🚀 Quick Start Guide

### 1. **Run Desktop App (Python PyQt5)**
```bash
# Install dependencies
pip install -r requirements.txt

# Run Desktop Application
python -m expense_tracker_app.main
```

### 2. **Run Web App Locally (React + Vite)**
```bash
cd web_app

# Install Node dependencies
npm install

# Start Vite Dev Server
npm run dev
```

### 3. **Build & Deploy to Netlify**
```bash
cd web_app
npm run build
npx netlify-cli deploy --dir=dist --prod
```

---

## 🧪 Testing & Verification

Run the automated test suite covering date filtering, category breakdowns, and theme switching:

```bash
python -m unittest tests/test_global_date_filtering.py tests/test_category_breakdown.py tests/test_theme_manager.py
```

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

<div align="center">
Built with ❤️ for <b>Sharath Personal Ledger</b>
</div>
