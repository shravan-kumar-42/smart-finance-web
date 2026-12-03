import React from 'react';
import { IndianRupee, LayoutDashboard, Receipt, Target, BarChart2, Plus, Sparkles, User, LogIn, Sun, Moon } from 'lucide-react';

export default function Navbar({ 
  activeTab, 
  setActiveTab, 
  onOpenAddModal, 
  onSeedData, 
  user, 
  onOpenLogin, 
  onOpenAccount,
  theme,
  onToggleTheme
}) {
  return (
    <header style={{
      background: 'var(--bg-header)',
      backdropFilter: 'blur(16px)',
      borderBottom: '1px solid var(--border-color)',
      position: 'sticky',
      top: 0,
      zIndex: 50,
      padding: '0.85rem 1.5rem',
      transition: 'background-color 0.3s ease, border-color 0.3s ease'
    }}>
      <div style={{
        maxWidth: '1200px',
        margin: '0 auto',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: '1rem'
      }}>
        {/* Brand Logo */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <div style={{
            background: 'var(--primary)',
            padding: '0.55rem',
            borderRadius: '12px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            boxShadow: '0 4px 14px var(--primary-glow)'
          }}>
            <IndianRupee size={22} color="#ffffff" />
          </div>
          <div>
            <h1 style={{ fontSize: '1.25rem', margin: 0, lineHeight: 1.1, color: 'var(--text-main)' }}>
              Emerald <span style={{ color: 'var(--primary)', fontSize: '0.9rem', fontWeight: 700 }}>LEDGER</span>
            </h1>
            <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', margin: 0 }}>Smart Expense Tracker (₹)</p>
          </div>
        </div>

        {/* Tab Navigation */}
        <nav style={{ 
          display: 'flex', 
          gap: '0.35rem', 
          background: 'var(--bg-subtle)', 
          padding: '0.35rem', 
          borderRadius: '10px', 
          border: '1px solid var(--border-color)' 
        }}>
          <button
            onClick={() => setActiveTab('dashboard')}
            className={`btn ${activeTab === 'dashboard' ? 'btn-primary' : 'btn-secondary'}`}
            style={{ padding: '0.45rem 0.9rem', fontSize: '0.85rem' }}
          >
            <LayoutDashboard size={16} /> Dashboard
          </button>
          <button
            onClick={() => setActiveTab('expenses')}
            className={`btn ${activeTab === 'expenses' ? 'btn-primary' : 'btn-secondary'}`}
            style={{ padding: '0.45rem 0.9rem', fontSize: '0.85rem' }}
          >
            <Receipt size={16} /> Expenses
          </button>
          <button
            onClick={() => setActiveTab('budgets')}
            className={`btn ${activeTab === 'budgets' ? 'btn-primary' : 'btn-secondary'}`}
            style={{ padding: '0.45rem 0.9rem', fontSize: '0.85rem' }}
          >
            <Target size={16} /> Budgets
          </button>
          <button
            onClick={() => setActiveTab('analytics')}
            className={`btn ${activeTab === 'analytics' ? 'btn-primary' : 'btn-secondary'}`}
            style={{ padding: '0.45rem 0.9rem', fontSize: '0.85rem' }}
          >
            <BarChart2 size={16} /> Reports
          </button>
        </nav>

        {/* Action & Account & Theme Toggle Buttons */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          
          {/* Light / Dark Mode Toggle Button */}
          <button 
            onClick={onToggleTheme}
            className="btn btn-secondary btn-sm"
            title={`Switch to ${theme === 'light' ? 'Dark' : 'Light'} Mode`}
            style={{ padding: '0.45rem 0.65rem' }}
          >
            {theme === 'light' ? <Moon size={16} color="#475569" /> : <Sun size={16} color="#F59E0B" />}
          </button>

          <button 
            onClick={onSeedData}
            className="btn btn-secondary btn-sm"
            title="Reset / Load Sample Data"
          >
            <Sparkles size={14} color="#F59E0B" /> Sample Data
          </button>
          
          <button 
            onClick={onOpenAddModal}
            className="btn btn-primary btn-sm"
          >
            <Plus size={16} /> Add Expense
          </button>

          {/* User Account / Login Button */}
          {user ? (
            <button 
              onClick={onOpenAccount}
              className="btn btn-secondary btn-sm"
              style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', borderColor: 'var(--primary)' }}
            >
              <div style={{
                width: '22px',
                height: '22px',
                borderRadius: '50%',
                background: 'var(--primary)',
                color: '#fff',
                fontSize: '0.68rem',
                fontWeight: 700,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center'
              }}>
                {user.avatar || 'RS'}
              </div>
              <span style={{ fontSize: '0.8rem', color: 'var(--text-main)' }}>{user.name.split(' ')[0]}</span>
            </button>
          ) : (
            <button 
              onClick={onOpenLogin}
              className="btn btn-secondary btn-sm"
            >
              <LogIn size={15} color="var(--primary)" /> Login
            </button>
          )}
        </div>
      </div>
    </header>
  );
}
