-- ============================================
-- DEV — Enterprise AI Productivity Agent
-- Supabase PostgreSQL Database Schema
-- ============================================
-- Run this in your Supabase SQL Editor

-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ──────────────────────────────────────────────
-- Organizations table
-- ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS organizations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  domain TEXT UNIQUE NOT NULL,
  plan TEXT DEFAULT 'starter' CHECK (plan IN ('starter', 'growth', 'enterprise')),
  api_keys JSONB DEFAULT '{}',
  settings JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ──────────────────────────────────────────────
-- Users table
-- ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID REFERENCES organizations(id) ON DELETE CASCADE,
  email TEXT UNIQUE NOT NULL,
  name TEXT,
  password_hash TEXT,
  role TEXT DEFAULT 'user' CHECK (role IN ('admin', 'power_user', 'user')),
  google_id TEXT,
  avatar TEXT DEFAULT 'mail_maven',
  tokens_used INTEGER DEFAULT 0,
  settings JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ──────────────────────────────────────────────
-- Conversations table
-- ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS conversations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  org_id UUID REFERENCES organizations(id) ON DELETE CASCADE,
  avatar TEXT NOT NULL,
  title TEXT,
  messages JSONB DEFAULT '[]',
  model_used TEXT,
  tokens_used INTEGER DEFAULT 0,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- ──────────────────────────────────────────────
-- Audit logs table
-- ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS audit_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID REFERENCES organizations(id) ON DELETE CASCADE,
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  user_email TEXT,
  avatar TEXT,
  model TEXT,
  tokens_used INTEGER DEFAULT 0,
  action TEXT NOT NULL,
  metadata JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ──────────────────────────────────────────────
-- Row Level Security (RLS)
-- ──────────────────────────────────────────────

ALTER TABLE organizations ENABLE ROW LEVEL SECURITY;
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE conversations ENABLE ROW LEVEL SECURITY;
ALTER TABLE audit_logs ENABLE ROW LEVEL SECURITY;

-- Users can only see their own org
CREATE POLICY "Users see own org" ON organizations
  FOR SELECT USING (id IN (
    SELECT org_id FROM users WHERE id = auth.uid()
  ));

-- Users can only see users in their org
CREATE POLICY "Users see org members" ON users
  FOR SELECT USING (org_id IN (
    SELECT org_id FROM users WHERE id = auth.uid()
  ));

-- Users can update their own profile
CREATE POLICY "Users update own profile" ON users
  FOR UPDATE USING (id = auth.uid());

-- Users can only see their own conversations
CREATE POLICY "Users see own conversations" ON conversations
  FOR ALL USING (user_id = auth.uid());

-- Audit logs visible to admins only
CREATE POLICY "Admins see audit logs" ON audit_logs
  FOR SELECT USING (org_id IN (
    SELECT org_id FROM users WHERE id = auth.uid() AND role = 'admin'
  ));

-- ──────────────────────────────────────────────
-- Indexes for performance
-- ──────────────────────────────────────────────
CREATE INDEX IF NOT EXISTS idx_users_org ON users(org_id);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_conversations_user ON conversations(user_id);
CREATE INDEX IF NOT EXISTS idx_conversations_org ON conversations(org_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_org ON audit_logs(org_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_user ON audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_created ON audit_logs(created_at DESC);

-- ──────────────────────────────────────────────
-- Insert default organization and admin user
-- ──────────────────────────────────────────────
INSERT INTO organizations (name, domain, plan) 
VALUES ('DEV Demo Org', 'demo.dev.ai', 'enterprise')
ON CONFLICT (domain) DO NOTHING;
