# DEV — Enterprise AI Framework & Architecture

**April 2026** | Enterprise-Grade AI Agent Orchestration

---

## 🏗️ Framework Overview

**DEV** is a **custom-built enterprise AI orchestration framework** designed for multi-agent conversation, specialized task handling, and seamless LLM routing. It's **NOT** using Microsoft Agent Framework or OpenAI Agents SDK, but rather a tailored solution built on proven technologies.

### Technology Stack

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend Layer                        │
│  Streamlit 1.38+ | Premium Dark Theme | 3D CSS Cards   │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│                 Application Layer                        │
│  Avatar Classes | Base Avatar | Avatar-Specific UI      │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│               Orchestration Layer                        │
│  LLM Routing | Message Building | Context Management    │
│  Token Counting | Streaming Response | Voice Integration │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│                    LLM Layer                             │
│  LiteLLM 1.50+ | Multi-Model Support | Router           │
│  Groq | OpenAI | Anthropic | HuggingFace | More        │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│              Supporting Services                         │
│ Database | Auth | Audit | Voice | Integrations         │
│ Supabase | Tavily | Google APIs | Telegram | WhatsApp  │
└─────────────────────────────────────────────────────────┘
```

---

## 🤖 Core Architecture Components

### 1. **Custom Avatar Framework**

Instead of using pre-built agent frameworks, DEV implements a custom **Avatar-based architecture**:

```python
# Base Avatar Class (avatars/base_avatar.py)
class BaseAvatar:
    - Avatar ID & Configuration
    - System Prompt Management
    - Model Selection & Fallback
    - Pre/Post Processing Hooks
    - Chat Orchestration
    - Extra Context & UI Rendering
```

**Each Avatar inherits from BaseAvatar and specializes for a domain:**

- **Code Writer** → Code generation, debugging, refactoring
- **Mail Maven** → Email composition, professional communication
- **SOP Architect** → Process documentation, workflows
- **Grammar Guardian** → Writing refinement, grammar checking
- **Deck Designer** → Presentation creation & optimization
- **Scheduler Pro** → Calendar management, time optimization
- **Data Analyst** → Data insights, visualization, queries
- **HR Helper** → Recruitment, HR documentation
- **Research Ranger** → Literature review, research synthesis
- **Customer Support** → Support ticket handling, resolution

### 2. **LiteLLM-Based Model Router**

**NOT** using fixed model endpoints. Instead:

```python
# llm/streaming.py
- LiteLLM handles 100+ model APIs
- Dynamic model selection per avatar
- Automatic fallback on API failures
- Token estimation & cost tracking
- Streaming response handling
```

**Supported Models:**
- OpenAI (GPT-4, GPT-3.5)
- Anthropic (Claude)
- Groq (Fastest inference)
- Google (PaLM, Gemini)
- HuggingFace (Open-source models)
- Azure OpenAI
- And 100+ more via LiteLLM

### 3. **Message Building & Context Management**

```python
# llm/prompts.py & llm/streaming.py
- Conversation history management
- System prompt injection
- Context window optimization
- Token counting via tiktoken
- Streaming response assembly
```

### 4. **Database & Persistence**

```python
# database/
- Supabase PostgreSQL backend
- Conversation storage
- User session management
- Audit logging
- Document storage
```

### 5. **Authentication & Authorization**

```python
# auth/auth_handler.py
- Email-based authentication
- Admin role management
- Session persistence
- Logout/sign-out handling
```

### 6. **Voice & Multimodal Integration**

```python
# utils/voice.py
- Speech-to-text (Whisper-based)
- Text-to-speech (ElevenLabs/Google)
- Real-time audio streaming
- Voice mode toggle
```

### 7. **Integration Services**

```python
# integrations/
- Telegram Bot API
- WhatsApp Business API
- Google Drive & Workspace
- Tavily for web search
- PDF, DOCX, XLSX parsing
```

---

## 🔄 Request/Response Flow

```
User Input (Text/Voice)
        │
        ▼
┌─────────────────────────────┐
│  Avatar Selection           │
│  (Get avatar config)        │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Pre-Processing             │
│  (Avatar-specific)          │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Build Messages             │
│  (System + History + New)   │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Route via LiteLLM          │
│  (Model selection)          │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Get Streaming Response     │
│  (Token counting)           │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Post-Processing            │
│  (Avatar-specific)          │
└────────────┬────────────────┘
             │
        ▼
┌─────────────────────────────┐
│  Render in UI + Save        │
│  (Database + Audit Log)     │
└────────────┬────────────────┘
             │
        ▼
User Sees Response (Chat UI)
```

---

## 📊 Why NOT Microsoft Agent Framework?

### Our Custom Approach vs. Microsoft Agent Framework

| Aspect | DEV Custom | Microsoft Agent Framework |
|--------|-----------|--------------------------|
| **Flexibility** | 🎯 100% custom per avatar | ⚙️ Standard patterns |
| **Model Support** | 🌐 100+ via LiteLLM | 🔒 Azure-only |
| **Development** | ⚡ Rapid iteration | 📋 More boilerplate |
| **Cost** | 💰 Multi-provider pricing | 💵 Azure premium |
| **Learning Curve** | 📚 Python-focused | 📚 Complex framework |
| **Real-time Streaming** | ✅ Yes, optimized | ✅ Yes |
| **Voice Integration** | ✅ Built-in | ⚙️ Via Azure services |
| **Database** | 🗄️ Supabase/PostgreSQL | 🔗 Azure Cosmos DB |
| **Deployment** | 🚀 Anywhere (Streamlit) | ☁️ Azure App Service |

**DEV's custom framework is optimized for:**
- ✅ Fast development cycles
- ✅ Multi-provider LLM support
- ✅ Voice-first interactions
- ✅ Avatar specialization
- ✅ Cost efficiency
- ✅ Privacy-first deployment

---

## 🏆 Key Design Decisions

### 1. **Avatar-over-Task Framework**
Instead of task-based agents, we designed **avatar-based specialists**—each with personality, expertise, and customized workflows.

### 2. **LiteLLM for Model Routing**
Decoupled from any single LLM provider. Enables:
- Cost optimization (use cheapest model for task)
- Provider fallback (if OpenAI down, switch to Anthropic)
- Experimental models without lock-in

### 3. **Streamlit for Frontend**
- Rapid UI iteration
- Real-time interactivity
- Built-in components
- No JavaScript complexity

### 4. **Supabase for Backend**
- PostgreSQL reliability
- Real-time sync
- Auth built-in
- Open-source-friendly

### 5. **Voice-First Integration**
Unlike most AI frameworks, voice is **first-class**, not an afterthought.

---

## 🚀 Deployment Architecture

```
┌──────────────────────────────────────────────────────┐
│         Production Deployment                        │
├──────────────────────────────────────────────────────┤
│                                                       │
│  ┌────────────────┐  ┌──────────────────┐           │
│  │  Users (Web)   │  │ Users (Mobile)   │           │
│  └────────┬───────┘  └────────┬─────────┘           │
│           │                   │                      │
│           └───────────┬───────┘                      │
│                       │                              │
│           ┌───────────▼─────────────┐                │
│           │  Streamlit (Port 8501)  │                │
│           │  or Custom Web Server   │                │
│           └───────────┬─────────────┘                │
│                       │                              │
│      ┌────────────────▼────────────────┐             │
│      │  DEV Application Layer          │             │
│      │  (Avatar Orchestration)         │             │
│      └────────────────┬────────────────┘             │
│                       │                              │
│      ┌────────────────▼────────────────┐             │
│      │  LiteLLM Router                 │             │
│      │  (Multi-provider LLM access)    │             │
│      └────────────────┬────────────────┘             │
│                       │                              │
│      ┌────────────────▼────────────────┐             │
│      │  External Services              │             │
│      │  - OpenAI / Anthropic / Groq    │             │
│      │  - Supabase Database            │             │
│      │  - Tavily (Search)              │             │
│      │  - Telegram / WhatsApp APIs     │             │
│      │  - Google Workspace             │             │
│      └────────────────────────────────┘             │
└──────────────────────────────────────────────────────┘
```

---

## 🔐 Security & Privacy

- ✅ End-to-end encrypted conversations (via HTTPS)
- ✅ API keys managed in `.env` (never in code)
- ✅ Audit logging for all interactions
- ✅ User authentication via email
- ✅ Role-based access control (Admin/User)
- ✅ No data stored without consent
- ✅ GDPR-compliant architecture

---

## 📈 Scalability

**Current Setup:**
- Single Streamlit server on Port 8501
- Supabase handles database scale
- LiteLLM distributes LLM API calls

**Enterprise Scale (Future):**
- Kubernetes deployment for horizontal scaling
- Load balancer (Nginx/HAProxy)
- Redis for caching & session management
- Message queue (Celery/RabbitMQ) for async tasks
- CDN for static assets

---

## 🛠️ Development Model

**Microservices architecture within Streamlit:**

```
avatars/          → Avatar classes (domain experts)
config/           → Configuration & constants
database/         → Supabase operations
llm/              → LLM routing & prompts
utils/            → Helpers (token counting, export, etc)
integrations/     → Third-party services
views/            → Streamlit UI pages
auth/             → Authentication
```

Each component is **loosely coupled**, allowing:
- ✅ Independent avatar development
- ✅ Easy LLM model swaps
- ✅ Service integration without affecting core
- ✅ Rapid feature iteration

---

## 📝 Summary

**DEV is NOT a wrapper around Microsoft Agent Framework or other pre-built frameworks.**

Instead, it's a **purpose-built orchestration system** that combines:
1. **Custom avatar classes** for specialization
2. **LiteLLM** for flexible LLM routing
3. **Streamlit** for rapid UI development
4. **Supabase** for reliable backend
5. **Voice & integrations** as core features

This approach provides:
- 🎯 Maximum flexibility
- 💰 Cost efficiency
- 🚀 Rapid development
- 🔐 Privacy-first design
- 🌐 Multi-provider support
- 🎤 Voice-first experience

---

## 🤝 Contributing

To extend DEV:

1. **Add New Avatar**: Create `avatars/your_specialist.py` inheriting from `BaseAvatar`
2. **Add LLM Model**: Update `.env` with new provider keys; LiteLLM handles the rest
3. **Add Integration**: Create `integrations/your_service.py`
4. **Add UI Page**: Create `views/your_page.py`

---

**Built with ❤️ for Enterprise AI Productivity | April 2026**
