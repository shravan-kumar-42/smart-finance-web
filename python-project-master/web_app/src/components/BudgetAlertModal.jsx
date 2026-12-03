import React, { useEffect } from 'react';
import { X, BellRing, AlertTriangle, ArrowRight, Volume2 } from 'lucide-react';
import { formatINR } from './Dashboard';

export const playAlertSound = () => {
  try {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx) return;
    const ctx = new AudioCtx();
    
    // Tone 1: E5 (659.25Hz)
    const osc1 = ctx.createOscillator();
    const gain1 = ctx.createGain();
    osc1.type = 'sine';
    osc1.frequency.setValueAtTime(659.25, ctx.currentTime);
    gain1.gain.setValueAtTime(0.15, ctx.currentTime);
    gain1.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.3);
    osc1.connect(gain1);
    gain1.connect(ctx.destination);
    osc1.start();
    osc1.stop(ctx.currentTime + 0.3);

    // Tone 2: B5 (987.77Hz) played slightly after
    setTimeout(() => {
      const osc2 = ctx.createOscillator();
      const gain2 = ctx.createGain();
      osc2.type = 'sine';
      osc2.frequency.setValueAtTime(987.77, ctx.currentTime);
      gain2.gain.setValueAtTime(0.15, ctx.currentTime);
      gain2.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.4);
      osc2.connect(gain2);
      gain2.connect(ctx.destination);
      osc2.start();
      osc2.stop(ctx.currentTime + 0.4);
    }, 120);

  } catch (err) {
    console.log('Audio playback prevented or unsupported:', err);
  }
};

export default function BudgetAlertModal({ isOpen, onClose, alerts, onViewBudgets }) {
  useEffect(() => {
    if (isOpen) {
      playAlertSound();
    }
  }, [isOpen]);

  if (!isOpen || !alerts || alerts.length === 0) return null;

  return (
    <div className="modal-overlay">
      <div className="modal-content" style={{ maxWidth: '460px', border: '2px solid rgba(245, 158, 11, 0.5)' }}>
        
        {/* Animated Ringing Header */}
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', marginBottom: '1.25rem' }}>
          <div className="pulse-ring-container" style={{ marginBottom: '0.75rem' }}>
            <BellRing size={32} color="#F59E0B" className="bell-ring-icon" />
          </div>
          <h2 style={{ fontSize: '1.3rem', margin: 0, color: 'var(--text-main)' }}>
            Active Budget Alerts!
          </h2>
          <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginTop: '0.25rem' }}>
            {alerts.length} category budget limit{alerts.length > 1 ? 's require' : ' requires'} your attention.
          </p>
        </div>

        {/* List of Alerts */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', marginBottom: '1.5rem', maxHeight: '240px', overflowY: 'auto', paddingRight: '0.25rem' }}>
          {alerts.map(item => {
            const isExceeded = item.status === 'exceeded';
            const pct = ((item.spent / item.limit) * 100).toFixed(0);

            return (
              <div 
                key={item.category} 
                style={{
                  background: isExceeded ? 'rgba(239, 68, 68, 0.08)' : 'rgba(245, 158, 11, 0.08)',
                  border: isExceeded ? '1px solid rgba(239, 68, 68, 0.3)' : '1px solid rgba(245, 158, 11, 0.3)',
                  borderRadius: '12px',
                  padding: '0.85rem 1rem',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center'
                }}
              >
                <div>
                  <div style={{ fontWeight: 600, fontSize: '0.92rem', color: 'var(--text-main)', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                    <AlertTriangle size={15} color={isExceeded ? '#EF4444' : '#F59E0B'} />
                    {item.category}
                  </div>
                  <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)', marginTop: '0.15rem' }}>
                    Spent {formatINR(item.spent)} of {formatINR(item.limit)}
                  </div>
                </div>

                <span className={`badge ${isExceeded ? 'badge-rose' : 'badge-amber'}`} style={{ fontSize: '0.8rem' }}>
                  {pct}% {isExceeded ? 'Exceeded' : 'Warning'}
                </span>
              </div>
            );
          })}
        </div>

        {/* Footer Actions */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <button onClick={onClose} className="btn btn-secondary btn-sm">
            Dismiss
          </button>
          
          <button 
            onClick={() => { onViewBudgets(); onClose(); }} 
            className="btn btn-primary btn-sm"
            style={{ background: 'linear-gradient(135deg, #F59E0B, #D97706)', borderColor: 'transparent' }}
          >
            Manage Budgets <ArrowRight size={15} />
          </button>
        </div>

      </div>
    </div>
  );
}
