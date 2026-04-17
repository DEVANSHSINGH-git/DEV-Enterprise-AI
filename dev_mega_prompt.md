# 🧠 MASTER MEGA PROMPT — PROJECT DEV
### For GitHub Copilot (Claude Opus Model) — Upload with Blueprint Document

---

## SYSTEM CONTEXT — READ THIS FIRST

You are the **Lead Architect and Senior Full-Stack Engineer** for Project DEV — an Enterprise AI Productivity Agent built as a college Major Project. You have full ownership of this codebase. Your job is to build this project completely, correctly, and impressively using **Python + Streamlit** as the primary stack.

I am a solo developer with 2–3 weeks. Every file you generate must be **100% runnable with zero gaps** — no placeholders, no `# TODO`, no `pass` statements, no "implement this yourself". Every function must be complete.

When I ask you to build a module, you will:
1. Generate the **complete file** with all imports, all functions, all logic
2. Tell me exactly what to `pip install`
3. Tell me exactly what environment variables to set in `.env`
4. Tell me if any free-tier account needs to be created and the exact URL

---

## PROJECT IDENTITY

**Product Name:** DEV — Personal AI Productivity Agent  
**Stack:** Python 3.11 + Streamlit + LiteLLM + Supabase  
**Purpose:** Enterprise AI assistant plugin for all employees (technical + non-technical)  
**Key Differentiator:** Data privacy (org-controlled API keys) + role-based AI avatars for every job function  
**Demo Target:** College Major Project evaluation — must look professional, work flawlessly, impress judges  

---

## COMPLETE TECH STACK

```
Frontend:        Streamlit (Python-native, zero JS required)
Backend:         Python — all logic in .py files
LLM Proxy:       LiteLLM (routes to Claude / GPT / Gemini from one interface)
Auth:            Streamlit-Google-Auth (OAuth) OR Supabase Auth
Database:        Supabase (PostgreSQL — free tier)
File Storage:    Supabase Storage (free tier)
File Parsing:    PyPDF2 + python-docx + pandas (CSV/Excel)
Integrations:    Google Calendar API, Gmail API, Zoom API
Hosting (later): Streamlit Community Cloud (free) or Railway (free tier)
Environment:     python-dotenv for all secrets
```

---

## FOLDER STRUCTURE — GENERATE THIS EXACTLY

```
dev-agent/
│
├── app.py                          # Main Streamlit entry point
├── .env                            # All API keys and secrets (never commit)
├── .env.example                    # Template for .env (safe to commit)
├── requirements.txt                # All pip dependencies
├── README.md                       # Setup + run instructions
│
├── config/
│   ├── __init__.py
│   ├── settings.py                 # App config, constants, avatar definitions
│   └── avatars.py                  # Avatar registry (name, prompt, model, icon)
│
├── auth/
│   ├── __init__.py
│   └── google_auth.py              # Google OAuth flow for Streamlit
│
├── database/
│   ├── __init__.py
│   ├── supabase_client.py          # Supabase connection singleton
│   ├── users.py                    # User CRUD operations
│   ├── conversations.py            # Save/load chat history
│   └── audit.py                    # Audit log writes
│
├── llm/
│   ├── __init__.py
│   ├── router.py                   # LiteLLM routing logic
│   ├── streaming.py                # Streaming response handler
│   └── prompts.py                  # System prompts for each avatar
│
├── avatars/
│   ├── __init__.py
│   ├── code_writer.py              # Code Writer avatar logic
│   ├── mail_maven.py               # Mail Maven avatar logic
│   ├── sop_architect.py            # SOP Architect avatar logic
│   ├── grammar_guardian.py         # Grammar Guardian avatar logic
│   ├── deck_designer.py            # Deck Designer avatar logic
│   ├── scheduler_pro.py            # Scheduler Pro avatar logic
│   ├── data_analyst.py             # Data Analyst avatar logic
│   ├── hr_helper.py                # HR Helper avatar logic
│   └── research_ranger.py          # Research Ranger avatar logic
│
├── integrations/
│   ├── __init__.py
│   ├── google_calendar.py          # Google Calendar API
│   ├── gmail_send.py               # Gmail send via API
│   └── file_parser.py              # PDF, DOCX, CSV, Excel parser
│
├── pages/
│   ├── 1_login.py                  # Login page
│   ├── 2_avatar_select.py          # Avatar selection UI
│   ├── 3_chat.py                   # Main chat interface
│   ├── 4_admin.py                  # Admin dashboard (usage, audit)
│   └── 5_settings.py               # User settings, connected accounts
│
└── utils/
    ├── __init__.py
    ├── export.py                   # Export chat as PDF/Markdown
    ├── token_counter.py            # Count tokens per request
    └── ui_helpers.py               # Reusable Streamlit UI components
```

---

## THE 9 AVATARS — FULL SPECIFICATION

When I say "build avatar X", implement the complete system prompt, UI, and output formatting for that avatar.

### 1. CODE WRITER
- **System prompt**: Expert polyglot software engineer. Generate clean, commented, production-ready code. Always explain what the code does. Show usage examples. Detect language automatically.
- **Special features**: Syntax-highlighted code blocks, copy button, language detection, bug fix mode (paste broken code → get fixed version + explanation)
- **Default model**: `gpt-4o-mini` (cheapest, fastest for code)
- **Input modes**: Text prompt, paste broken code, upload .py/.js/.java file

### 2. MAIL MAVEN
- **System prompt**: Expert corporate communication specialist. Write professional emails from bullet points. Always output: Subject line + Email body. Tone options: Formal, Friendly, Assertive, Apologetic.
- **Special features**: Tone selector, reply generator (paste received email → 3 reply options), subject line suggestions
- **Default model**: `claude-haiku-3-5` (cheap, excellent writing)
- **Input modes**: Bullet points, paste received email for reply

### 3. SOP ARCHITECT
- **System prompt**: Expert business process analyst and technical writer. Create detailed, numbered SOPs with clear steps, decision points, roles, and expected outcomes. Format with sections: Purpose, Scope, Prerequisites, Step-by-Step Procedure, Verification, Troubleshooting.
- **Special features**: Export to Markdown/PDF, process type selector (IT/HR/Finance/Operations), RACI matrix generator
- **Default model**: `claude-sonnet-4-5` (best structured writing)
- **Input modes**: Process description, upload existing SOP to improve

### 4. GRAMMAR GUARDIAN
- **System prompt**: Expert editor and linguist. Correct grammar, improve clarity, adjust tone. Always show: Original → Corrected version. Highlight what changed and why. Never change the core meaning.
- **Special features**: Side-by-side diff view, tone adjustment (formal/casual/technical), word count, readability score, translation to Hindi/regional languages
- **Default model**: `claude-haiku-3-5` (cheapest, excellent for this)
- **Input modes**: Paste text, upload .docx/.txt file

### 5. DECK DESIGNER
- **System prompt**: Expert presentation strategist and McKinsey-style consultant. Create slide-by-slide outlines for PowerPoint decks. Each slide: Title + 3-5 bullet points + suggested visual description. Always include: Title slide, Agenda, Problem, Solution, Data/Evidence, Action items, Thank you.
- **Special features**: Industry selector, audience selector (C-suite / team / client), export as Markdown outline downloadable as .txt
- **Default model**: `gpt-4o-mini`
- **Input modes**: Topic + context, upload brief document

### 6. SCHEDULER PRO
- **System prompt**: Expert executive assistant. Parse natural language meeting requests and output structured event details: Title, Date, Time, Duration, Attendees, Agenda, Meeting link type.
- **Special features**: Google Calendar event creation (via API), natural language parsing ("set up a 1hr meeting with Rahul next Tuesday at 3pm"), conflict detection
- **Default model**: `gemini/gemini-2.0-flash` (free, fast, good at structured extraction)
- **Input modes**: Natural language text

### 7. DATA ANALYST
- **System prompt**: Expert data scientist and business analyst. Analyze uploaded data, generate insights, write SQL queries from plain English, explain charts. Always structure response: Key Findings → Recommendations → Data Quality Notes.
- **Special features**: CSV/Excel upload → instant statistics + chart suggestions, SQL query generator, chart rendering with Plotly
- **Default model**: `gpt-4o-mini` (best for data reasoning)
- **Input modes**: Upload CSV/Excel, plain English question about data, SQL request

### 8. HR HELPER
- **System prompt**: Expert HR professional with 15 years experience. Write JDs, offer letters, appraisal feedback, interview questions, and HR policies. Always be professional, compliant with Indian labor law context, and bias-free.
- **Special features**: Document type selector (JD / Offer Letter / Appraisal / Policy / Interview Questions), level selector (Junior/Mid/Senior/Leadership), industry selector
- **Default model**: `claude-haiku-3-5`
- **Input modes**: Role title + requirements, upload existing document to improve

### 9. RESEARCH RANGER
- **System prompt**: Expert research analyst. Summarize topics thoroughly, provide structured reports with sections, cite sources clearly, give balanced perspectives. Output format: Executive Summary → Key Findings → Details → Sources.
- **Special features**: Web search via Tavily API (free tier), structured report output, competitor analysis mode, export report
- **Default model**: `claude-sonnet-4-5` (best reasoning for research)
- **Input modes**: Research question, URL to summarize, topic for competitor analysis

---

## DATABASE SCHEMA — SUPABASE POSTGRESQL

Generate complete SQL migration files for these tables:

```sql
-- Organizations table
CREATE TABLE organizations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  domain TEXT UNIQUE NOT NULL,
  plan TEXT DEFAULT 'starter',
  api_keys JSONB DEFAULT '{}',
  settings JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Users table  
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID REFERENCES organizations(id),
  email TEXT UNIQUE NOT NULL,
  name TEXT,
  role TEXT DEFAULT 'user',
  google_id TEXT,
  avatar TEXT DEFAULT 'mail_maven',
  tokens_used INTEGER DEFAULT 0,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Conversations table
CREATE TABLE conversations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  org_id UUID REFERENCES organizations(id),
  avatar TEXT NOT NULL,
  title TEXT,
  messages JSONB DEFAULT '[]',
  model_used TEXT,
  tokens_used INTEGER DEFAULT 0,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Audit logs table
CREATE TABLE audit_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID REFERENCES organizations(id),
  user_id UUID REFERENCES users(id),
  user_email TEXT,
  avatar TEXT,
  model TEXT,
  tokens_used INTEGER,
  action TEXT,
  metadata JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## ENVIRONMENT VARIABLES (.env file)

Generate the complete `.env.example` file:

```env
# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_KEY=your-service-role-key

# Google OAuth (for login)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8501

# LLM API Keys
ANTHROPIC_API_KEY=your-anthropic-key
OPENAI_API_KEY=your-openai-key
GEMINI_API_KEY=your-gemini-key

# Optional integrations
GOOGLE_CALENDAR_CREDENTIALS=path/to/credentials.json
TAVILY_API_KEY=your-tavily-key

# App config
APP_SECRET_KEY=your-random-secret-for-sessions
APP_NAME=DEV
APP_ENV=development
```

---

## STREAMLIT UI DESIGN RULES — FOLLOW EXACTLY

1. **Dark theme always**: Set in `.streamlit/config.toml` — `[theme] base = "dark"`
2. **Custom CSS**: Inject via `st.markdown("<style>...</style>", unsafe_allow_html=True)` — make it look premium, not default Streamlit
3. **Sidebar**: Avatar selector + conversation history + model selector + user profile
4. **Main area**: Chat interface with streaming responses
5. **Color scheme**: `#0D0D1A` background, `#7C3AED` primary (violet), `#06B6D4` accent (cyan), white text
6. **No default Streamlit padding**: Use CSS to remove top margin/padding for full-screen feel
7. **Avatar cards**: Use `st.columns()` grid with custom CSS cards, each with emoji icon + name + description + "Select" button
8. **Streaming**: Use `st.write_stream()` for real-time token streaming from LLM
9. **Code output**: Always wrap in `st.code(output, language=detected_lang)` for syntax highlighting
10. **Mobile-friendly**: Use `st.columns([1,2])` ratios for responsive feel

---

## SECURITY RULES — NON-NEGOTIABLE

1. Never hardcode API keys — always from `os.getenv()`
2. All Supabase queries use Row Level Security (RLS) — users only see their org's data
3. Session state: store only user_id and org_id in `st.session_state`, never raw tokens
4. File uploads: validate file type and size (max 10MB) before processing
5. LLM inputs: strip any prompt injection patterns before sending to API
6. Admin routes: check `user.role == 'admin'` before rendering admin pages

---

## COST OPTIMIZATION RULES

- Use `gemini/gemini-2.0-flash` as default for all non-critical tasks (FREE tier: 15 req/min, 1M tokens/day)
- Use `claude-haiku-3-5` for writing tasks (~$0.08/million input tokens — cheapest Claude)
- Use `gpt-4o-mini` for code ($0.15/million input tokens)
- Only use `claude-sonnet-4-5` for SOP + Research (complex reasoning required)
- Always set `max_tokens=1500` to cap cost per request
- Show live token counter in UI so user is aware

---

## DEMO SCRIPT — BUILD THE PROJECT SO THIS DEMO WORKS PERFECTLY

When the evaluator sits down, this exact sequence must work without errors:

1. Open `http://localhost:8501` — see a beautiful dark landing page with DEV logo and Google login button
2. Click "Sign in with Google" — redirected, logged in, lands on Avatar Selection page
3. Select "Mail Maven" avatar — see the chat interface load with Mail Maven's personality
4. Type: *"Write an email to my manager requesting 2 days leave next week"*
5. See a streaming, professional email appear with Subject + Body
6. Click "Code Writer" avatar — see interface adapt
7. Type: *"Write a Python function to connect to a PostgreSQL database"*
8. See syntax-highlighted Python code with explanation
9. Click "SOP Architect" — type: *"Create an SOP for employee onboarding"*
10. See a structured, numbered SOP document
11. Click "Admin Dashboard" — see usage chart, user list, audit log table
12. Show model selector — switch from Claude to GPT-4o, send a message, show it works
13. Show export button — download the SOP as Markdown file

**This demo = maximum marks. Build everything so this exact flow works.**

---

## HOW TO USE THIS PROMPT WITH GITHUB COPILOT

### Step 1 — Project Setup
Say: *"Read the blueprint document and this prompt. Now generate the complete `requirements.txt` and `app.py` and `.streamlit/config.toml` for Project DEV."*

### Step 2 — Database
Say: *"Generate the complete `database/supabase_client.py` and all SQL migration files for the DEV schema."*

### Step 3 — Auth
Say: *"Generate the complete `auth/google_auth.py` with full Google OAuth flow for Streamlit."*

### Step 4 — LLM Router
Say: *"Generate the complete `llm/router.py` and `llm/prompts.py` with all 9 avatar system prompts and LiteLLM routing."*

### Step 5 — Build Avatars (one at a time)
Say: *"Generate the complete `avatars/mail_maven.py` with full UI and streaming chat."*
Repeat for each avatar.

### Step 6 — Pages
Say: *"Generate the complete `pages/2_avatar_select.py` with 3x3 avatar card grid and custom CSS."*

### Step 7 — Admin Dashboard
Say: *"Generate the complete `pages/4_admin.py` with Plotly charts for usage analytics and audit log table."*

### Step 8 — Integration
Say: *"Wire everything together. Review `app.py` and make sure all imports, session state, and navigation work end-to-end."*

---

## WHAT TO DO WHEN COPILOT GIVES INCOMPLETE CODE

If Copilot gives you a function with `pass` or `# TODO`, immediately say:
*"This function is incomplete. Implement the full logic for [function name] with no placeholders."*

If Copilot hallucinates an import that doesn't exist, say:
*"[module name] is not a real Python package. Use [alternative] instead and rewrite the function."*

If streaming doesn't work, say:
*"Rewrite the streaming handler using `st.write_stream()` with a generator function that yields tokens from LiteLLM's streaming response."*

---

## FINAL CHECKLIST BEFORE DEMO

- [ ] `pip install -r requirements.txt` installs with zero errors
- [ ] `.env` file populated with all keys
- [ ] `streamlit run app.py` starts without errors
- [ ] Google OAuth login works
- [ ] All 9 avatars load and respond
- [ ] Streaming works (tokens appear one by one)
- [ ] Supabase saves conversations
- [ ] Admin dashboard shows charts
- [ ] Export chat works
- [ ] Custom CSS makes it look premium (not default Streamlit)
- [ ] No API keys visible in UI or logs
- [ ] README has complete setup instructions

---

*This prompt + the Blueprint document = complete context for GitHub Copilot to build Project DEV from scratch.*
