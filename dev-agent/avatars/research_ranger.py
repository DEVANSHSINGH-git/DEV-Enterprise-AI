"""
DEV — Research Ranger Avatar
Deep research, competitor analysis, and structured reports.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class ResearchRangerAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("research_ranger")
        self.modes = [
            "Research Report", "Competitor Analysis",
            "Market Sizing (TAM/SAM/SOM)", "Topic Summary", "News Briefing"
        ]

    def render_extra_ui(self):
        """Render research-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox("Research Mode", self.modes, key="research_mode")
        with col2:
            st.checkbox("Include web search", value=True, key="research_web_search")

        if st.session_state.get("research_mode") == "Competitor Analysis":
            st.text_area(
                "Competitor URLs or names (one per line)",
                key="competitor_list",
                height=80,
                placeholder="e.g.,\ncompetitor1.com\ncompetitor2.com",
            )

    def process_input(self, user_message: str, context: str = ""):
        """Add research mode context and web search results."""
        mode = st.session_state.get("research_mode", "Research Report")
        use_web = st.session_state.get("research_web_search", True)

        prefix = f"Research mode: {mode}\n\n"

        if mode == "Competitor Analysis":
            competitors = st.session_state.get("competitor_list", "")
            if competitors:
                prefix += f"Competitors to analyze:\n{competitors}\n\n"

        # Perform web search if enabled and Tavily is configured
        if use_web:
            web_results = self._web_search(user_message)
            if web_results:
                context = f"Web search results for context:\n\n{web_results}"

        return prefix + user_message, context

    def _web_search(self, query: str) -> str:
        """Perform web search via Tavily API."""
        from config.settings import TAVILY_API_KEY
        if not TAVILY_API_KEY:
            return ""

        try:
            from tavily import TavilyClient
            client = TavilyClient(api_key=TAVILY_API_KEY)
            results = client.search(query, max_results=5)

            formatted = []
            for r in results.get("results", []):
                formatted.append(
                    f"**{r.get('title', 'No title')}**\n"
                    f"URL: {r.get('url', '')}\n"
                    f"{r.get('content', '')[:300]}\n"
                )
            return "\n---\n".join(formatted)
        except Exception:
            return ""
