# DEV — Enterprise AI Productivity Agent
### Complete Project Blueprint | College Major Project 2026

---

## 1. PROJECT IDENTITY

| Field | Detail |
|---|---|
| **Product Name** | DEV — Personal AI Agent |
| **Tagline** | *Your intelligent co-worker, for every team* |
| **Type** | SaaS Plugin / Browser Extension + Web App |
| **Target** | Enterprise organizations in India (SMEs + MNCs) |
| **Primary Pain Solved** | Data privacy fear + non-technical employee exclusion from AI tools |
| **Monetization** | Per-seat B2B subscription sold to organizations |

---

## 2. THE CORE PROBLEM & WHY DEV WINS

### What's broken today:
- Employees avoid ChatGPT because HR/IT policies prohibit sharing company data with external AI
- GitHub Copilot is technical-only — irrelevant to 80% of employees
- No single AI tool covers Finance + HR + Marketing + Ops + Tech under one org-controlled roof
- Organizations have no audit trail, no SSO, no data governance over employee AI usage

### DEV's unfair advantages:
1. **Data stays inside your org boundary** — no data leaves to OpenAI/Anthropic public endpoints (use private API keys managed by the org's DEV subscription)
2. **SSO/MFA login** — IT admin approves, every login is federated through org identity
3. **Role-based Avatars** — each avatar is a specialist agent, not a generic chatbot
4. **Multi-LLM routing** — Claude for writing, GPT-4o for coding, Gemini for summarization
5. **Audit logs** — every query logged per user, per department (GDPR/DPDP Act 2023 compliant)
6. **One dashboard for IT admin** — provision users, set data policies, see usage

---

## 3. TARGET AUDIENCE (VALIDATED)

### Primary Market: India B2B
- **IT/ITES companies**: TCS, Infosys, Wipro, mid-tier SaaS startups
- **BFSI**: HDFC, ICICI back-office ops, NBFCs
- **E-commerce/D2C**: Meesho, Zepto, Blinkit ops teams
- **Manufacturing + Pharma**: operations, compliance, documentation
- **Consulting/CA firms**: report writing, SOP creation, data analysis

### User Personas:
| Persona | Pain | Avatar Used |
|---|---|---|
| Software Engineer | Wants in-IDE-like help without leaving browser | Code Writer |
| HR Manager | Writes 50+ JDs and offer letters monthly | HR Assistant |
| Finance Analyst | Summarizes P&L reports, writes variance commentary | Finance Agent |
| Marketing Executive | Creates campaign copy, social captions, decks | Content Creator |
| Operations Lead | Documents SOPs, creates training material | SOP Maker |
| Sales Rep | Drafts email sequences, prepares pitch decks | Sales Agent |
| Project Manager | Sets up meetings, blocks calendars, sends updates | Scheduler Agent |

---

## 4. AVATAR ECOSYSTEM (The 9 Core Agents)

Each Avatar = a pre-prompted specialist agent with a distinct UI skin, personality, and toolset.

### Avatar 1 — CODE WRITER 🔵
- Code generation, debugging, PR review comments
- Languages: Python, JS, Java, SQL, Shell, React
- Features: syntax highlight output, copy-to-clipboard, GitHub Gist export
- LLM: GPT-4o or Claude Sonnet (user selects)

### Avatar 2 — MAIL MAVEN 📧
- Professional email drafting from bullet points
- Tone selector: Formal / Friendly / Assertive / Apologetic
- Reply generator: paste received email → get 3 reply options
- Bulk email template builder

### Avatar 3 — SOP ARCHITECT 📋
- Step-by-step SOP generation from process description
- Outputs: numbered steps, decision trees, RACI matrix
- Export: PDF, Word, Confluence-ready Markdown
- Templates: IT runbooks, HR onboarding, Finance month-end close

### Avatar 4 — DECK DESIGNER 🎨
- PowerPoint-ready slide outlines from a topic
- Structure: Executive Summary → Problem → Solution → Data → CTA
- Integrates with Google Slides API (insert slides directly)
- Output: downloadable .pptx or Google Slides link

### Avatar 5 — GRAMMAR GUARDIAN ✍️
- Paste any text → get corrected version with tracked changes view
- Tone adjustment (formal/casual/technical)
- Translate to 10 Indian regional + global languages
- Readability score (Flesch-Kincaid)

### Avatar 6 — SCHEDULER PRO 📅
- Natural language → Zoom/Google Meet link creation
- Calendar block: "Block Tuesday 3pm with Rahul and Priya for 1hr"
- Integrations: Google Calendar, Outlook Calendar, Zoom, MS Teams
- Smart conflict detection across teammates' calendars

### Avatar 7 — DATA ANALYST 📊
- Upload CSV/Excel → instant chart + insight generation
- Write SQL queries in plain English
- Financial ratio calculations, variance analysis
- Summarize dashboards into executive commentary

### Avatar 8 — HR HELPER 👥
- JD generation from role title + requirements
- Offer letter drafting, appraisal feedback writing
- Interview question bank by role and level
- Policy document summarizer (upload PDF → get FAQ)

### Avatar 9 — RESEARCH RANGER 🔍
- Web research + summarization (with citations)
- Competitor analysis from URL inputs
- Market sizing frameworks (TAM/SAM/SOM)
- News digest: daily briefing on selected topics

---

## 5. TECH STACK (Budget-Friendly, Mostly Free Tier)

### Frontend
| Layer | Tool | Cost |
|---|---|---|
| Framework | React 18 + Vite | Free |
| 3D Animations | Three.js + React Three Fiber | Free |
| UI Components | shadcn/ui + Tailwind CSS | Free |
| Motion/Transitions | Framer Motion | Free |
| Icons | Lucide React | Free |
| Avatar 3D Models | Ready Player Me (free tier) | Free |
| State Management | Zustand | Free |
| Chat UI | Custom (no library needed) | Free |

### Backend
| Layer | Tool | Cost |
|---|---|---|
| Runtime | Node.js + Express OR Python FastAPI | Free |
| Auth/SSO | Supabase Auth (Google OAuth, SAML) | Free tier |
| Database | Supabase PostgreSQL | Free tier (500MB) |
| File Storage | Supabase Storage | Free tier (1GB) |
| LLM Routing | LiteLLM (open source proxy) | Free |
| Queue/Jobs | Supabase Edge Functions | Free tier |
| Audit Logs | Supabase Realtime + custom table | Free |

### LLM APIs
| Model | Provider | Free/Paid |
|---|---|---|
| Claude 3.5 Sonnet | Anthropic | $3/million tokens |
| GPT-4o mini | OpenAI | $0.15/million tokens |
| Gemini 1.5 Flash | Google | Free tier (15 req/min) |
| Mistral 7B | Mistral AI | Free tier |
| Llama 3.1 8B | Groq API | Free tier (fast inference) |

### Integrations
| Feature | API | Free Tier |
|---|---|---|
| Google Calendar | Google Calendar API | Free |
| Gmail | Gmail API | Free |
| Zoom Meetings | Zoom OAuth API | Free |
| Google Slides | Google Slides API | Free |
| MS Teams (basic) | Microsoft Graph API | Free |

### Hosting
| Service | Platform | Cost/month |
|---|---|---|
| Frontend | Vercel (Hobby/Pro) | Free / ₹1,700 |
| Backend API | Railway.app or Render.com | Free / ₹800 |
| Database | Supabase | Free (development) |
| Domain | GoDaddy / Namecheap | ₹700/year |

---

## 6. SECURITY & COMPLIANCE ARCHITECTURE

### Data Privacy (Biggest Sales Point)
- **Org API keys**: Each organization provides their own LLM API keys — data routes to their private endpoint, not DEV's shared pool
- **No training on user data**: Enforced by using Anthropic/OpenAI API (no data used for training by default)
- **Data residency**: Supabase offers India region (Mumbai) — conversations stored in India
- **Zero log mode**: Orgs can enable "ephemeral mode" — no conversation history stored
- **DPDP Act 2023 compliance**: Data Processing Agreement template provided to orgs on signup

### Auth Architecture
```
User → SSO Login (Google/Microsoft/Okta SAML)
     → MFA (TOTP or SMS via org policy)
     → JWT Token (15min expiry)
     → Refresh Token (7 days, httpOnly cookie)
     → Role-based permissions (Admin / Power User / Standard)
```

### Audit Trail
- Every query: user_id, avatar_used, timestamp, tokens_used, model_used
- Admin dashboard: usage heatmap by department, model cost breakdown
- Export audit log as CSV (for compliance reporting)

---

## 7. UI/UX DESIGN LANGUAGE (2026 Standards)

### Visual Theme
- **Dark-first design** with glassmorphism panels (frosted glass cards)
- **3D animated background**: Three.js particle field reacting to mouse movement
- **Avatar selection**: 3D animated character cards (React Three Fiber + Spline)
- **Color palette**: Deep navy + electric violet + neon teal accents
- **Micro-animations**: Framer Motion on every state transition (avatar select, chat load, result appear)

### Key Screens
1. **Landing/Login** — 3D rotating "DEV" logo, SSO login button, org domain entry
2. **Avatar Selection** — 3D card carousel, each avatar has a name, role badge, and "best for" tags
3. **Chat Interface** — split-pane (avatar panel left, chat right), model selector dropdown, token counter
4. **Admin Dashboard** — usage analytics, user management, API key config, audit logs
5. **Settings** — theme, language, notification preferences, connected integrations

### Chat UX Features
- Streaming responses (token-by-token like ChatGPT)
- Code blocks with syntax highlighting + copy button
- File upload (PDF, CSV, DOCX — parsed and sent as context)
- Voice input (Web Speech API — free)
- Export chat: PDF / Markdown / Copy
- @mention teammates to share a conversation
- Prompt history sidebar (last 50 conversations)

---

## 8. MULTI-LLM ROUTING LOGIC

```
User selects Avatar → Avatar has default model → User can override

Code Writer    → Default: GPT-4o mini   → Options: Claude Sonnet, Gemini Pro
Mail Maven     → Default: Claude Sonnet  → Options: GPT-4o, Gemini Flash
SOP Architect  → Default: Claude Sonnet  → Options: GPT-4o, Mistral
Data Analyst   → Default: GPT-4o         → Options: Gemini Pro, Claude
Scheduler Pro  → Default: Gemini Flash   → Options: GPT-4o mini
Research Ranger→ Default: Gemini 1.5 Pro → Options: GPT-4o, Claude (web access)
Grammar Guard  → Default: Claude Haiku   → Options: GPT-4o mini (cheapest)
HR Helper      → Default: Claude Sonnet  → Options: GPT-4o
Deck Designer  → Default: GPT-4o         → Options: Claude Sonnet
```

LiteLLM acts as the unified proxy — single API format, routes to any provider.

---

## 9. SUBSCRIPTION & PRICING MODEL

### For Organizations (What You Sell)

| Plan | Price/seat/month | Seats | Features |
|---|---|---|---|
| **Starter** | ₹499 | 5–25 | 5 avatars, 100K tokens/seat, basic audit |
| **Growth** | ₹899 | 26–100 | All 9 avatars, 500K tokens/seat, integrations, full audit |
| **Enterprise** | ₹1,499 | 100+ | Custom LLM keys, SAML SSO, SLA, dedicated support |

### Your Revenue Model
- 25-seat Starter org = ₹12,475/month
- 50-seat Growth org = ₹44,950/month
- 5 orgs at Growth plan = ₹2.25 lakhs/month

---

## 10. YOUR DEVELOPMENT COST (India Budget)

### One-Time Setup
| Item | Cost |
|---|---|
| Domain (devai.in or similar) | ₹700/year |
| Anthropic API credits (dev + demo) | ₹2,000 |
| OpenAI API credits (dev + demo) | ₹1,500 |
| Vercel Pro (optional, free tier works for demo) | ₹0 (free tier) |
| Supabase (free tier for project demo) | ₹0 |
| **Total one-time** | **~₹4,200** |

### Monthly (while building / demo phase)
| Item | Cost |
|---|---|
| LLM API usage (light dev usage) | ₹500–₹1,500 |
| Hosting (Vercel + Railway free tiers) | ₹0 |
| Zoom API (free tier) | ₹0 |
| Google APIs (free quota) | ₹0 |
| **Total monthly** | **~₹500–₹1,500** |

**Estimated total project cost to build demo: ₹5,000–₹8,000**

---

## 11. DEVELOPMENT PHASES (College Timeline)

### Phase 1 — Foundation (Week 1–2)
- [ ] Set up React + Vite project
- [ ] Supabase project (auth + DB schema)
- [ ] Google OAuth login working
- [ ] Basic chat UI with one avatar (Mail Maven)
- [ ] LiteLLM proxy configured with Claude + GPT-4o

### Phase 2 — Core Avatars (Week 3–4)
- [ ] Avatar selection screen (3D cards with Framer Motion)
- [ ] Code Writer avatar (code output with highlighting)
- [ ] Grammar Guardian avatar
- [ ] SOP Architect avatar
- [ ] Multi-LLM model selector in UI

### Phase 3 — Power Features (Week 5–6)
- [ ] File upload + parsing (PDF → text context)
- [ ] Google Calendar integration (Scheduler Pro)
- [ ] Admin dashboard (usage stats)
- [ ] Audit log table
- [ ] 3D animated background (Three.js)

### Phase 4 — Polish + Demo (Week 7–8)
- [ ] All 9 avatars working
- [ ] Mobile responsive layout
- [ ] Demo org account setup
- [ ] Recorded walkthrough video
- [ ] Project documentation (README, architecture diagram, API docs)
- [ ] Deploy to production (Vercel + Railway)

---

## 12. WHAT MAKES THIS IMPRESSIVE FOR COLLEGE

### Technical Complexity (Marks-worthy)
- OAuth 2.0 + SAML SSO implementation
- Multi-provider LLM routing via proxy architecture
- Real-time streaming responses (WebSocket/SSE)
- File parsing pipeline (PDF → embeddings → RAG context)
- REST API with JWT auth + RBAC
- Google Calendar + Zoom API integrations
- 3D UI with Three.js

### Business Thinking (Differentiates from peers)
- Clear B2B pricing model
- Security/compliance architecture
- Target market analysis with personas
- Revenue projections
- Comparison vs GitHub Copilot / ChatGPT Enterprise

### Presentation Showstoppers
1. Live demo: "Watch me ask DEV to write an email, fix code, and book a meeting — in 60 seconds"
2. Show the admin dashboard with audit logs — no other student project has enterprise thinking
3. Explain the data privacy architecture — professors love this
4. Show 3D avatar selection screen — visual wow factor

---

## 13. RISKS & MITIGATIONS

| Risk | Mitigation |
|---|---|
| LLM API costs blow up | Set per-user token limits, use cheap models (Gemini Flash, Claude Haiku) for demos |
| Google Calendar OAuth approval takes time | Use mock/stub data for scheduling in demo if needed |
| 3D animations slow on low-end laptops | Add performance mode toggle (disable Three.js, use CSS only) |
| Too many features, nothing works well | **MVP rule: 3 avatars working perfectly > 9 avatars half-broken** |
| Judges don't understand enterprise angle | Prepare 2-min "elevator pitch" focusing on data privacy problem |

---

## 14. RECOMMENDED OPEN SOURCE TOOLS SUMMARY

| Purpose | Tool | Why |
|---|---|---|
| LLM Proxy | LiteLLM | One API for Claude + GPT + Gemini |
| Auth | Supabase Auth | Free, Google OAuth + SAML built-in |
| DB + Storage | Supabase | Postgres + file storage + realtime, all free |
| 3D UI | React Three Fiber + Spline | Best 2026 3D web experience |
| Animations | Framer Motion | Industry standard, easy |
| UI Kit | shadcn/ui | Clean, customizable, free |
| PDF parsing | pdf-parse (npm) | Free, server-side PDF to text |
| Code highlighting | Prism.js or Shiki | Free, beautiful |
| Charts (admin) | Recharts | Free, React-native |
| Voice input | Web Speech API | Browser-native, free |

---

*Blueprint version 1.0 — Ready for Development*
