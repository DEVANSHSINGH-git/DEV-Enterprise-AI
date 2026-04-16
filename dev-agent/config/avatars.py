"""
DEV — Avatar Registry
All 10 AI specialist avatars with their configurations.
"""

AVATAR_REGISTRY = {
    "code_writer": {
        "name": "Code Writer",
        "emoji": "💻",
        "tagline": "Your polyglot coding partner",
        "description": "Generate, debug, and review code in any language. Syntax-highlighted output with explanations.",
        "best_for": ["Software Engineers", "Developers", "DevOps"],
        "color": "#3B82F6",
        "gradient": "linear-gradient(135deg, #3B82F6, #1D4ED8)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "groq/mixtral-8x7b-32768",
        "category": "Technical",
        "features": [
            "Multi-language code generation",
            "Bug detection & fixing",
            "Code explanation & review",
            "Syntax-highlighted output",
        ],
        "input_modes": ["text", "code_paste", "file_upload"],
        "accepted_files": [".py", ".js", ".ts", ".java", ".cpp", ".go", ".rs", ".sql"],
    },
    "mail_maven": {
        "name": "Mail Maven",
        "emoji": "📧",
        "tagline": "Corporate email specialist",
        "description": "Draft professional emails from bullet points. Choose tone, get reply suggestions, and subject lines.",
        "best_for": ["Everyone", "Sales", "Marketing", "HR"],
        "color": "#8B5CF6",
        "gradient": "linear-gradient(135deg, #8B5CF6, #6D28D9)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "groq/llama-3.1-8b-instant",
        "category": "Communication",
        "features": [
            "Email from bullet points",
            "Tone selector (Formal/Friendly/Assertive/Apologetic)",
            "Reply generator (3 options)",
            "Subject line suggestions",
        ],
        "input_modes": ["text", "email_paste"],
        "accepted_files": [],
    },
    "sop_architect": {
        "name": "SOP Architect",
        "emoji": "📋",
        "tagline": "Process documentation expert",
        "description": "Create detailed SOPs with numbered steps, decision trees, and RACI matrices. Export-ready.",
        "best_for": ["Operations", "IT", "HR", "Quality"],
        "color": "#10B981",
        "gradient": "linear-gradient(135deg, #10B981, #059669)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "gemini/gemini-2.0-flash",
        "category": "Documentation",
        "features": [
            "Structured SOP generation",
            "RACI matrix builder",
            "Process type templates",
            "Export to Markdown/PDF",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".pdf", ".docx", ".txt"],
    },
    "grammar_guardian": {
        "name": "Grammar Guardian",
        "emoji": "✍️",
        "tagline": "Your personal editor & linguist",
        "description": "Fix grammar, improve clarity, adjust tone. See tracked changes with explanations.",
        "best_for": ["Everyone", "Content Writers", "Marketing"],
        "color": "#F59E0B",
        "gradient": "linear-gradient(135deg, #F59E0B, #D97706)",
        "default_model": "groq/llama-3.1-8b-instant",
        "fallback_model": "gemini/gemini-1.5-flash",
        "category": "Writing",
        "features": [
            "Grammar & spelling correction",
            "Tone adjustment",
            "Readability score",
            "Side-by-side diff view",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".txt", ".docx", ".md"],
    },
    "deck_designer": {
        "name": "Deck Designer",
        "emoji": "🎨",
        "tagline": "Presentation strategy expert",
        "description": "Create McKinsey-style slide outlines. Title + bullets + visual suggestions for each slide.",
        "best_for": ["Consulting", "Sales", "Marketing", "Leadership"],
        "color": "#EC4899",
        "gradient": "linear-gradient(135deg, #EC4899, #BE185D)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "gemini/gemini-2.0-flash",
        "category": "Creative",
        "features": [
            "Slide-by-slide outlines",
            "Audience targeting",
            "Visual suggestions per slide",
            "Export as Markdown",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".pdf", ".docx", ".txt"],
    },
    "scheduler_pro": {
        "name": "Scheduler Pro",
        "emoji": "📅",
        "tagline": "AI executive assistant",
        "description": "Parse natural language into calendar events. Smart scheduling with conflict detection.",
        "best_for": ["Project Managers", "Executives", "Admin"],
        "color": "#06B6D4",
        "gradient": "linear-gradient(135deg, #06B6D4, #0891B2)",
        "default_model": "gemini/gemini-2.0-flash",
        "fallback_model": "groq/llama-3.1-8b-instant",
        "category": "Productivity",
        "features": [
            "Natural language → calendar event",
            "Smart conflict detection",
            "Meeting agenda generation",
            "Google Calendar integration",
        ],
        "input_modes": ["text"],
        "accepted_files": [],
    },
    "data_analyst": {
        "name": "Data Analyst",
        "emoji": "📊",
        "tagline": "Data insights on demand",
        "description": "Upload CSV/Excel for instant analysis. SQL from plain English. Charts with Plotly.",
        "best_for": ["Finance", "Analytics", "Business Intelligence"],
        "color": "#14B8A6",
        "gradient": "linear-gradient(135deg, #14B8A6, #0D9488)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "gemini/gemini-2.0-flash",
        "category": "Analytics",
        "features": [
            "CSV/Excel instant analysis",
            "SQL query from plain English",
            "Chart generation (Plotly)",
            "Executive summary of data",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".csv", ".xlsx", ".xls"],
    },
    "hr_helper": {
        "name": "HR Helper",
        "emoji": "👥",
        "tagline": "Your HR documentation partner",
        "description": "Generate JDs, offer letters, appraisal feedback, interview questions. Bias-free and compliant.",
        "best_for": ["HR", "Recruiters", "People Ops"],
        "color": "#F472B6",
        "gradient": "linear-gradient(135deg, #F472B6, #DB2777)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "groq/llama-3.1-8b-instant",
        "category": "Human Resources",
        "features": [
            "Job description generator",
            "Offer letter drafting",
            "Appraisal feedback writer",
            "Interview question bank",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".pdf", ".docx", ".txt"],
    },
    "research_ranger": {
        "name": "Research Ranger",
        "emoji": "🔍",
        "tagline": "Deep research & analysis",
        "description": "Web research with citations. Competitor analysis, market sizing, and structured reports.",
        "best_for": ["Strategy", "Product", "Marketing", "Consulting"],
        "color": "#A855F7",
        "gradient": "linear-gradient(135deg, #A855F7, #7C3AED)",
        "default_model": "groq/llama-3.1-70b-versatile",
        "fallback_model": "gemini/gemini-2.0-flash",
        "category": "Research",
        "features": [
            "Web search + summarization",
            "Competitor analysis",
            "Structured research reports",
            "Citation tracking",
        ],
        "input_modes": ["text"],
        "accepted_files": [],
    },
    "customer_support": {
        "name": "Customer Support",
        "emoji": "🎧",
        "tagline": "AI-powered customer support agent",
        "description": "Draft professional support responses, handle tickets, suggest FAQs, and manage escalations across channels.",
        "best_for": ["Customer Service", "Support Teams", "Help Desk", "CX Managers"],
        "color": "#EF4444",
        "gradient": "linear-gradient(135deg, #EF4444, #DC2626)",
        "default_model": "groq/llama-3.3-70b-versatile",
        "fallback_model": "groq/llama-3.1-8b-instant",
        "category": "Support",
        "features": [
            "Ticket response drafting",
            "FAQ suggestion engine",
            "Multi-channel formatting",
            "Escalation workflows",
            "Follow-up templates",
        ],
        "input_modes": ["text", "file_upload"],
        "accepted_files": [".txt", ".pdf", ".csv"],
    },
}


def get_avatar(avatar_id: str) -> dict:
    """Get avatar configuration by ID."""
    return AVATAR_REGISTRY.get(avatar_id, {})


def get_all_avatars() -> dict:
    """Get all avatar configurations."""
    return AVATAR_REGISTRY


def get_avatar_names() -> list:
    """Get list of avatar IDs."""
    return list(AVATAR_REGISTRY.keys())


def get_avatars_by_category() -> dict:
    """Group avatars by category."""
    categories = {}
    for avatar_id, avatar in AVATAR_REGISTRY.items():
        cat = avatar["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append((avatar_id, avatar))
    return categories
