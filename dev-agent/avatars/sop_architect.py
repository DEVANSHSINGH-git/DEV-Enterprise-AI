"""
DEV — SOP Architect Avatar
Standard Operating Procedure generation and process documentation.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class SOPArchitectAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("sop_architect")
        self.process_types = [
            "IT Operations", "HR Process", "Finance Process",
            "Operations", "Compliance", "Customer Support", "Custom"
        ]
        self.output_formats = ["Full SOP", "Quick Checklist", "RACI Matrix", "Decision Tree"]

    def render_extra_ui(self):
        """Render SOP-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox(
                "Process Type",
                self.process_types,
                key="sop_process_type",
            )
        with col2:
            st.selectbox(
                "Output Format",
                self.output_formats,
                key="sop_output_format",
            )

        uploaded = st.file_uploader(
            "Upload existing document to improve (optional)",
            type=["pdf", "docx", "txt"],
            key="sop_upload",
        )
        if uploaded:
            from integrations.file_parser import parse_file
            content = parse_file(uploaded)
            if content:
                st.session_state["sop_doc_content"] = content
                with st.expander("📄 Document preview", expanded=False):
                    st.text(content[:1500] + ("..." if len(content) > 1500 else ""))

    def process_input(self, user_message: str, context: str = ""):
        """Add process type and format context."""
        ptype = st.session_state.get("sop_process_type", "Custom")
        fmt = st.session_state.get("sop_output_format", "Full SOP")

        prefix = f"Process domain: {ptype}\nOutput format: {fmt}\n\n"

        if fmt == "RACI Matrix":
            prefix += "Generate a RACI matrix (Responsible, Accountable, Consulted, Informed) for:\n\n"
        elif fmt == "Quick Checklist":
            prefix += "Generate a concise step-by-step checklist for:\n\n"
        elif fmt == "Decision Tree":
            prefix += "Generate a decision tree with IF/THEN branches for:\n\n"

        doc_content = st.session_state.get("sop_doc_content", "")
        if doc_content:
            context = f"Existing document content to improve:\n\n{doc_content}"
            st.session_state["sop_doc_content"] = ""

        return prefix + user_message, context
