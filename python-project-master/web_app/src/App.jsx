import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import DateFilterHeader from './components/DateFilterHeader';
import Dashboard from './components/Dashboard';
import Expenses from './components/Expenses';
import Budgets from './components/Budgets';
import Analytics from './components/Analytics';
import ExpenseModal from './components/ExpenseModal';
import LoginModal from './components/LoginModal';
import UserAccountModal from './components/UserAccountModal';
import BudgetAlertModal from './components/BudgetAlertModal';
import SalaryModal from './components/SalaryModal';
import BudgetEditModal from './components/BudgetEditModal';
import { INITIAL_EXPENSES, INITIAL_BUDGETS, DEFAULT_MONTHLY_SALARY } from './initialData';
import { supabase } from './supabaseClient';

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  
  // Theme State
  const [theme, setTheme] = useState(() => {
    const saved = localStorage.getItem('emerald_ledger_theme');
    return saved || 'light';
  });

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('emerald_ledger_theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  };

  const todayStr = new Date().toISOString().split('T')[0];

  // Global Date & Category Filter State
  const [dateFilterMode, setDateFilterMode] = useState('all'); // 'all', 'week', 'month', 'custom'
  const [fromDate, setFromDate] = useState('2000-01-01');
  const [toDate, setToDate] = useState(todayStr);
  const [selectedCategory, setSelectedCategory] = useState('All Categories');

  const handlePresetChange = (mode) => {
    setDateFilterMode(mode);
    const today = new Date();
    const todayStr = today.toISOString().split('T')[0];

    if (mode === 'all') {
      setFromDate('2000-01-01');
      setToDate(todayStr);
    } else if (mode === 'week') {
      const start = new Date(today);
      start.setDate(today.getDate() - 7);
      setFromDate(start.toISOString().split('T')[0]);
      setToDate(todayStr);
    } else if (mode === 'month') {
      const start = new Date(today.getFullYear(), today.getMonth(), 1);
      setFromDate(start.toISOString().split('T')[0]);
      setToDate(todayStr);
    }
  };

  // Monthly Salary / Income State
  const [monthlySalary, setMonthlySalary] = useState(() => {
    const saved = localStorage.getItem('emerald_ledger_salary');
    return saved ? parseFloat(saved) : DEFAULT_MONTHLY_SALARY;
  });

  useEffect(() => {
    localStorage.setItem('emerald_ledger_salary', monthlySalary.toString());
  }, [monthlySalary]);

  // Auth User Session State
  const [user, setUser] = useState(null);
  const [isDemoMode, setIsDemoMode] = useState(false);

  // Expenses & Budgets state
  const [expenses, setExpenses] = useState([]);
  const [budgets, setBudgets] = useState(INITIAL_BUDGETS);

  // Check Supabase active session on load
  useEffect(() => {
    const checkSession = async () => {
      const { data } = await supabase.auth.getSession();
      if (data?.session?.user) {
        setUser(data.session.user);
        setIsDemoMode(false);
        fetchUserSupabaseData(data.session.user.id);
      } else {
        setIsDemoMode(false);
        setExpenses([]);
      }
    };
    checkSession();
  }, []);

  // Fetch live user data from Supabase DB tables
  const fetchUserSupabaseData = async (userId) => {
    try {
      const { data: expData, error: expErr } = await supabase
        .from('expenses')
        .select('*')
        .eq('user_id', userId)
        .order('created_at', { ascending: false });

      if (!expErr && expData) {
        setExpenses(expData.map(item => ({
          id: item.id,
          date: item.date,
          category: item.category,
          amount: parseFloat(item.amount),
          description: item.description,
          paymentMethod: item.payment_method || 'Cash'
        })));
      }

      const { data: bData, error: bErr } = await supabase
        .from('budgets')
        .select('*')
        .eq('user_id', userId);

      if (!bErr && bData && bData.length > 0) {
        const bMap = { ...INITIAL_BUDGETS };
        bData.forEach(b => {
          bMap[b.category] = parseFloat(b.monthly_limit || b.limit || 0);
        });
        setBudgets(bMap);
      }
    } catch (err) {
      console.log('Error fetching user Supabase data:', err);
    }
  };

  // Compute Filtered Expenses in Real-Time (Date + Category)
  const filteredExpenses = expenses.filter(item => {
    if (!item.date) return false;
    const matchDate = item.date >= fromDate && item.date <= toDate;
    const matchCategory = selectedCategory === 'All Categories' || (item.category && item.category.toLowerCase() === selectedCategory.toLowerCase());
    return matchDate && matchCategory;
  });

  // Modals State
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [isLoginOpen, setIsLoginOpen] = useState(false);
  const [isAccountOpen, setIsAccountOpen] = useState(false);
  const [isBudgetAlertOpen, setIsBudgetAlertOpen] = useState(false);
  const [isSalaryModalOpen, setIsSalaryModalOpen] = useState(false);
  const [isBudgetEditModalOpen, setIsBudgetEditModalOpen] = useState(false);
  const [editingExpense, setEditingExpense] = useState(null);

  // Active Budget Alerts
  const activeAlerts = [];
  const categorySpentMap = {};
  filteredExpenses.forEach(item => {
    categorySpentMap[item.category] = (categorySpentMap[item.category] || 0) + Number(item.amount);
  });
  Object.entries(budgets).forEach(([category, limit]) => {
    const spent = categorySpentMap[category] || 0;
    const ratio = limit > 0 ? (spent / limit) * 100 : 0;
    if (ratio >= 100) {
      activeAlerts.push({ category, spent, limit, status: 'exceeded' });
    } else if (ratio >= 80) {
      activeAlerts.push({ category, spent, limit, status: 'warning' });
    }
  });

  // Entrance Alert Popup
  useEffect(() => {
    if (activeAlerts.length > 0) {
      const timer = setTimeout(() => {
        setIsBudgetAlertOpen(true);
      }, 400);
      return () => clearTimeout(timer);
    }
  }, [expenses]);

  // Auth Callbacks
  const handleLoginSuccess = async (authUser, session, isDemo) => {
    if (isDemo) {
      setUser({
        name: 'Sharath',
        email: 'sharath@example.com',
        avatar: 'SH',
        memberSince: 'Aug 2024',
        accountType: 'Personal Account Ledger (₹)'
      });
      setIsDemoMode(true);
      setExpenses(INITIAL_EXPENSES);
      setBudgets(INITIAL_BUDGETS);
    } else {
      setUser(authUser);
      setIsDemoMode(false);
      await fetchUserSupabaseData(authUser.id);
    }
  };

  const handleLogout = async () => {
    await supabase.auth.signOut();
    setUser(null);
    setIsDemoMode(false);
    setExpenses([]);
  };

  // Handlers
  const handleSaveExpense = async (expenseData) => {
    if (user && !isDemoMode) {
      try {
        if (editingExpense) {
          await supabase.from('expenses').update({
            amount: expenseData.amount,
            category: expenseData.category,
            description: expenseData.description,
            date: expenseData.date
          }).eq('id', expenseData.id);
        } else {
          await supabase.from('expenses').insert({
            user_id: user.id,
            amount: expenseData.amount,
            category: expenseData.category,
            description: expenseData.description,
            date: expenseData.date
          });
        }
        fetchUserSupabaseData(user.id);
      } catch (err) {
        console.log('Error saving to Supabase:', err);
      }
    } else {
      if (editingExpense) {
        setExpenses(expenses.map(item => item.id === expenseData.id ? expenseData : item));
      } else {
        setExpenses([expenseData, ...expenses]);
      }
    }
  };

  const handleDeleteExpense = async (id) => {
    if (window.confirm('Are you sure you want to delete this expense entry?')) {
      if (user && !isDemoMode) {
        try {
          await supabase.from('expenses').delete().eq('id', id);
          fetchUserSupabaseData(user.id);
        } catch (err) {
          console.log('Error deleting from Supabase:', err);
        }
      } else {
        setExpenses(expenses.filter(item => item.id !== id));
      }
    }
  };

  const handleEditExpense = (expense) => {
    setEditingExpense(expense);
    setIsModalOpen(true);
  };

  const handleUpdateBudget = async (category, limit) => {
    const updated = { ...budgets, [category]: limit };
    setBudgets(updated);

    if (user && !isDemoMode) {
      try {
        await supabase.from('budgets').upsert({
          user_id: user.id,
          category: category,
          monthly_limit: limit
        });
      } catch (err) {
        console.log('Error updating budget in Supabase:', err);
      }
    }
  };

  const handleSaveAllBudgets = async (newBudgetsMap) => {
    setBudgets(newBudgetsMap);
    if (user && !isDemoMode) {
      try {
        const rows = Object.entries(newBudgetsMap).map(([category, limit]) => ({
          user_id: user.id,
          category,
          monthly_limit: limit
        }));
        await supabase.from('budgets').upsert(rows);
      } catch (err) {
        console.log('Error updating budgets in Supabase:', err);
      }
    }
  };

  const handleSeedData = () => {
    if (window.confirm('Load sample expenses and budgets into your view?')) {
      setExpenses(INITIAL_EXPENSES);
      setBudgets(INITIAL_BUDGETS);
    }
  };

  const userDataForModal = user ? {
    name: user.user_metadata?.full_name || user.name || user.email?.split('@')[0] || 'Authenticated User',
    email: user.email || 'user@example.com',
    avatar: (user.user_metadata?.full_name || user.name || user.email || 'US').substring(0, 2).toUpperCase(),
    memberSince: 'Live Supabase Account',
    accountType: isDemoMode ? 'Personal Account Ledger (₹)' : 'Live Supabase User (₹)'
  } : null;

  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      {/* Navigation Header */}
      <Navbar 
        activeTab={activeTab} 
        setActiveTab={setActiveTab} 
        onOpenAddModal={() => { setEditingExpense(null); setIsModalOpen(true); }}
        onSeedData={handleSeedData}
        user={userDataForModal}
        onOpenLogin={() => setIsLoginOpen(true)}
        onOpenAccount={() => setIsAccountOpen(true)}
        theme={theme}
        onToggleTheme={toggleTheme}
      />

      {/* Main Content Area */}
      <main style={{ maxWidth: '1200px', margin: '0 auto', width: '100%', padding: '2rem 1.5rem', flex: 1 }}>
        
        {/* Sticky Live Date & Category Range Filter Header */}
        <DateFilterHeader 
          dateFilterMode={dateFilterMode}
          fromDate={fromDate}
          toDate={toDate}
          selectedCategory={selectedCategory}
          onPresetChange={handlePresetChange}
          onFromDateChange={(d) => { setFromDate(d); setDateFilterMode('custom'); }}
          onToDateChange={(d) => { setToDate(d); setDateFilterMode('custom'); }}
          onCategoryChange={setSelectedCategory}
          filteredCount={filteredExpenses.length}
          totalCount={expenses.length}
        />

        {/* Banner prompt when user is not logged in */}
        {!user && !isDemoMode && (
          <div className="glass-card" style={{ marginBottom: '1.5rem', borderLeft: '4px solid #10B981', background: 'rgba(16, 185, 129, 0.08)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem' }}>
              <div>
                <h3 style={{ fontSize: '1.1rem', margin: 0 }}>Welcome to Emerald Ledger (Personal Finance Manager)</h3>
                <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', margin: '0.2rem 0 0 0' }}>
                  Sign in or create an account to sync live data with Supabase, or open your personal local ledger.
                </p>
              </div>
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                <button onClick={() => setIsLoginOpen(true)} className="btn btn-primary btn-sm">
                  Sign In / Create Account
                </button>
                <button onClick={() => handleLoginSuccess(null, null, true)} className="btn btn-secondary btn-sm">
                  Open Personal Ledger
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'dashboard' && (
          <Dashboard 
            expenses={filteredExpenses} 
            budgets={budgets} 
            theme={theme}
            monthlySalary={monthlySalary}
            onOpenSalaryModal={() => setIsSalaryModalOpen(true)}
            onOpenBudgetEditModal={() => setIsBudgetEditModalOpen(true)}
          />
        )}

        {activeTab === 'expenses' && (
          <Expenses 
            expenses={filteredExpenses} 
            onDeleteExpense={handleDeleteExpense}
            onEditExpense={handleEditExpense}
            onOpenAddModal={() => { setEditingExpense(null); setIsModalOpen(true); }}
          />
        )}

        {activeTab === 'budgets' && (
          <Budgets 
            expenses={filteredExpenses} 
            budgets={budgets} 
            onUpdateBudget={handleUpdateBudget}
          />
        )}

        {activeTab === 'analytics' && (
          <Analytics 
            expenses={expenses}
            filteredExpenses={filteredExpenses}
            budgets={budgets} 
            fromDate={fromDate}
            toDate={toDate}
            dateFilterMode={dateFilterMode}
            onPresetChange={handlePresetChange}
            onFromDateChange={(d) => { setFromDate(d); setDateFilterMode('custom'); }}
            onToDateChange={(d) => { setToDate(d); setDateFilterMode('custom'); }}
            onSeedData={handleSeedData}
          />
        )}
      </main>

      {/* Footer */}
      <footer style={{
        borderTop: '1px solid var(--border-color)',
        padding: '1.25rem',
        textAlign: 'center',
        color: 'var(--text-muted)',
        fontSize: '0.8rem',
        marginTop: 'auto',
        background: 'var(--bg-card)'
      }}>
        Emerald Ledger — Smart Expense Tracker (INR ₹) • {user ? `Signed in as ${user.email} (Live Supabase Mode)` : 'Guest Mode'}
      </footer>

      {/* Modals */}
      <ExpenseModal 
        isOpen={isModalOpen} 
        onClose={() => setIsModalOpen(false)}
        onSave={handleSaveExpense}
        editingExpense={editingExpense}
      />

      <LoginModal 
        isOpen={isLoginOpen}
        onClose={() => setIsLoginOpen(false)}
        onLoginSuccess={handleLoginSuccess}
      />

      <UserAccountModal 
        isOpen={isAccountOpen}
        onClose={() => setIsAccountOpen(false)}
        user={userDataForModal}
        expenses={expenses}
        onLogout={handleLogout}
      />

      {/* Automatic Budget Alert Ring Pop-up Modal */}
      <BudgetAlertModal 
        isOpen={isBudgetAlertOpen}
        onClose={() => setIsBudgetAlertOpen(false)}
        alerts={activeAlerts}
        onViewBudgets={() => setActiveTab('budgets')}
      />

      {/* Monthly Salary Modal */}
      <SalaryModal 
        isOpen={isSalaryModalOpen}
        onClose={() => setIsSalaryModalOpen(false)}
        currentSalary={monthlySalary}
        onSaveSalary={(newSalary) => setMonthlySalary(newSalary)}
      />

      {/* All Category Budgets Edit Modal */}
      <BudgetEditModal 
        isOpen={isBudgetEditModalOpen}
        onClose={() => setIsBudgetEditModalOpen(false)}
        budgets={budgets}
        onSaveBudgets={handleSaveAllBudgets}
      />
    </div>
  );
}
