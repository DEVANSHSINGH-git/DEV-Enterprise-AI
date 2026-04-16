"""
DEV — HR Helper Avatar
HR documentation generation: JDs, offer letters, appraisals, interview questions.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class HRHelperAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("hr_helper")
        self.doc_types = [
            "Job Description", "Offer Letter", "Appraisal Feedback",
            "Interview Questions", "HR Policy", "Exit Interview Template"
        ]
        self.levels = ["Intern", "Junior", "Mid-Level", "Senior", "Lead", "Manager", "Director", "VP/CXO"]
        self.industries = [
            "Technology", "Finance", "Healthcare", "Consulting",
            "E-commerce", "Manufacturing", "Education", "General"
        ]

    def render_extra_ui(self):
        """Render HR-specific UI controls."""
        col1, col2, col3 = st.columns(3)
        with col1:
            st.selectbox("Document Type", self.doc_types, key="hr_doc_type")
        with col2:
            st.selectbox("Level", self.levels, key="hr_level")
        with col3:
            st.selectbox("Industry", self.industries, key="hr_industry")

        uploaded = st.file_uploader(
            "Upload existing document to improve (optional)",
            type=["pdf", "docx", "txt"],
            key="hr_upload",
        )
        if uploaded:
            from integrations.file_parser import parse_file
            content = parse_file(uploaded)
            if content:
                st.session_state["hr_doc_content"] = content
                with st.expander("📄 Document preview", expanded=False):
                    st.text(content[:1500])

    def process_input(self, user_message: str, context: str = ""):
        """Add HR document context."""
        doc_type = st.session_state.get("hr_doc_type", "Job Description")
        level = st.session_state.get("hr_level", "Mid-Level")
        industry = st.session_state.get("hr_industry", "General")

        prefix = (
            f"Document type: {doc_type}\n"
            f"Seniority level: {level}\n"
            f"Industry: {industry}\n\n"
            f"Generate the following {doc_type}:\n\n"
        )

        doc = st.session_state.get("hr_doc_content", "")
        if doc:
            context = f"Existing document to improve:\n\n{doc}"
            st.session_state["hr_doc_content"] = ""

        return prefix + user_message, context
