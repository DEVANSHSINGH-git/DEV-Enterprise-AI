"""
DEV — Code Writer Avatar
Expert polyglot code generation, debugging, and review.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class CodeWriterAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("code_writer")
        self.languages = [
            "Python", "JavaScript", "TypeScript", "Java", "C++", "C#",
            "Go", "Rust", "SQL", "Shell/Bash", "React/JSX", "HTML/CSS",
            "PHP", "Ruby", "Swift", "Kotlin"
        ]
        self.modes = ["Generate Code", "Debug/Fix Code", "Explain Code", "Review Code"]

    def render_extra_ui(self):
        """Render code-specific UI elements."""
        col1, col2 = st.columns(2)
        with col1:
            mode = st.selectbox(
                "Mode",
                self.modes,
                key="code_mode",
                help="Choose what you want to do",
            )
        with col2:
            lang = st.selectbox(
                "Language (optional)",
                ["Auto-detect"] + self.languages,
                key="code_lang",
            )

        # File upload for code files
        uploaded = st.file_uploader(
            "Upload code file (optional)",
            type=["py", "js", "ts", "java", "cpp", "go", "rs", "sql", "sh", "jsx", "tsx", "cs"],
            key="code_upload",
        )
        if uploaded:
            content = uploaded.read().decode("utf-8", errors="replace")
            st.session_state["uploaded_code"] = content
            with st.expander("📄 Uploaded file preview", expanded=False):
                st.code(content[:2000], language=self._detect_lang_ext(uploaded.name))

    def process_input(self, user_message: str, context: str = ""):
        """Add code mode context to the message."""
        mode = st.session_state.get("code_mode", "Generate Code")
        lang = st.session_state.get("code_lang", "Auto-detect")

        prefix = ""
        if mode == "Debug/Fix Code":
            prefix = "DEBUG AND FIX the following code. Show the corrected version and explain each fix:\n\n"
        elif mode == "Explain Code":
            prefix = "EXPLAIN the following code in detail. Break down what each section does:\n\n"
        elif mode == "Review Code":
            prefix = "REVIEW the following code for bugs, security issues, and improvements:\n\n"

        if lang != "Auto-detect":
            prefix += f"Language: {lang}\n\n"

        # Include uploaded code as context
        uploaded_code = st.session_state.get("uploaded_code", "")
        if uploaded_code:
            context = f"```\n{uploaded_code}\n```"
            st.session_state["uploaded_code"] = ""  # Clear after use

        return prefix + user_message, context

    def _detect_lang_ext(self, filename: str) -> str:
        """Detect language from file extension for syntax highlighting."""
        ext_map = {
            ".py": "python", ".js": "javascript", ".ts": "typescript",
            ".java": "java", ".cpp": "cpp", ".go": "go", ".rs": "rust",
            ".sql": "sql", ".sh": "bash", ".jsx": "jsx", ".tsx": "tsx",
            ".cs": "csharp",
        }
        for ext, lang in ext_map.items():
            if filename.endswith(ext):
                return lang
        return "text"
