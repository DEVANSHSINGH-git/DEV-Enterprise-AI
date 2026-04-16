"""
DEV — Data Analyst Avatar
Data analysis, SQL generation, and visualization.
"""
import streamlit as st
import pandas as pd
from avatars.base_avatar import BaseAvatar


class DataAnalystAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("data_analyst")
        self.modes = [
            "Analyze Data", "Generate SQL", "Explain Chart",
            "Financial Analysis", "Executive Summary"
        ]

    def render_extra_ui(self):
        """Render data-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox("Analysis Mode", self.modes, key="data_mode")

        uploaded = st.file_uploader(
            "Upload data file",
            type=["csv", "xlsx", "xls"],
            key="data_upload",
        )
        if uploaded:
            try:
                if uploaded.name.endswith(".csv"):
                    df = pd.read_csv(uploaded)
                else:
                    df = pd.read_excel(uploaded)

                st.session_state["uploaded_df"] = df
                st.session_state["uploaded_df_name"] = uploaded.name

                with st.expander("📊 Data preview", expanded=True):
                    st.dataframe(df.head(10), use_container_width=True)
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.metric("Rows", f"{len(df):,}")
                    with col_b:
                        st.metric("Columns", len(df.columns))
                    with col_c:
                        st.metric("Missing Values", f"{df.isnull().sum().sum():,}")

            except Exception as e:
                st.error(f"Could not read file: {str(e)}")

    def get_extra_context(self) -> str:
        """Add dataframe info as context for the LLM."""
        df = st.session_state.get("uploaded_df")
        if df is None:
            return ""

        context_parts = [
            f"Dataset: {st.session_state.get('uploaded_df_name', 'uploaded_data')}",
            f"Shape: {df.shape[0]} rows × {df.shape[1]} columns",
            f"\nColumn info:",
        ]

        for col in df.columns:
            dtype = str(df[col].dtype)
            nulls = df[col].isnull().sum()
            unique = df[col].nunique()
            context_parts.append(f"  - {col} ({dtype}): {unique} unique values, {nulls} nulls")

        context_parts.append(f"\nFirst 5 rows (CSV format):\n{df.head().to_csv(index=False)}")

        # Add basic stats for numeric columns
        numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
        if numeric_cols:
            context_parts.append(f"\nNumeric summary:\n{df[numeric_cols].describe().to_string()}")

        return "\n".join(context_parts)

    def process_input(self, user_message: str, context: str = ""):
        """Add analysis mode context."""
        mode = st.session_state.get("data_mode", "Analyze Data")

        prefix = ""
        if mode == "Generate SQL":
            prefix = "Generate a SQL query (PostgreSQL syntax) for the following request:\n\n"
        elif mode == "Financial Analysis":
            prefix = "Perform financial analysis including ratios, trends, and variance:\n\n"
        elif mode == "Executive Summary":
            prefix = "Generate an executive summary of this data for leadership:\n\n"

        return prefix + user_message, context

    def render_charts(self, df: pd.DataFrame):
        """Auto-generate charts from dataframe."""
        import plotly.express as px

        numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
        if not numeric_cols:
            return

        st.markdown("### 📊 Auto-Generated Visualizations")

        # If there are date/time columns, try a time series
        date_cols = [c for c in df.columns if "date" in c.lower() or "time" in c.lower()]

        if date_cols and numeric_cols:
            fig = px.line(df, x=date_cols[0], y=numeric_cols[0],
                          title=f"{numeric_cols[0]} over {date_cols[0]}")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

        elif len(numeric_cols) >= 2:
            fig = px.scatter(df, x=numeric_cols[0], y=numeric_cols[1],
                             title=f"{numeric_cols[1]} vs {numeric_cols[0]}")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
