import { createClient } from '@supabase/supabase-js';

const SUPABASE_URL = 'https://ttaiildvfcxeuiljpokn.supabase.co';
const SUPABASE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR0YWlpbGR2ZmN4ZXVpbGpwb2tuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODYwNzYwMTMsImV4cCI6MjEwMTY1MjAxM30.6prvoXOu4XBVc255ZfnyY_1t3J-gl_RT3s7v_5njrLU';

export const supabase = createClient(SUPABASE_URL, SUPABASE_KEY);
