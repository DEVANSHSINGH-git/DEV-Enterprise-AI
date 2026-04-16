# 🏛️ System Architecture Deep Dive

## Table of Contents
1. [High-Level Overview](#high-level-overview)
2. [Component Architecture](#component-architecture)
3. [Data Flow Diagrams](#data-flow-diagrams)
4. [Integration Patterns](#integration-patterns)
5. [Security Architecture](#security-architecture)

---

## High-Level Overview

### Layered Architecture Model

```
┌────────────────────────────────────────────────────────────────┐
│                    🎨 PRESENTATION LAYER                      │
│                     Streamlit Framework                        │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────────┐   │
│  │  Landing UI  │ │ Avatar Select │ │  Chat Interface      │   │
│  │  (Auth)      │ │  (Selector)   │ │  (Main Interaction)  │   │
│  └──────────────┘ └──────────────┘ └──────────────────────┘   │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────────┐   │
│  │ Admin Panel  │ │  Settings    │ │  Voice Interface     │   │
│  │ (Dashboard)  │ │  Page        │ │  (Audio I/O)         │   │
│  └──────────────┘ └──────────────┘ └──────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│            🔐 AUTHENTICATION & SESSION LAYER                   │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ AuthHandler: Email/Password, Google OAuth, Sessions    │   │
│  │ • Bcrypt password hashing                              │   │
│  │ • Session token management                             │   │
│  │ • Role-based access control (RBAC)                     │   │
│  │ • Session timeout enforcement                          │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│         🤖 AVATAR MANAGEMENT & ROUTING LAYER                   │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ BaseAvatar (Abstract Base Class)                       │   │
│  │ • Standardized interface for all avatars               │   │
│  │ • Common methods: process_input(), chat(), log()      │   │
│  │ • Context injection points                             │   │
│  └────────────────────────────────────────────────────────┘   │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ 10 Specialized Avatar Classes (Concrete)               │   │
│  │ CodeWriter │ DataAnalyst │ ResearchRanger │ etc.       │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│          🧠 LLM ORCHESTRATION & ROUTING ENGINE                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ LiteLLM Router: Intelligent Multi-Provider Routing     │   │
│  │ • Primary → Fallback → Degraded Mode                  │   │
│  │ • Cost optimization                                    │   │
│  │ • Latency optimization                                 │   │
│  │ • Token counting & budget tracking                     │   │
│  │ • Real-time stream processing                          │   │
│  └────────────────────────────────────────────────────────┘   │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ Supported Providers:                                   │   │
│  │ • Groq (llama-3.3-70b, llama-3.1-8b)                  │   │
│  │ • Google Gemini (gemini-2.0-flash, gemini-1.5-flash)  │   │
│  │ • OpenAI (gpt-4-turbo, gpt-3.5-turbo)                │   │
│  │ • Anthropic (claude-opus, claude-sonnet)              │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│          🔗 INTEGRATION LAYER (Enterprise Services)            │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ • Gmail API (OAuth 2.0) - Email management            │   │
│  │ • Google Calendar API - Scheduling                     │   │
│  │ • Telegram Bot API - Messaging                         │   │
│  │ • Twilio WhatsApp - Multi-channel messaging            │   │
│  │ • Tavily Search - Web intelligence                     │   │
│  │ • File Parser - Multi-format document processing       │   │
│  │ • Service Manager - Orchestration                      │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│        💾 PERSISTENCE & STATE MANAGEMENT LAYER                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ Primary: Supabase PostgreSQL                           │   │
│  │ Fallback: JSON in-memory storage                       │   │
│  │ Tables:                                                │   │
│  │ • users (authentication & profiles)                    │   │
│  │ • conversations (message history)                      │   │
│  │ • audit_logs (compliance & security)                   │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
                            ↓↑
┌────────────────────────────────────────────────────────────────┐
│       🛡️ SECURITY & COMPLIANCE LAYER                          │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ • PII Detection & Masking                              │   │
│  │ • Prompt Injection Prevention                          │   │
│  │ • Rate Limiting & Quota Management                     │   │
│  │ • Audit Trail Logging                                  │   │
│  │ • API Key Encryption                                   │   │
│  │ • Session Security                                     │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
```

---

## Component Architecture

### 1. Authentication Layer (`auth/`)

**Responsibility**: User authentication, session management, and access control

```python
AuthHandler
├── authenticate(email, password) → bool
├── register_user(email, password, name) → User
├── validate_session(session_token) → bool
├── generate_session_token(user_id) → str
└── logout(session_token) → None
```

**Key Features**:
- Email/password authentication with bcrypt hashing
- Google OAuth 2.0 integration
- Session token generation and validation
- Automatic session expiration

---

### 2. Avatar Management Layer (`avatars/`)

**Responsibility**: Avatar instantiation, routing, and execution

**Base Avatar Pattern**:
```python
class BaseAvatar:
    def __init__(self):
        self.name: str
        self.persona: str
        self.instructions: str
        
    def process_input(self, user_input: str) -> str
    def get_system_prompt(self) -> str
    def get_extra_context(self) -> dict
    def post_process(self, response: str) -> str
    def render_extra_ui(self) -> None
```

**10 Specialized Avatars**:
1. **CodeWriter** - Software development & system design
2. **DataAnalyst** - Data analysis & visualization
3. **ResearchRanger** - Research & knowledge synthesis
4. **CustomerSupport** - Customer service & support
5. **SchedulerPro** - Calendar & scheduling management
6. **HRHelper** - HR operations & compliance
7. **MailMaven** - Communication & correspondence
8. **GrammarGuardian** - Language & editing
9. **DeckDesigner** - Presentations & visual design
10. **SOPArchitect** - Process documentation

---

### 3. LLM Orchestration Layer (`llm/`)

**Responsibility**: Multi-provider LLM routing and management

**Router Architecture**:
```
User Input
    ↓
Router.route(prompt, avatar_type)
    ├─ Try PRIMARY provider (e.g., Groq)
    │   ├─ Success → Return response
    │   └─ Failure → Next
    ├─ Try FALLBACK provider (e.g., Gemini)
    │   ├─ Success → Return response
    │   └─ Failure → Next
    ├─ Try TERTIARY provider (e.g., OpenAI)
    │   ├─ Success → Return response
    │   └─ Failure → Next
    └─ DEGRADED MODE (Cached response or error)

Response → Token Counter → Budget Validator → Return to UI
```

**Key Components**:
- **router.py**: Intelligent provider selection logic
- **prompts.py**: System prompts and templates per avatar
- **streaming.py**: Non-blocking token stream processing
- **token_counter.py**: Tiktoken integration for budget tracking

---

### 4. Integration Layer (`integrations/`)

**Pattern**: Provider-specific client wrappers

```python
# Each integration follows this pattern:

class ServiceClient:
    def __init__(self, api_key: str)
    def authenticate(self) -> bool
    def perform_action(self, *args) → Result
    def health_check(self) → bool
```

**Service Integrations**:
- **Gmail**: Email composition, sending, retrieval
- **Google Calendar**: Meeting scheduling, conflict detection
- **Telegram**: Bot messaging & commands
- **WhatsApp**: Twilio-based messaging
- **Tavily**: Advanced web search with sources
- **File Parser**: PDF, DOCX, CSV, XLSX parsing

---

### 5. Database Layer (`database/`)

**Responsibility**: Persistence, querying, and data management

**Schema Design**:

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    name VARCHAR,
    auth_provider VARCHAR (email/google/demo),
    created_at TIMESTAMP,
    is_active BOOLEAN
);

-- Conversations table
CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    avatar_type VARCHAR,
    messages JSONB,
    token_count INT,
    created_at TIMESTAMP
);

-- Audit logs table
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    action VARCHAR,
    details JSONB,
    timestamp TIMESTAMP
);
```

**Fallback Storage**: JSON-based in-memory storage for demo/offline mode

---

### 6. Security Layer (`utils/security.py`)

**Responsibility**: Cryptographic operations and data protection

**Security Functions**:
- `hash_password()` - Bcrypt hashing
- `verify_password()` - Bcrypt verification
- `mask_pii()` - PII detection and masking
- `detect_injection()` - Prompt injection detection
- `encrypt_api_key()` - Key encryption
- `rate_limit_check()` - Request throttling

---

## Data Flow Diagrams

### User Interaction Flow

```
┌──────────────────┐
│   User Input     │
│   ("Analyze...")│
└──────┬───────────┘
       ↓
┌──────────────────────────┐
│ 1. Route to Avatar       │
│    (Detect intent)       │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 2. Get System Prompt     │
│    + Context Injection   │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 3. Select LLM Provider   │
│    (Cost/Latency opt)    │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 4. Call LLM API          │
│    (With Streaming)      │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 5. Process Response      │
│    (Post-processing)     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 6. Log & Store           │
│    (Audit + History)     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ 7. Render to User        │
│    (Progressive display) │
└──────────────────────────┘
```

### Multi-Provider Failover

```
Request with budget[100 tokens]
        ↓
[1] Try Groq (Cost: 1¢/1k)
    ├─ ✓ Success → Return [0.1¢ charged]
    └─ ✗ Fail/RateLimit → Next
        ↓
[2] Try Gemini (Cost: 0¢/1k)
    ├─ ✓ Success → Return [0¢ charged]
    └─ ✗ Fail → Next
        ↓
[3] Try OpenAI (Cost: 1 ¢/1k)
    ├─ ✓ Success → Return [0.1¢ charged]
    └─ ✗ Fail → Next
        ↓
[4] Degraded Mode
    └─ Return cached/error response
```

---

## Integration Patterns

### OAuth 2.0 Flow (Google)

```
1. User clicks "Login with Google"
2. Redirect to Google authorization endpoint
3. User grants permissions
4. Google redirects to callback URL with auth_code
5. Backend exchanges auth_code for access_token
6. Bot uses access_token for authorized API calls
7. Session token created in DEV database
```

### Service Integration Pattern

```python
class ServiceIntegration:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "API_ENDPOINT"
        self.session = requests.Session()
    
    def authenticate(self) -> bool:
        """Verify API key and connectivity."""
        response = self.session.get(
            f"{self.base_url}/health",
            headers={"Authorization": f"Bearer {self.api_key}"}
        )
        return response.status_code == 200
    
    def perform_action(self, payload: dict) -> dict:
        """Execute service action with error handling."""
        try:
            response = self.session.post(
                f"{self.base_url}/action",
                json=payload,
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=30
            )
            return response.json()
        except requests.exceptions.Timeout:
            return {"error": "Service timeout"}
```

---

## Security Architecture

### Authentication Flow
1. Email/Password → Bcrypt verification
2. Google OAuth → Token exchange & verification
3. Session → JWT token in secure cookie

### Data Protection
- **In Transit**: SSL/TLS encryption
- **At Rest**: Encrypted database fields (passwords, API keys)
- **In Memory**: Sensitive data cleared after use

### Rate Limiting Strategy
- Per-user token budget (daily limit)
- Per-session token budget (request limit)
- Provider-level API throttling
- Automatic fallback on rate limit exceeded

### Audit & Compliance
- All user actions logged to audit_logs table
- Immutable event recording
- Timestamps and user_id tracking
- Query audit trail by user/action/date

---

## Performance Optimization

### Caching Strategy
- LLM responses cached for identical prompts
- Avatar system prompts in memory
- Session data in Streamlit session state

### Async Operations
- Non-blocking token streaming
- Concurrent provider health checks
- Background audit logging

### Resource Management
- Token budget enforcement
- Connection pooling for databases
- Request timeout with retry logic

---

This architecture provides enterprise-grade scalability, reliability, and security while maintaining code clarity and extensibility.
