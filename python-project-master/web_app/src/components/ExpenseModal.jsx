import React, { useState, useEffect } from 'react';
import { X, Check } from 'lucide-react';
import { CATEGORIES, PAYMENT_METHODS } from '../initialData';

export default function ExpenseModal({ isOpen, onClose, onSave, editingExpense }) {
  const [formData, setFormData] = useState({
    date: new Date().toISOString().split('T')[0],
    category: CATEGORIES[0],
    amount: '',
    description: '',
    paymentMethod: PAYMENT_METHODS[0]
  });

  useEffect(() => {
    if (editingExpense) {
      setFormData({
        date: editingExpense.date || new Date().toISOString().split('T')[0],
        category: editingExpense.category || CATEGORIES[0],
        amount: editingExpense.amount || '',
        description: editingExpense.description || '',
        paymentMethod: editingExpense.paymentMethod || PAYMENT_METHODS[0]
      });
    } else {
      setFormData({
        date: new Date().toISOString().split('T')[0],
        category: CATEGORIES[0],
        amount: '',
        description: '',
        paymentMethod: PAYMENT_METHODS[0]
      });
    }
  }, [editingExpense, isOpen]);

  if (!isOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.amount || Number(formData.amount) <= 0) return;
    
    onSave({
      id: editingExpense ? editingExpense.id : `exp-${Date.now()}`,
      ...formData,
      amount: parseFloat(formData.amount)
    });
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
          <h2 style={{ fontSize: '1.25rem', margin: 0 }}>
            {editingExpense ? 'Edit Expense' : 'Add New Expense'}
          </h2>
          <button 
            onClick={onClose} 
            style={{ background: 'none', border: 'none', color: '#94a3b8', cursor: 'pointer' }}
          >
            <X size={20} />
          </button>
        </div>

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          <div>
            <label style={{ display: 'block', fontSize: '0.85rem', color: '#94a3b8', marginBottom: '0.35rem' }}>
              Amount (₹)
            </label>
            <input 
              type="number" 
              step="0.01" 
              required
              placeholder="0.00"
              className="input"
              value={formData.amount}
              onChange={e => setFormData({ ...formData, amount: e.target.value })}
            />
          </div>

          <div>
            <label style={{ display: 'block', fontSize: '0.85rem', color: '#94a3b8', marginBottom: '0.35rem' }}>
              Category
            </label>
            <select 
              className="select"
              value={formData.category}
              onChange={e => setFormData({ ...formData, category: e.target.value })}
            >
              {CATEGORIES.map(cat => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
          </div>

          <div>
            <label style={{ display: 'block', fontSize: '0.85rem', color: '#94a3b8', marginBottom: '0.35rem' }}>
              Description / Notes
            </label>
            <input 
              type="text" 
              placeholder="What was this expense for?"
              className="input"
              value={formData.description}
              onChange={e => setFormData({ ...formData, description: e.target.value })}
            />
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', color: '#94a3b8', marginBottom: '0.35rem' }}>
                Date
              </label>
              <input 
                type="date" 
                required
                className="input"
                value={formData.date}
                onChange={e => setFormData({ ...formData, date: e.target.value })}
              />
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', color: '#94a3b8', marginBottom: '0.35rem' }}>
                Payment Method
              </label>
              <select 
                className="select"
                value={formData.paymentMethod}
                onChange={e => setFormData({ ...formData, paymentMethod: e.target.value })}
              >
                {PAYMENT_METHODS.map(method => (
                  <option key={method} value={method}>{method}</option>
                ))}
              </select>
            </div>
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '1rem' }}>
            <button type="button" onClick={onClose} className="btn btn-secondary">
              Cancel
            </button>
            <button type="submit" className="btn btn-primary">
              <Check size={16} /> {editingExpense ? 'Update Expense' : 'Save Expense'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
