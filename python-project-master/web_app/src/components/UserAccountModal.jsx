import React from 'react';
import { X, User, Mail, ShieldCheck, Calendar, IndianRupee, LogOut, Award, CheckCircle } from 'lucide-react';
import { formatINR } from './Dashboard';

export default function UserAccountModal({ isOpen, onClose, user, expenses, onLogout }) {
  if (!isOpen || !user) return null;

  const totalSpent = expenses.reduce((sum, item) => sum + Number(item.amount), 0);

  return (
    <div className="modal-overlay">
      <div className="modal-content" style={{ maxWidth: '480px' }}>
        
        {/* Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
          <h2 style={{ fontSize: '1.25rem', margin: 0, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <User color="#10b981" size={20} /> User Account Profile
          </h2>
          <button onClick={onClose} style={{ background: 'none', border: 'none', color: '#94a3b8', cursor: 'pointer' }}>
            <X size={20} />
          </button>
        </div>

        {/* User Profile Card */}
        <div style={{
          background: 'rgba(30, 41, 59, 0.7)',
          border: '1px solid rgba(16, 185, 129, 0.25)',
          borderRadius: '14px',
          padding: '1.25rem',
          marginBottom: '1.25rem',
          display: 'flex',
          alignItems: 'center',
          gap: '1rem'
        }}>
          {/* Avatar Circle */}
          <div style={{
            width: '56px',
            height: '56px',
            borderRadius: '50%',
            background: 'linear-gradient(135deg, #10b981, #059669)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontSize: '1.3rem',
            fontWeight: 700,
            color: '#ffffff',
            boxShadow: '0 0 15px rgba(16, 185, 129, 0.35)'
          }}>
            {user.avatar || 'RS'}
          </div>

          <div>
            <h3 style={{ fontSize: '1.15rem', margin: 0 }}>{user.name}</h3>
            <p style={{ fontSize: '0.85rem', color: '#94a3b8', margin: '0.15rem 0 0.4rem 0', display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
              <Mail size={13} color="#94a3b8" /> {user.email}
            </p>
            <span className="badge badge-emerald">
              <ShieldCheck size={12} style={{ marginRight: 4 }} /> {user.accountType || 'Pro Member (INR ₹)'}
            </span>
          </div>
        </div>

        {/* Account Details Breakdown */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', marginBottom: '1.5rem' }}>
          
          <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.65rem 0.85rem', background: 'rgba(15, 23, 42, 0.6)', borderRadius: '8px', fontSize: '0.88rem' }}>
            <span style={{ color: '#94a3b8', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <Calendar size={15} color="#06b6d4" /> Member Since
            </span>
            <strong style={{ color: '#ffffff' }}>{user.memberSince || 'August 2024'}</strong>
          </div>

          <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.65rem 0.85rem', background: 'rgba(15, 23, 42, 0.6)', borderRadius: '8px', fontSize: '0.88rem' }}>
            <span style={{ color: '#94a3b8', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <IndianRupee size={15} color="#10b981" /> Default Currency
            </span>
            <strong style={{ color: '#34d399' }}>INR (₹ - Indian Rupee)</strong>
          </div>

          <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.65rem 0.85rem', background: 'rgba(15, 23, 42, 0.6)', borderRadius: '8px', fontSize: '0.88rem' }}>
            <span style={{ color: '#94a3b8', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <Award size={15} color="#f59e0b" /> Recorded Transactions
            </span>
            <strong style={{ color: '#ffffff' }}>{expenses.length} Entries</strong>
          </div>

          <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.65rem 0.85rem', background: 'rgba(15, 23, 42, 0.6)', borderRadius: '8px', fontSize: '0.88rem' }}>
            <span style={{ color: '#94a3b8', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <CheckCircle size={15} color="#6366f1" /> Cumulative Account Spending
            </span>
            <strong style={{ color: '#34d399' }}>{formatINR(totalSpent)}</strong>
          </div>

        </div>

        {/* Actions */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <button onClick={onClose} className="btn btn-secondary">
            Close
          </button>
          <button 
            onClick={() => { onLogout(); onClose(); }} 
            className="btn btn-danger"
          >
            <LogOut size={16} /> Sign Out
          </button>
        </div>

      </div>
    </div>
  );
}
