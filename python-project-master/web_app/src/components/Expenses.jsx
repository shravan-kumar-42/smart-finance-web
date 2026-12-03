import React, { useState } from 'react';
import { Search, Filter, Trash2, Edit2, Plus, Calendar, Tag, CreditCard } from 'lucide-react';
import { CATEGORIES } from '../initialData';
import { formatINR } from './Dashboard';

export default function Expenses({ expenses, onDeleteExpense, onEditExpense, onOpenAddModal }) {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [sortBy, setSortBy] = useState('date-desc');

  // Filter expenses
  let filtered = expenses.filter(item => {
    const matchesSearch = item.description.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          item.category.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          item.paymentMethod.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCat = selectedCategory === 'All' || item.category === selectedCategory;
    return matchesSearch && matchesCat;
  });

  // Sort expenses
  filtered.sort((a, b) => {
    if (sortBy === 'date-desc') return new Date(b.date) - new Date(a.date);
    if (sortBy === 'date-asc') return new Date(a.date) - new Date(b.date);
    if (sortBy === 'amount-desc') return b.amount - a.amount;
    if (sortBy === 'amount-asc') return a.amount - b.amount;
    return 0;
  });

  // Category badge colors
  const getCategoryBadgeClass = (category) => {
    switch (category) {
      case 'Food & Dining': return 'badge-emerald';
      case 'Housing & Utilities': return 'badge-indigo';
      case 'Transportation': return 'badge-cyan';
      case 'Shopping & Personal': return 'badge-rose';
      case 'Entertainment & Leisure': return 'badge-amber';
      default: return 'badge-cyan';
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
      
      {/* Search & Filter Header Bar */}
      <div className="glass-card" style={{ padding: '1rem' }}>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
          gap: '1rem',
          alignItems: 'center'
        }}>
          {/* Search Box */}
          <div style={{ position: 'relative' }}>
            <Search size={18} color="#94a3b8" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
            <input 
              type="text"
              placeholder="Search description or category..."
              className="input"
              style={{ paddingLeft: '2.5rem' }}
              value={searchTerm}
              onChange={e => setSearchTerm(e.target.value)}
            />
          </div>

          {/* Category Filter */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Filter size={18} color="#94a3b8" />
            <select 
              className="select"
              value={selectedCategory}
              onChange={e => setSelectedCategory(e.target.value)}
            >
              <option value="All">All Categories</option>
              {CATEGORIES.map(cat => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
          </div>

          {/* Sort By */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <select 
              className="select"
              value={sortBy}
              onChange={e => setSortBy(e.target.value)}
            >
              <option value="date-desc">Newest Date First</option>
              <option value="date-asc">Oldest Date First</option>
              <option value="amount-desc">Highest Amount (₹)</option>
              <option value="amount-asc">Lowest Amount (₹)</option>
            </select>
          </div>

          {/* Quick Add Button */}
          <button onClick={onOpenAddModal} className="btn btn-primary">
            <Plus size={16} /> New Expense
          </button>
        </div>
      </div>

      {/* Expenses Table */}
      <div className="glass-card" style={{ padding: 0, overflow: 'hidden' }}>
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th><Calendar size={14} style={{ verticalAlign: 'middle', marginRight: '4px' }} /> Date</th>
                <th><Tag size={14} style={{ verticalAlign: 'middle', marginRight: '4px' }} /> Category</th>
                <th>Description</th>
                <th><CreditCard size={14} style={{ verticalAlign: 'middle', marginRight: '4px' }} /> Method</th>
                <th style={{ textAlign: 'right' }}>Amount</th>
                <th style={{ textAlign: 'center' }}>Actions</th>
              </tr>
            </thead>
            <tbody>
              {filtered.length > 0 ? (
                filtered.map(item => (
                  <tr key={item.id}>
                    <td style={{ color: '#cbd5e1', fontWeight: 500 }}>{item.date}</td>
                    <td>
                      <span className={`badge ${getCategoryBadgeClass(item.category)}`}>
                        {item.category}
                      </span>
                    </td>
                    <td style={{ color: '#f8fafc' }}>{item.description}</td>
                    <td style={{ color: '#94a3b8', fontSize: '0.85rem' }}>{item.paymentMethod}</td>
                    <td style={{ textAlign: 'right', fontWeight: 700, color: '#34d399', fontSize: '1rem' }}>
                      {formatINR(item.amount)}
                    </td>
                    <td style={{ textAlign: 'center' }}>
                      <div style={{ display: 'flex', justifyContent: 'center', gap: '0.35rem' }}>
                        <button 
                          onClick={() => onEditExpense(item)}
                          className="btn btn-secondary btn-sm"
                          title="Edit Expense"
                        >
                          <Edit2 size={14} color="#38bdf8" />
                        </button>
                        <button 
                          onClick={() => onDeleteExpense(item.id)}
                          className="btn btn-danger btn-sm"
                          title="Delete Expense"
                        >
                          <Trash2 size={14} />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="6" style={{ textAlign: 'center', padding: '3rem', color: '#94a3b8' }}>
                    No expenses found matching your filter criteria.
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
