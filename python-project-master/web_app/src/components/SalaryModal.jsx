import React, { useState } from 'react';
import { X, Check, IndianRupee, Wallet } from 'lucide-react';

export default function SalaryModal({ isOpen, onClose, currentSalary, onSaveSalary }) {
  const [salaryInput, setSalaryInput] = useState(currentSalary || 65000);

  if (!isOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (Number(salaryInput) <= 0) return;
    onSaveSalary(parseFloat(salaryInput));
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content" style={{ maxWidth: '420px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <div style={{ background: 'rgba(16, 185, 129, 0.15)', padding: '0.45rem', borderRadius: '8px' }}>
              <Wallet size={20} color="#10B981" />
            </div>
            <h2 style={{ fontSize: '1.2rem', margin: 0, color: 'var(--text-main)' }}>
              Edit Monthly Salary
            </h2>
          </div>
          <button onClick={onClose} style={{ background: 'none', border: 'none', color: 'var(--text-muted)', cursor: 'pointer' }}>
            <X size={20} />
          </button>
        </div>

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          <div>
            <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
              Monthly Income / Salary (₹)
            </label>
            <div style={{ position: 'relative' }}>
              <IndianRupee size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
              <input 
                type="number" 
                step="500"
                required
                placeholder="65000"
                className="input"
                style={{ paddingLeft: '2.5rem', fontSize: '1.1rem', fontWeight: 600 }}
                value={salaryInput}
                onChange={e => setSalaryInput(e.target.value)}
              />
            </div>
            <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)', display: 'block', marginTop: '0.4rem' }}>
              Used to calculate net savings rate and monthly financial headroom.
            </span>
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '0.5rem' }}>
            <button type="button" onClick={onClose} className="btn btn-secondary">
              Cancel
            </button>
            <button type="submit" className="btn btn-primary">
              <Check size={16} /> Save Monthly Salary
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
