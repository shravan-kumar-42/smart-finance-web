import React from 'react';
import { IndianRupee, TrendingUp, AlertTriangle, ShieldCheck, PieChart as PieIcon, BarChart3, Sparkles, Wallet, PiggyBank, Edit3, Target } from 'lucide-react';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';
import CustomChartBuilder from './CustomChartBuilder';

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title);

export const formatINR = (val) => {
  return '₹' + Number(val).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
};

export default function Dashboard({ expenses, budgets, theme, monthlySalary, onOpenSalaryModal, onOpenBudgetEditModal }) {
  // Calculate Totals
  const totalExpense = expenses.reduce((sum, item) => sum + Number(item.amount), 0);
  const totalBudget = Object.values(budgets).reduce((sum, val) => sum + Number(val), 0);
  
  // Net Savings & Savings Rate
  const salary = Number(monthlySalary) || 65000;
  const netSavings = salary - totalExpense;
  const savingsRate = salary > 0 ? (netSavings / salary) * 100 : 0;
  const salaryUsedPct = salary > 0 ? (totalExpense / salary) * 100 : 0;

  // Category totals mapping
  const categoryTotals = {};
  expenses.forEach(item => {
    categoryTotals[item.category] = (categoryTotals[item.category] || 0) + Number(item.amount);
  });

  // Find top spending category
  let topCategory = 'None';
  let topCategoryAmount = 0;
  Object.entries(categoryTotals).forEach(([cat, amount]) => {
    if (amount > topCategoryAmount) {
      topCategoryAmount = amount;
      topCategory = cat;
    }
  });

  // Check budget alerts
  const budgetAlerts = [];
  Object.entries(budgets).forEach(([category, limit]) => {
    const spent = categoryTotals[category] || 0;
    const ratio = limit > 0 ? (spent / limit) * 100 : 0;
    if (ratio >= 100) {
      budgetAlerts.push({ category, spent, limit, status: 'exceeded' });
    } else if (ratio >= 80) {
      budgetAlerts.push({ category, spent, limit, status: 'warning' });
    }
  });

  const chartTextColor = theme === 'dark' ? '#94A3B8' : '#475569';
  const chartBorderColor = theme === 'dark' ? '#1E293B' : '#FFFFFF';
  const gridColor = theme === 'dark' ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.05)';

  // Chart Data: Category Breakdown (Pie Chart)
  const pieCategories = Object.keys(categoryTotals);
  const pieAmounts = Object.values(categoryTotals);
  const pieColors = [
    '#10B981', '#6366F1', '#06B6D4', '#EC4899', 
    '#F59E0B', '#8B5CF6', '#3B82F6', '#EF4444',
    '#14B8A6', '#F97316', '#84CC16', '#64748B'
  ];

  const pieData = {
    labels: pieCategories,
    datasets: [
      {
        data: pieAmounts,
        backgroundColor: pieColors,
        borderColor: chartBorderColor,
        borderWidth: 2,
      },
    ],
  };

  const pieOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
        labels: { color: chartTextColor, font: { family: 'Inter', size: 11 } }
      },
      tooltip: {
        callbacks: {
          label: (context) => ` ₹${context.parsed.toLocaleString('en-IN', { minimumFractionDigits: 2 })}`
        }
      }
    }
  };

  // Chart Data: Category Comparison (Bar Chart)
  const barData = {
    labels: Object.keys(budgets),
    datasets: [
      {
        label: 'Spent (₹)',
        data: Object.keys(budgets).map(cat => categoryTotals[cat] || 0),
        backgroundColor: '#10B981',
        borderRadius: 6,
      },
      {
        label: 'Budget (₹)',
        data: Object.values(budgets),
        backgroundColor: theme === 'dark' ? 'rgba(255, 255, 255, 0.1)' : 'rgba(0, 0, 0, 0.08)',
        borderRadius: 6,
      }
    ]
  };

  const barOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
        labels: { color: chartTextColor, font: { family: 'Inter' } }
      },
      tooltip: {
        callbacks: {
          label: (context) => ` ${context.dataset.label}: ₹${context.parsed.y.toLocaleString('en-IN')}`
        }
      }
    },
    scales: {
      x: { ticks: { color: chartTextColor, font: { size: 10 } }, grid: { display: false } },
      y: { ticks: { color: chartTextColor }, grid: { color: gridColor } }
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      
      {/* Overview Stat Cards */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
        gap: '1rem'
      }}>
        
        {/* Monthly Salary / Income */}
        <div className="glass-card" style={{ borderLeft: '4px solid #10B981' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.4rem' }}>
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontWeight: 600 }}>Monthly Salary</span>
            <button 
              onClick={onOpenSalaryModal}
              className="btn btn-secondary btn-sm"
              style={{ padding: '0.2rem 0.5rem', fontSize: '0.75rem' }}
              title="Edit Salary"
            >
              <Edit3 size={12} /> Edit
            </button>
          </div>
          <h2 style={{ fontSize: '1.5rem', color: '#10B981' }}>{formatINR(salary)}</h2>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Income Baseline</span>
        </div>

        {/* Monthly Budget Total */}
        <div className="glass-card" style={{ borderLeft: '4px solid #6366F1' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.4rem' }}>
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontWeight: 600 }}>Total Budget Limit</span>
            <button 
              onClick={onOpenBudgetEditModal}
              className="btn btn-secondary btn-sm"
              style={{ padding: '0.2rem 0.5rem', fontSize: '0.75rem' }}
              title="Edit Budget Limits"
            >
              <Edit3 size={12} /> Edit
            </button>
          </div>
          <h2 style={{ fontSize: '1.5rem', color: '#6366F1' }}>{formatINR(totalBudget)}</h2>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Configured Monthly Cap</span>
        </div>

        {/* Total Expenses */}
        <div className="glass-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.4rem' }}>
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontWeight: 600 }}>Total Spent</span>
            <div style={{ background: 'rgba(239, 68, 68, 0.12)', padding: '0.4rem', borderRadius: '8px' }}>
              <TrendingUp size={18} color="#EF4444" />
            </div>
          </div>
          <h2 style={{ fontSize: '1.5rem', color: 'var(--text-main)' }}>{formatINR(totalExpense)}</h2>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{salaryUsedPct.toFixed(1)}% of salary spent</span>
        </div>

        {/* Net Savings & Savings Rate */}
        <div className="glass-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.4rem' }}>
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontWeight: 600 }}>Net Savings</span>
            <div style={{ background: 'rgba(99, 102, 241, 0.12)', padding: '0.4rem', borderRadius: '8px' }}>
              <PiggyBank size={18} color="#6366F1" />
            </div>
          </div>
          <h2 style={{ fontSize: '1.5rem', color: netSavings >= 0 ? '#10B981' : '#EF4444' }}>
            {formatINR(netSavings)}
          </h2>
          <span style={{ fontSize: '0.75rem', color: savingsRate >= 20 ? '#10B981' : '#F59E0B', fontWeight: 600 }}>
            {savingsRate.toFixed(1)}% Savings Rate
          </span>
        </div>

        {/* Budget Health */}
        <div className="glass-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.4rem' }}>
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontWeight: 600 }}>Budget Health</span>
            <div style={{ background: budgetAlerts.length > 0 ? 'rgba(245, 158, 11, 0.12)' : 'rgba(16, 185, 129, 0.12)', padding: '0.4rem', borderRadius: '8px' }}>
              {budgetAlerts.length > 0 ? <AlertTriangle size={18} color="#F59E0B" /> : <ShieldCheck size={18} color="#10B981" />}
            </div>
          </div>
          <h2 style={{ fontSize: '1.35rem', color: budgetAlerts.length > 0 ? '#D97706' : '#10B981' }}>
            {budgetAlerts.length > 0 ? `${budgetAlerts.length} Alert(s)` : 'Healthy'}
          </h2>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
            {budgetAlerts.length > 0 ? 'Review limits' : 'All topics within limits'}
          </span>
        </div>
      </div>

      {/* Salary Utilization Progress Bar */}
      <div className="glass-card" style={{ padding: '1rem 1.25rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem', fontSize: '0.88rem' }}>
          <span style={{ fontWeight: 600, color: 'var(--text-main)', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
            <Wallet size={16} color="#10B981" /> Salary Utilization Progress
          </span>
          <span style={{ color: 'var(--text-muted)', fontSize: '0.82rem' }}>
            Spent <strong>{formatINR(totalExpense)}</strong> of <strong>{formatINR(salary)}</strong> ({salaryUsedPct.toFixed(1)}%)
          </span>
        </div>
        <div style={{
          height: '10px',
          background: 'var(--bg-subtle)',
          borderRadius: '5px',
          overflow: 'hidden',
          border: '1px solid var(--border-color)'
        }}>
          <div style={{
            height: '100%',
            width: `${Math.min(salaryUsedPct, 100)}%`,
            background: salaryUsedPct > 90 ? '#EF4444' : salaryUsedPct > 75 ? '#F59E0B' : '#10B981',
            borderRadius: '5px',
            transition: 'width 0.4s ease-out'
          }} />
        </div>
      </div>

      {/* AI Smart Insights & Budget Alerts */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '1rem' }}>
        
        {/* AI Insight Box */}
        <div className="glass-card" style={{ borderLeft: '4px solid #10B981' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.75rem' }}>
            <Sparkles size={18} color="#10B981" />
            <h3 style={{ fontSize: '1rem', margin: 0, color: 'var(--text-main)' }}>Smart Financial Insights</h3>
          </div>
          <p style={{ fontSize: '0.88rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
            {topCategory !== 'None' ? (
              <>
                Your highest spending topic is currently <strong>{topCategory}</strong> ({formatINR(topCategoryAmount)}). 
                {savingsRate >= 20 
                  ? ` Excellent job maintaining a ${savingsRate.toFixed(1)}% net savings rate!`
                  : ` Your savings rate is ${savingsRate.toFixed(1)}%. Aim to save at least 20% of your monthly salary.`}
              </>
            ) : (
              'Start adding expenses across topics to generate AI-powered spending recommendations!'
            )}
          </p>
        </div>

        {/* Budget Alert Banner */}
        {budgetAlerts.length > 0 ? (
          <div className="glass-card" style={{ borderLeft: '4px solid #F59E0B', background: 'rgba(245, 158, 11, 0.08)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.75rem' }}>
              <AlertTriangle size={18} color="#F59E0B" />
              <h3 style={{ fontSize: '1rem', color: '#D97706', margin: 0 }}>Active Topic Budget Alerts</h3>
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
              {budgetAlerts.map(alert => (
                <div key={alert.category} style={{ fontSize: '0.85rem', display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ color: 'var(--text-main)' }}>{alert.category}:</span>
                  <span style={{ fontWeight: 600, color: alert.status === 'exceeded' ? '#EF4444' : '#D97706' }}>
                    {formatINR(alert.spent)} / {formatINR(alert.limit)} ({((alert.spent / alert.limit) * 100).toFixed(0)}%)
                  </span>
                </div>
              ))}
            </div>
          </div>
        ) : (
          <div className="glass-card" style={{ borderLeft: '4px solid #10B981', background: 'rgba(16, 185, 129, 0.08)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
              <ShieldCheck size={18} color="#10B981" />
              <h3 style={{ fontSize: '1rem', color: '#10B981', margin: 0 }}>Great Job!</h3>
            </div>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
              All your expense topics are currently within your configured budget limits. Keep up the financial discipline!
            </p>
          </div>
        )}
      </div>

      {/* Interactive Charts Section */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '1.5rem' }}>
        
        {/* Category Breakdown (Pie Chart) */}
        <div className="glass-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1rem' }}>
            <PieIcon size={18} color="#10B981" />
            <h3 style={{ fontSize: '1.05rem', margin: 0, color: 'var(--text-main)' }}>Expense Distribution across Topics</h3>
          </div>
          {pieCategories.length > 0 ? (
            <div style={{ maxHeight: '280px', display: 'flex', justifyContent: 'center' }}>
              <Pie data={pieData} options={pieOptions} />
            </div>
          ) : (
            <div style={{ padding: '2rem', textAlign: 'center', color: 'var(--text-muted)' }}>No expense data to chart yet.</div>
          )}
        </div>

        {/* Budget vs Actual Spending (Bar Chart) */}
        <div className="glass-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1rem' }}>
            <BarChart3 size={18} color="#6366F1" />
            <h3 style={{ fontSize: '1.05rem', margin: 0, color: 'var(--text-main)' }}>Spent vs. Topic Budget</h3>
          </div>
          <div style={{ maxHeight: '280px' }}>
            <Bar data={barData} options={barOptions} />
          </div>
        </div>

      </div>

      {/* Interactive Custom Axis Graph Builder */}
      <CustomChartBuilder expenses={expenses} theme={theme} />

    </div>
  );
}
