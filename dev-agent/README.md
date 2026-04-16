# ⚡ DEV — Enterprise AI Productivity Agent

> **Your intelligent co-worker, for every team**
> College Major Project 2026

---

## What is DEV?

DEV is an enterprise AI productivity plugin that provides **9 role-based AI avatars** for every team in an organization — from developers to HR, marketing to finance. It ensures **data privacy** (org-controlled API keys), **compliance** (audit logs), and **multi-LLM routing** (best model per task).

---

## Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd dev-agent
pip install -r requirements.txt
```

### Step 2: Configure API Keys

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add at least ONE key:
```

**FREE API Keys (Recommended for demo):**

| Service | Get Key At | Cost |
|---------|-----------|------|
| **Groq** (Recommended) | https://console.groq.com | FREE |
| **Google Gemini** | https://aistudio.google.com/apikey | FREE |
| **Tavily** (web search) | https://tavily.com | FREE (1000/mo) |

Edit `.env`:
```env
GROQ_API_KEY=gsk_your_key_here
GEMINI_API_KEY=your_key_here
TAVILY_API_KEY=tvly-your_key_here
```

### Step 3: Run the App

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## Demo Login Credentials

| Account | Email | Password | Role |
|---------|-------|----------|------|
| Admin | admin@dev.ai | admin123 | Admin |
| Developer | dev@dev.ai | dev123 | User |
| HR | hr@dev.ai | hr123 | Power User |

---

## The 9 AI Avatars

| Avatar | Purpose | Best For |
|--------|---------|----------|
| 💻 **Code Writer** | Code generation, debugging, review | Developers |
| 📧 **Mail Maven** | Professional email drafting | Everyone |
| 📋 **SOP Architect** | Standard Operating Procedures | Operations, IT |
| ✍️ **Grammar Guardian** | Grammar correction, tone adjustment | Writers, Marketing |
| 🎨 **Deck Designer** | Presentation outlines | Sales, Consulting |
| 📅 **Scheduler Pro** | Meeting scheduling | PMs, Executives |
| 📊 **Data Analyst** | Data analysis, SQL, charts | Finance, Analytics |
| 👥 **HR Helper** | JDs, offer letters, appraisals | HR, Recruiters |
| 🔍 **Research Ranger** | Research reports, competitor analysis | Strategy, Product |

---

## Tech Stack

| Layer | Technology | Cost |
|-------|-----------|------|
| Frontend | Streamlit (Custom CSS, Glassmorphism) | Free |
| LLM Routing | LiteLLM | Free |
| Primary AI | Groq (Llama 3.1 70B) | Free |
| Secondary AI | Google Gemini Flash | Free |
| Database | Supabase PostgreSQL | Free tier |
| File Parsing | PyPDF2, python-docx, pandas | Free |
| Charts | Plotly | Free |
| Web Search | Tavily API | Free tier |

---

## Project Structure

```
dev-agent/
├── app.py                    # Main entry point
├── .env                      # API keys (create from .env.example)
├── requirements.txt          # Python dependencies
│
├── config/
│   ├── settings.py          # App configuration
│   └── avatars.py           # Avatar registry (9 avatars)
│
├── auth/
│   └── auth_handler.py      # Login/register/session management
│
├── database/
│   ├── supabase_client.py   # Supabase connection (optional)
│   ├── conversations.py     # Chat history storage
│   ├── audit.py             # Audit logging + demo stats
│   └── users.py             # User operations
│
├── llm/
│   ├── router.py            # LiteLLM multi-model routing
│   ├── prompts.py           # System prompts for all 9 avatars
│   └── streaming.py         # Streaming response handler
│
├── avatars/
│   ├── base_avatar.py       # Base avatar class
│   ├── code_writer.py       # Code generation + debugging
│   ├── mail_maven.py        # Email drafting
│   ├── sop_architect.py     # SOP generation
│   ├── grammar_guardian.py  # Grammar correction
│   ├── deck_designer.py     # Presentation outlines
│   ├── scheduler_pro.py     # Meeting scheduling
│   ├── data_analyst.py      # Data analysis + charts
│   ├── hr_helper.py         # HR documents
│   └── research_ranger.py   # Research reports
│
├── integrations/
│   ├── file_parser.py       # PDF/DOCX/CSV/Excel parser
│   └── web_search.py        # Tavily web search
│
├── pages/
│   ├── landing.py           # Login page
│   ├── avatar_select.py     # Avatar selection grid
│   ├── chat.py              # Main chat interface
│   ├── admin.py             # Admin dashboard
│   └── settings_page.py     # Settings & API status
│
├── utils/
│   ├── ui_helpers.py        # CSS engine + UI components
│   ├── export.py            # Chat export (Markdown)
│   └── token_counter.py     # Token counting
│
├── .streamlit/config.toml   # Streamlit theme
├── setup_database.sql       # Supabase schema (optional)
└── .env.example             # Environment template
```

---

## Optional: Supabase Setup (for persistent storage)

1. Create a project at https://supabase.com
2. Go to SQL Editor → paste contents of `setup_database.sql` → Run
3. Go to Settings → API → copy URL and keys to `.env`:

```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=eyJ...
SUPABASE_SERVICE_KEY=eyJ...
```

Without Supabase, the app works perfectly using in-memory storage (data resets on restart).

---

## Optional: Google OAuth

1. Go to https://console.cloud.google.com/apis/credentials
2. Create OAuth 2.0 Client ID (Web Application)
3. Add Authorized redirect URI: `http://localhost:8501`
4. Copy Client ID and Secret to `.env`

Without Google OAuth, the app uses built-in email/password authentication.

---

## Demo Script (For Project Evaluation)

1. Open `http://localhost:8501` → See dark themed login page
2. Click **"Admin Demo"** → Lands on Avatar Selection
3. Select **Mail Maven** → Type: *"Write an email to my manager requesting 2 days leave"*
4. See streaming professional email appear
5. Click **Switch Avatar** → Select **Code Writer**
6. Type: *"Write a Python function to connect to PostgreSQL"*
7. See syntax-highlighted code with explanation
8. Switch to **SOP Architect** → Type: *"Create SOP for employee onboarding"*
9. See structured numbered SOP document
10. Go to **Admin Dashboard** → See usage charts, audit logs
11. Switch model from sidebar → Show multi-LLM routing works
12. Click **Export** → Download conversation as Markdown

---

## Security Features

- ✅ No hardcoded API keys (environment variables only)
- ✅ Row Level Security (Supabase RLS)
- ✅ Session-based auth with role-based access
- ✅ File upload validation (type + size)
- ✅ Audit logging for all queries
- ✅ Admin-only dashboard access
- ✅ DPDP Act 2023 compliance ready

---

## License

College Major Project — 2026
