import React, { useState } from 'react';
import { X, Lock, Mail, User, ShieldCheck, Sparkles, UserPlus, LogIn, KeyRound } from 'lucide-react';
import { supabase } from '../supabaseClient';

export default function LoginModal({ isOpen, onClose, onLoginSuccess }) {
  const [isSignUp, setIsSignUp] = useState(false);
  const [needsOTP, setNeedsOTP] = useState(false);
  
  // Form states
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [otpToken, setOtpToken] = useState('');
  
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');

  if (!isOpen) return null;

  // Supabase Real Authentication Handler
  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setMsg('');
    setLoading(true);

    try {
      if (needsOTP) {
        // Verify Supabase Email OTP Code
        const { data, error: otpErr } = await supabase.auth.verifyOtp({
          email,
          token: otpToken,
          type: 'signup'
        });

        if (otpErr) {
          const { data: d2, error: e2 } = await supabase.auth.verifyOtp({
            email,
            token: otpToken,
            type: 'email'
          });
          if (e2) throw e2;
          onLoginSuccess(d2.user, d2.session, false /* isDemo */);
        } else {
          onLoginSuccess(data.user, data.session, false /* isDemo */);
        }

        setNeedsOTP(false);
        onClose();
        return;
      }

      if (isSignUp) {
        if (!name.trim()) {
          setError('Please enter your full name.');
          setLoading(false);
          return;
        }
        if (password !== confirmPassword) {
          setError('Passwords do not match.');
          setLoading(false);
          return;
        }
        if (password.length < 6) {
          setError('Password must be at least 6 characters long.');
          setLoading(false);
          return;
        }

        // Real Supabase Sign Up call
        const { data, error: signUpErr } = await supabase.auth.signUp({
          email,
          password,
          options: {
            data: { full_name: name }
          }
        });

        if (signUpErr) throw signUpErr;

        if (data.user) {
          setMsg('Account created! Enter the 6-digit OTP code sent to your email.');
          setNeedsOTP(true);
        }
      } else {
        // Real Supabase Login call
        const { data, error: loginErr } = await supabase.auth.signInWithPassword({
          email,
          password
        });

        if (loginErr) throw loginErr;

        if (data.user) {
          // Logged in via Supabase -> live mode with new data entry (no demo data)
          onLoginSuccess(data.user, data.session, false /* isDemo = false */);
          onClose();
        }
      }
    } catch (err) {
      setError(err.message || 'Authentication failed. Please check credentials.');
    } finally {
      setLoading(false);
    }
  };

  // Demo Mode Switch (Explicitly labelled for Demo testing)
  const handleDemoLogin = () => {
    onLoginSuccess({
      id: 'demo-user-id',
      email: 'sharath@example.com',
      user_metadata: { full_name: 'Sharath' }
    }, null, true /* isDemo = true */);
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content" style={{ maxWidth: '440px' }}>
        
        {/* Header Bar */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <div style={{ background: 'rgba(16, 185, 129, 0.15)', padding: '0.45rem', borderRadius: '8px' }}>
              {needsOTP ? <KeyRound size={20} color="#10B981" /> : isSignUp ? <UserPlus size={20} color="#10B981" /> : <Lock size={20} color="#10B981" />}
            </div>
            <h2 style={{ fontSize: '1.2rem', margin: 0, color: 'var(--text-main)' }}>
              {needsOTP ? 'Verify Email OTP' : isSignUp ? 'Create Supabase Account' : 'Supabase Login'}
            </h2>
          </div>
          <button onClick={onClose} style={{ background: 'none', border: 'none', color: 'var(--text-muted)', cursor: 'pointer' }}>
            <X size={20} />
          </button>
        </div>

        {/* Tab Selection Bar */}
        {!needsOTP && (
          <div style={{
            display: 'flex',
            background: 'var(--bg-subtle)',
            padding: '0.25rem',
            borderRadius: '10px',
            marginBottom: '1.25rem',
            border: '1px solid var(--border-color)'
          }}>
            <button
              type="button"
              onClick={() => { setIsSignUp(false); setError(''); setMsg(''); }}
              className={`btn ${!isSignUp ? 'btn-primary' : 'btn-secondary'}`}
              style={{ flex: 1, justifyContent: 'center', padding: '0.45rem', fontSize: '0.85rem' }}
            >
              <LogIn size={15} /> Sign In
            </button>

            <button
              type="button"
              onClick={() => { setIsSignUp(true); setError(''); setMsg(''); }}
              className={`btn ${isSignUp ? 'btn-primary' : 'btn-secondary'}`}
              style={{ flex: 1, justifyContent: 'center', padding: '0.45rem', fontSize: '0.85rem' }}
            >
              <UserPlus size={15} /> Create Account
            </button>
          </div>
        )}

        {/* Demo Mode Button */}
        {!needsOTP && !isSignUp && (
          <div style={{
            background: 'rgba(16, 185, 129, 0.08)',
            border: '1px solid rgba(16, 185, 129, 0.25)',
            borderRadius: '10px',
            padding: '0.85rem',
            marginBottom: '1.25rem',
            textAlign: 'center'
          }}>
            <p style={{ fontSize: '0.82rem', color: 'var(--text-muted)', marginBottom: '0.5rem' }}>
              Want to access your offline local ledger? Open Personal Ledger.
            </p>
            <button 
              type="button"
              onClick={handleDemoLogin}
              className="btn btn-secondary"
              style={{ width: '100%', justifyContent: 'center', padding: '0.5rem', fontSize: '0.85rem' }}
            >
              <Sparkles size={15} color="#F59E0B" /> Open Personal Ledger
            </button>
          </div>
        )}

        {/* Messages / Errors */}
        {msg && (
          <div style={{
            background: 'rgba(16, 185, 129, 0.15)',
            border: '1px solid rgba(16, 185, 129, 0.3)',
            color: '#10B981',
            padding: '0.5rem 0.75rem',
            borderRadius: '8px',
            fontSize: '0.82rem',
            marginBottom: '1rem'
          }}>
            {msg}
          </div>
        )}

        {error && (
          <div style={{
            background: 'rgba(239, 68, 68, 0.1)',
            border: '1px solid rgba(239, 68, 68, 0.3)',
            color: '#EF4444',
            padding: '0.5rem 0.75rem',
            borderRadius: '8px',
            fontSize: '0.82rem',
            marginBottom: '1rem'
          }}>
            {error}
          </div>
        )}

        {/* Auth Form */}
        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          
          {needsOTP ? (
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                Enter 6-Digit Email OTP Code
              </label>
              <div style={{ position: 'relative' }}>
                <KeyRound size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
                <input 
                  type="text"
                  required
                  maxLength="6"
                  placeholder="123456"
                  className="input"
                  style={{ paddingLeft: '2.5rem', letterSpacing: '4px', fontWeight: 700 }}
                  value={otpToken}
                  onChange={e => setOtpToken(e.target.value)}
                />
              </div>
            </div>
          ) : (
            <>
              {/* Full Name field for Sign Up */}
              {isSignUp && (
                <div>
                  <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                    Full Name
                  </label>
                  <div style={{ position: 'relative' }}>
                    <User size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
                    <input 
                      type="text"
                      required
                      placeholder="Sharath"
                      className="input"
                      style={{ paddingLeft: '2.5rem' }}
                      value={name}
                      onChange={e => setName(e.target.value)}
                    />
                  </div>
                </div>
              )}

              <div>
                <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                  Email Address
                </label>
                <div style={{ position: 'relative' }}>
                  <Mail size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
                  <input 
                    type="email"
                    required
                    placeholder="name@example.com"
                    className="input"
                    style={{ paddingLeft: '2.5rem' }}
                    value={email}
                    onChange={e => setEmail(e.target.value)}
                  />
                </div>
              </div>

              <div>
                <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                  Password
                </label>
                <div style={{ position: 'relative' }}>
                  <Lock size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
                  <input 
                    type="password"
                    required
                    placeholder="••••••••"
                    className="input"
                    style={{ paddingLeft: '2.5rem' }}
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                  />
                </div>
              </div>

              {/* Confirm Password field for Sign Up */}
              {isSignUp && (
                <div>
                  <label style={{ display: 'block', fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                    Confirm Password
                  </label>
                  <div style={{ position: 'relative' }}>
                    <Lock size={16} color="var(--text-muted)" style={{ position: 'absolute', left: '0.85rem', top: '50%', transform: 'translateY(-50%)' }} />
                    <input 
                      type="password"
                      required
                      placeholder="••••••••"
                      className="input"
                      style={{ paddingLeft: '2.5rem' }}
                      value={confirmPassword}
                      onChange={e => setConfirmPassword(e.target.value)}
                    />
                  </div>
                </div>
              )}
            </>
          )}

          <button type="submit" disabled={loading} className="btn btn-primary" style={{ marginTop: '0.5rem', justifyContent: 'center' }}>
            {loading ? 'Processing...' : needsOTP ? 'Verify OTP Code' : isSignUp ? 'Create Supabase Account' : 'Sign In with Supabase'}
          </button>
        </form>

        {/* Footer Toggle Link */}
        {!needsOTP && (
          <div style={{ textAlign: 'center', marginTop: '1.25rem', fontSize: '0.85rem', color: 'var(--text-muted)' }}>
            {isSignUp ? (
              <>
                Already have an account?{' '}
                <button 
                  type="button"
                  onClick={() => { setIsSignUp(false); setError(''); setMsg(''); }}
                  style={{ background: 'none', border: 'none', color: 'var(--primary)', fontWeight: 600, cursor: 'pointer', textDecoration: 'underline' }}
                >
                  Sign In
                </button>
              </>
            ) : (
              <>
                Don't have an account?{' '}
                <button 
                  type="button"
                  onClick={() => { setIsSignUp(true); setError(''); setMsg(''); }}
                  style={{ background: 'none', border: 'none', color: 'var(--primary)', fontWeight: 600, cursor: 'pointer', textDecoration: 'underline' }}
                >
                  Create Account
                </button>
              </>
            )}
          </div>
        )}

      </div>
    </div>
  );
}
