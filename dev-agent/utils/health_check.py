"""
DEV — Health Check & Startup Validation
Validates configuration, dependencies, and service connectivity at startup.
Can also be run standalone: python utils/health_check.py
"""
import sys
import os
import importlib
from datetime import datetime

# Add project root if running standalone
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def check_dependencies() -> list:
    """Verify all required Python packages are importable."""
    required = [
        ("streamlit", "streamlit"),
        ("litellm", "litellm"),
        ("dotenv", "python-dotenv"),
        ("plotly", "plotly"),
        ("pandas", "pandas"),
        ("PyPDF2", "PyPDF2"),
        ("docx", "python-docx"),
        ("openpyxl", "openpyxl"),
        ("supabase", "supabase"),
        ("tiktoken", "tiktoken"),
        ("httpx", "httpx"),
        ("PIL", "Pillow"),
    ]

    issues = []
    for module_name, package_name in required:
        try:
            importlib.import_module(module_name)
        except ImportError:
            issues.append(f"Missing package: {package_name} (pip install {package_name})")

    return issues


def check_configuration() -> list:
    """Validate critical configuration values."""
    issues = []

    from config.settings import (
        GROQ_API_KEY, GEMINI_API_KEY, has_any_llm_key,
        SUPABASE_URL, SUPABASE_ANON_KEY, APP_SECRET,
    )

    # LLM keys
    if not has_any_llm_key():
        issues.append("CRITICAL: No LLM API key configured. Add GROQ_API_KEY or GEMINI_API_KEY to .env")

    # App secret
    if APP_SECRET == "dev-secret-change-me":
        issues.append("WARNING: APP_SECRET_KEY is still the default. Set a unique value in .env for production.")

    # Env file
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    if not os.path.exists(env_path):
        issues.append("WARNING: .env file not found. Copy .env.example to .env and fill in your keys.")

    # Gitignore
    gitignore_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".gitignore")
    if os.path.exists(gitignore_path):
        with open(gitignore_path, "r") as f:
            content = f.read()
            if ".env" not in content:
                issues.append("SECURITY: .env is not in .gitignore! Secrets may be exposed.")
    else:
        issues.append("SECURITY: No .gitignore file found. Create one to protect .env and credentials.")

    return issues


def check_modules() -> list:
    """Verify all DEV application modules import correctly."""
    modules = [
        "config.settings",
        "config.avatars",
        "auth.auth_handler",
        "llm.router",
        "llm.prompts",
        "llm.streaming",
        "database.supabase_client",
        "database.audit",
        "database.conversations",
        "database.users",
        "integrations.gmail_service",
        "integrations.google_calendar",
        "integrations.telegram_bot",
        "integrations.whatsapp_service",
        "integrations.google_oauth",
        "integrations.service_manager",
        "integrations.web_search",
        "integrations.file_parser",
        "utils.ui_helpers",
        "utils.token_counter",
        "utils.export",
        "utils.guardrails",
        "utils.security",
        "avatars.base_avatar",
        "avatars.mail_maven",
        "avatars.scheduler_pro",
        "avatars.research_ranger",
        "avatars.code_writer",
        "avatars.sop_architect",
        "avatars.grammar_guardian",
        "avatars.deck_designer",
        "avatars.data_analyst",
        "avatars.hr_helper",
        "pages.landing",
        "pages.avatar_select",
        "pages.chat",
        "pages.admin",
        "pages.settings_page",
    ]

    issues = []
    for mod in modules:
        try:
            importlib.import_module(mod)
        except Exception as e:
            issues.append(f"Module import failed: {mod} — {type(e).__name__}: {e}")

    return issues


def check_services() -> dict:
    """Check all external service connections."""
    from integrations.service_manager import get_all_service_status, get_connection_summary
    return {
        "services": get_all_service_status(),
        "summary": get_connection_summary(),
    }


def run_full_health_check() -> dict:
    """
    Run all health checks and return a comprehensive report.

    Returns:
        dict with overall status, checks, and timestamp
    """
    report = {
        "timestamp": datetime.utcnow().isoformat(),
        "status": "healthy",
        "checks": {},
    }

    # Dependencies
    dep_issues = check_dependencies()
    report["checks"]["dependencies"] = {
        "status": "pass" if not dep_issues else "fail",
        "issues": dep_issues,
    }

    # Configuration
    config_issues = check_configuration()
    critical_config = [i for i in config_issues if i.startswith("CRITICAL")]
    report["checks"]["configuration"] = {
        "status": "fail" if critical_config else ("warn" if config_issues else "pass"),
        "issues": config_issues,
    }

    # Module imports
    module_issues = check_modules()
    report["checks"]["modules"] = {
        "status": "pass" if not module_issues else "fail",
        "issues": module_issues,
    }

    # Services
    try:
        svc = check_services()
        report["checks"]["services"] = {
            "status": "pass",
            "summary": svc["summary"],
            "details": {k: v["status"] for k, v in svc["services"].items()},
        }
    except Exception as e:
        report["checks"]["services"] = {
            "status": "fail",
            "issues": [str(e)],
        }

    # Overall status
    statuses = [c["status"] for c in report["checks"].values()]
    if "fail" in statuses:
        report["status"] = "degraded"
    elif "warn" in statuses:
        report["status"] = "warning"

    return report


# ──────────────────────────────────────────────
# Standalone CLI
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print(" DEV — Health Check Report")
    print("=" * 60)
    print()

    report = run_full_health_check()
    overall = report["status"].upper()

    status_icons = {"healthy": "✅", "warning": "⚠️", "degraded": "❌"}
    check_icons = {"pass": "✅", "warn": "⚠️", "fail": "❌"}

    print(f"  Overall: {status_icons.get(report['status'], '?')} {overall}")
    print(f"  Time:    {report['timestamp']}")
    print()

    for name, check in report["checks"].items():
        icon = check_icons.get(check["status"], "?")
        print(f"  {icon} {name.title()}")

        if "issues" in check and check["issues"]:
            for issue in check["issues"]:
                print(f"      → {issue}")

        if "summary" in check:
            s = check["summary"]
            print(f"      → {s['connected']}/{s['total']} services connected ({s['percentage']}%)")

        if "details" in check:
            for svc_name, svc_status in check["details"].items():
                svc_icon = "✅" if "connected" in svc_status.lower() or "ready" in svc_status.lower() else "⚪"
                print(f"        {svc_icon} {svc_name}: {svc_status}")

    print()
    print("=" * 60)
    sys.exit(0 if report["status"] == "healthy" else 1)
