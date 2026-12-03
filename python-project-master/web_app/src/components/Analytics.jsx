import React from 'react';
import { Download, Printer, RefreshCw, FileSpreadsheet, FileText, CheckCircle2, Calendar } from 'lucide-react';
import { formatINR } from './Dashboard';
import CustomChartBuilder from './CustomChartBuilder';

export default function Analytics({ 
  expenses, 
  filteredExpenses, 
  budgets, 
  fromDate, 
  toDate, 
  dateFilterMode, 
  onPresetChange, 
  onFromDateChange, 
  onToDateChange, 
  onSeedData 
}) {
  const totalFilteredExpense = filteredExpenses.reduce((sum, item) => sum + Number(item.amount), 0);

  // Category totals for filtered range
  const categoryTotals = {};
  filteredExpenses.forEach(item => {
    categoryTotals[item.category] = (categoryTotals[item.category] || 0) + Number(item.amount);
  });

  // Calculate days count
  const d1 = new Date(fromDate);
  const d2 = new Date(toDate);
  const diffDays = Math.max(1, Math.ceil(Math.abs(d2 - d1) / (1000 * 60 * 60 * 24)) + 1);
  const dailyAverage = totalFilteredExpense / diffDays;

  // Export Filtered CSV function
  const exportCSV = () => {
    const headers = ['ID', 'Date', 'Category', 'Description', 'Payment Method', 'Amount (INR)'];
    const rows = filteredExpenses.map(e => [
      e.id,
      e.date,
      `"${e.category}"`,
      `"${e.description.replace(/"/g, '""')}"`,
      `"${e.paymentMethod || 'Cash'}"`,
      e.amount.toFixed(2)
    ]);
    const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `Expense_Report_${fromDate}_to_${toDate}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Export Data JSON
  const exportJSON = () => {
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify({ fromDate, toDate, expenses: filteredExpenses }, null, 2));
    const downloadAnchor = document.createElement('a');
    downloadAnchor.setAttribute("href", dataStr);
    downloadAnchor.setAttribute("download", `Expense_Report_${fromDate}_to_${toDate}.json`);
    document.body.appendChild(downloadAnchor);
    downloadAnchor.click();
    downloadAnchor.remove();
  };

  // Print Filtered Report
  const printReport = () => {
    window.print();
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      
      {/* Date Range Summary Metrics */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
        gap: '1rem'
      }}>
        <div className="glass-card">
          <span style={{ color: 'var(--text-muted)', fontSize: '0.82rem' }}>Date Range Total</span>
          <h3 style={{ fontSize: '1.5rem', color: '#10B981', margin: '0.3rem 0' }}>{formatINR(totalFilteredExpense)}</h3>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{filteredExpenses.length} transactions</span>
        </div>

        <div className="glass-card">
          <span style={{ color: 'var(--text-muted)', fontSize: '0.82rem' }}>Daily Average</span>
          <h3 style={{ fontSize: '1.5rem', color: '#6366F1', margin: '0.3rem 0' }}>{formatINR(dailyAverage)}</h3>
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>over {diffDays} day(s)</span>
        </div>

        <div className="glass-card">
          <span style={{ color: 'var(--text-muted)', fontSize: '0.82rem' }}>Selected Period</span>
          <h3 style={{ fontSize: '1.1rem', color: 'var(--text-main)', margin: '0.5rem 0' }}>{fromDate} to {toDate}</h3>
          <span style={{ fontSize: '0.75rem', color: '#10B981', fontWeight: 600 }}>Active Filter</span>
        </div>
      </div>

      {/* Export & Action Bar for Filtered Range */}
      <div className="glass-card">
        <h2 style={{ fontSize: '1.15rem', marginBottom: '0.35rem' }}>Export Date Range Report (₹)</h2>
        <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '1rem' }}>
          Download or print expense records exclusively for the selected range (<strong>{fromDate} to {toDate}</strong>).
        </p>

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.75rem' }}>
          <button onClick={exportCSV} className="btn btn-primary">
            <FileSpreadsheet size={16} /> Download Date Range CSV
          </button>

          <button onClick={printReport} className="btn btn-secondary">
            <Printer size={16} /> Print / Save PDF Report
          </button>

          <button onClick={exportJSON} className="btn btn-secondary">
            <FileText size={16} /> Download JSON Data
          </button>

          <button onClick={onSeedData} className="btn btn-secondary" style={{ marginLeft: 'auto' }}>
            <RefreshCw size={16} color="#f59e0b" /> Reset Sample Data
          </button>
        </div>
      </div>

      {/* Interactive Custom Axis Graph Builder */}
      <div style={{ marginBottom: '1.5rem' }}>
        <CustomChartBuilder expenses={filteredExpenses} theme="dark" />
      </div>

      {/* Printable Report Summary */}
      <div className="glass-card" id="printable-report">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '1rem' }}>
          <div>
            <h3 style={{ fontSize: '1.3rem', margin: 0 }}>Expense Report ({fromDate} to {toDate})</h3>
            <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)', margin: '0.2rem 0 0 0' }}>
              Generated on {new Date().toLocaleDateString('en-IN')} • Filtered Range Summary
            </p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Period Spending</div>
            <div style={{ fontSize: '1.7rem', fontWeight: 700, color: '#10b981' }}>{formatINR(totalFilteredExpense)}</div>
          </div>
        </div>

        {/* Category Breakdown Table for Date Range */}
        <h4 style={{ fontSize: '1rem', color: 'var(--text-main)', marginBottom: '0.75rem' }}>Category Breakdown for Selected Period</h4>
        <div className="table-container" style={{ marginBottom: '1.5rem' }}>
          <table className="table">
            <thead>
              <tr>
                <th>Category Name</th>
                <th>Monthly Budget</th>
                <th>Period Spent</th>
                <th>Percentage of Period</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {Object.keys(budgets).map(category => {
                const spent = categoryTotals[category] || 0;
                const limit = budgets[category] || 0;
                const pct = totalFilteredExpense > 0 ? (spent / totalFilteredExpense) * 100 : 0;
                
                return (
                  <tr key={category}>
                    <td style={{ fontWeight: 600 }}>{category}</td>
                    <td style={{ color: 'var(--text-muted)' }}>{formatINR(limit)}</td>
                    <td style={{ color: 'var(--text-main)', fontWeight: 600 }}>{formatINR(spent)}</td>
                    <td style={{ color: '#06b6d4' }}>{pct.toFixed(1)}%</td>
                    <td>
                      {spent > limit ? (
                        <span className="badge badge-rose">Over Budget</span>
                      ) : (
                        <span className="badge badge-emerald"><CheckCircle2 size={12} style={{ marginRight: 2 }} /> OK</span>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {/* Detailed Transactions List for Date Range */}
        <h4 style={{ fontSize: '1rem', color: 'var(--text-main)', marginBottom: '0.75rem' }}>Transactions List ({filteredExpenses.length} Entries)</h4>
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Category</th>
                <th>Description</th>
                <th>Payment Method</th>
                <th style={{ textAlign: 'right' }}>Amount (₹)</th>
              </tr>
            </thead>
            <tbody>
              {filteredExpenses.length > 0 ? (
                filteredExpenses.map(exp => (
                  <tr key={exp.id}>
                    <td>{exp.date}</td>
                    <td><span className="badge badge-emerald">{exp.category}</span></td>
                    <td>{exp.description}</td>
                    <td>{exp.paymentMethod || 'Cash'}</td>
                    <td style={{ textAlign: 'right', fontWeight: 600 }}>{formatINR(exp.amount)}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5" style={{ textAlign: 'center', color: 'var(--text-muted)', padding: '1.5rem' }}>
                    No transactions found for the selected date range ({fromDate} to {toDate}).
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

    </div>
  );
}
