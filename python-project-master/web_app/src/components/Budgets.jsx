import React, { useState } from 'react';
import { Target, AlertTriangle, CheckCircle, Edit3, Check } from 'lucide-react';
import { CATEGORIES } from '../initialData';
import { formatINR } from './Dashboard';

export default function Budgets({ expenses, budgets, onUpdateBudget }) {
  const [editingCategory, setEditingCategory] = useState(null);
  const [editLimit, setEditLimit] = useState('');

  // Compute total spent per category
  const categorySpent = {};
  expenses.forEach(item => {
    categorySpent[item.category] = (categorySpent[item.category] || 0) + Number(item.amount);
  });

  const handleStartEdit = (category, currentLimit) => {
    setEditingCategory(category);
    setEditLimit(currentLimit);
  };

  const handleSaveEdit = (category) => {
    if (!editLimit || Number(editLimit) < 0) return;
    onUpdateBudget(category, parseFloat(editLimit));
    setEditingCategory(null);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      
      {/* Header Summary */}
      <div className="glass-card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h2 style={{ fontSize: '1.25rem', display: 'flex', alignItems: 'center', gap: '0.5rem', margin: 0 }}>
            <Target color="#10b981" size={24} /> Category Monthly Budgets (₹)
          </h2>
          <p style={{ fontSize: '0.85rem', color: '#94a3b8', margin: '0.25rem 0 0 0' }}>
            Set monthly spending limits in Indian Rupees (₹) to receive real-time warnings (80%) and alerts (100%).
          </p>
        </div>
      </div>

      {/* Grid of Category Budgets */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))',
        gap: '1.25rem'
      }}>
        {CATEGORIES.map(category => {
          const limit = budgets[category] || 0;
          const spent = categorySpent[category] || 0;
          const ratio = limit > 0 ? (spent / limit) * 100 : 0;
          
          let progressColor = '#10b981'; // Green
          let statusBadge = <span className="badge badge-emerald"><CheckCircle size={12} style={{ marginRight: 4 }} /> On Track</span>;
          
          if (ratio >= 100) {
            progressColor = '#f43f5e'; // Red
            statusBadge = <span className="badge badge-rose"><AlertTriangle size={12} style={{ marginRight: 4 }} /> Exceeded</span>;
          } else if (ratio >= 80) {
            progressColor = '#f59e0b'; // Yellow
            statusBadge = <span className="badge badge-amber"><AlertTriangle size={12} style={{ marginRight: 4 }} /> 80% Warning</span>;
          }

          return (
            <div key={category} className="glass-card" style={{ position: 'relative' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '1rem' }}>
                <div>
                  <h3 style={{ fontSize: '1.05rem', margin: '0 0 0.25rem 0' }}>{category}</h3>
                  {statusBadge}
                </div>

                {editingCategory === category ? (
                  <div style={{ display: 'flex', gap: '0.35rem' }}>
                    <input 
                      type="number"
                      className="input"
                      style={{ width: '110px', padding: '0.25rem 0.5rem', fontSize: '0.85rem' }}
                      value={editLimit}
                      onChange={e => setEditLimit(e.target.value)}
                    />
                    <button 
                      onClick={() => handleSaveEdit(category)} 
                      className="btn btn-primary btn-sm"
                    >
                      <Check size={14} />
                    </button>
                  </div>
                ) : (
                  <button 
                    onClick={() => handleStartEdit(category, limit)} 
                    className="btn btn-secondary btn-sm"
                    title="Edit Budget Limit"
                  >
                    <Edit3 size={14} color="#94a3b8" /> Edit
                  </button>
                )}
              </div>

              {/* Numbers */}
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.88rem', marginBottom: '0.5rem' }}>
                <span style={{ color: '#94a3b8' }}>Spent: <strong style={{ color: '#ffffff' }}>{formatINR(spent)}</strong></span>
                <span style={{ color: '#94a3b8' }}>Limit: <strong style={{ color: '#ffffff' }}>{formatINR(limit)}</strong></span>
              </div>

              {/* Progress Bar Container */}
              <div style={{
                height: '10px',
                background: 'rgba(15, 23, 42, 0.8)',
                borderRadius: '5px',
                overflow: 'hidden',
                position: 'relative',
                border: '1px solid rgba(255, 255, 255, 0.05)'
              }}>
                <div style={{
                  height: '100%',
                  width: `${Math.min(ratio, 100)}%`,
                  background: progressColor,
                  borderRadius: '5px',
                  transition: 'width 0.4s ease-out'
                }} />
              </div>

              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: '#94a3b8', marginTop: '0.4rem' }}>
                <span>{ratio.toFixed(0)}% used</span>
                <span>{limit - spent > 0 ? `${formatINR(limit - spent)} remaining` : `${formatINR(Math.abs(limit - spent))} over limit`}</span>
              </div>
            </div>
          );
        })}
      </div>

    </div>
  );
}
