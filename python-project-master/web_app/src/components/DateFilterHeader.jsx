import React from 'react';
import { Calendar, Filter } from 'lucide-react';
import { CATEGORIES } from '../initialData';

export default function DateFilterHeader({ 
  dateFilterMode, 
  fromDate, 
  toDate, 
  selectedCategory,
  onPresetChange, 
  onFromDateChange, 
  onToDateChange,
  onCategoryChange,
  filteredCount,
  totalCount
}) {
  const todayStr = new Date().toISOString().split('T')[0];
  const allCategoriesList = ['All Categories', ...CATEGORIES];

  return (
    <div className="glass-card" style={{
      marginBottom: '1.5rem',
      borderLeft: '4px solid #10B981',
      padding: '0.85rem 1.25rem',
      background: 'var(--bg-card)'
    }}>
      <div style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'center', justifyContent: 'space-between', gap: '1rem' }}>
        
        {/* Left Label & Counter */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
          <div style={{ background: 'rgba(16, 185, 129, 0.15)', padding: '0.45rem', borderRadius: '8px' }}>
            <Calendar size={18} color="#10B981" />
          </div>
          <div>
            <h3 style={{ fontSize: '0.95rem', margin: 0, color: 'var(--text-main)', fontWeight: 600 }}>
              Live Date & Category Filter
            </h3>
            <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
              Showing {filteredCount} of {totalCount} records ({fromDate} ➔ {toDate})
            </span>
          </div>
        </div>

        {/* Right Controls */}
        <div style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: '0.75rem' }}>
          
          {/* Category Dropdown */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
            <Filter size={15} color="#10B981" />
            <select 
              className="input"
              style={{ padding: '0.25rem 0.5rem', fontSize: '0.8rem', fontWeight: 600 }}
              value={selectedCategory}
              onChange={e => onCategoryChange(e.target.value)}
            >
              {allCategoriesList.map(cat => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
          </div>

          {/* Date Presets */}
          <div style={{ display: 'flex', gap: '0.35rem' }}>
            <button 
              type="button"
              onClick={() => onPresetChange('all')}
              className={`btn ${dateFilterMode === 'all' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
              style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
            >
              All Time (Up to Today)
            </button>

            <button 
              type="button"
              onClick={() => onPresetChange('week')}
              className={`btn ${dateFilterMode === 'week' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
              style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
            >
              This Week
            </button>

            <button 
              type="button"
              onClick={() => onPresetChange('month')}
              className={`btn ${dateFilterMode === 'month' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
              style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
            >
              This Month
            </button>
          </div>

          {/* Date Pickers */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
            <input 
              type="date"
              max={todayStr}
              className="input"
              style={{ padding: '0.25rem 0.45rem', fontSize: '0.8rem' }}
              value={fromDate}
              onChange={e => onFromDateChange(e.target.value)}
            />
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>to</span>
            <input 
              type="date"
              max={todayStr}
              className="input"
              style={{ padding: '0.25rem 0.45rem', fontSize: '0.8rem' }}
              value={toDate}
              onChange={e => onToDateChange(e.target.value)}
            />
          </div>

        </div>

      </div>
    </div>
  );
}
