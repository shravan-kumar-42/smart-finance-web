import React, { useState, useEffect } from 'react';
import { X, Check, Target, IndianRupee } from 'lucide-react';
import { CATEGORIES } from '../initialData';

export default function BudgetEditModal({ isOpen, onClose, budgets, onSaveBudgets }) {
  const [budgetMap, setBudgetMap] = useState({ ...budgets });

  useEffect(() => {
    setBudgetMap({ ...budgets });
  }, [budgets, isOpen]);

  if (!isOpen) return null;

  const handleChange = (category, val) => {
    setBudgetMap({
      ...budgetMap,
      [category]: parseFloat(val) || 0
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSaveBudgets(budgetMap);
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content" style={{ maxWidth: '520px', maxHeight: '85vh', display: 'flex', flexDirection: 'column' }}>
        
        {/* Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <div style={{ background: 'rgba(99, 102, 241, 0.15)', padding: '0.45rem', borderRadius: '8px' }}>
              <Target size={20} color="#6366F1" />
            </div>
            <h2 style={{ fontSize: '1.2rem', margin: 0, color: 'var(--text-main)' }}>
              Edit Monthly Category Budgets (₹)
            </h2>
          </div>
          <button onClick={onClose} style={{ background: 'none', border: 'none', color: 'var(--text-muted)', cursor: 'pointer' }}>
            <X size={20} />
          </button>
        </div>

        {/* Category Budget Inputs */}
        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem', overflowY: 'auto', flex: 1, paddingRight: '0.35rem' }}>
          {CATEGORIES.map(category => (
            <div key={category} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: 'var(--bg-subtle)', padding: '0.65rem 0.85rem', borderRadius: '10px' }}>
              <span style={{ fontSize: '0.88rem', fontWeight: 600, color: 'var(--text-main)' }}>
                {category}
              </span>
              <div style={{ position: 'relative', width: '130px' }}>
                <IndianRupee size={14} color="var(--text-muted)" style={{ position: 'absolute', left: '0.6rem', top: '50%', transform: 'translateY(-50%)' }} />
                <input 
                  type="number"
                  step="100"
                  className="input"
                  style={{ paddingLeft: '1.8rem', paddingRight: '0.5rem', paddingTop: '0.35rem', paddingBottom: '0.35rem', fontSize: '0.88rem', fontWeight: 600 }}
                  value={budgetMap[category] !== undefined ? budgetMap[category] : 0}
                  onChange={e => handleChange(category, e.target.value)}
                />
              </div>
            </div>
          ))}

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '1rem', paddingTop: '0.75rem', borderTop: '1px solid var(--border-color)' }}>
            <button type="button" onClick={onClose} className="btn btn-secondary">
              Cancel
            </button>
            <button type="submit" className="btn btn-primary">
              <Check size={16} /> Save All Category Budgets
            </button>
          </div>
        </form>

      </div>
    </div>
  );
}
