"""
DEV — Admin Dashboard
Usage analytics, user management, and audit logs.
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from utils.ui_helpers import render_page_header, render_metric_card, render_small_logo, render_nav_header
from database.audit import get_usage_stats
from database.users import get_org_users
from auth.auth_handler import is_admin
from config.avatars import get_avatar


def render_admin_page():
    """Render the admin dashboard."""
    # Role-gate: only admins can access
    if not is_admin():
        st.warning("Access denied. Admin privileges required.")
        if st.button("Back to Avatars"):
            st.session_state["current_page"] = "avatar_select"
            st.rerun()
        return

    # Sidebar navigation
    with st.sidebar:
        render_small_logo()
        st.markdown("---")
        if st.button("🤖 Back to Avatars", use_container_width=True, key="admin_back_avatars"):
            st.session_state["current_page"] = "avatar_select"
            st.rerun()
        if st.session_state.get("current_avatar"):
            if st.button("💬 Back to Chat", use_container_width=True, key="admin_back_chat"):
                st.session_state["current_page"] = "chat"
                st.rerun()
        if st.button("⚙️ Settings", use_container_width=True, key="admin_settings"):
            st.session_state["current_page"] = "settings"
            st.rerun()
        if st.button("🚪 Logout", use_container_width=True, key="admin_logout"):
            from auth.auth_handler import logout
            logout()
            st.session_state["current_page"] = "landing"
            st.rerun()

    render_page_header(
        "Admin Dashboard",
        "Real-time usage analytics, user management, and comprehensive audit trail",
        "📊"
    )

    # Get stats
    stats = get_usage_stats()

    # === KPI CARDS ===
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card("Total Queries", f"{stats['total_queries']:,}", "📈", "#7C3AED")
    with col2:
        render_metric_card("Tokens Used", f"{stats['total_tokens']:,}", "🔤", "#06B6D4")
    with col3:
        render_metric_card("Active Users", f"{len(stats['user_usage']):,}", "👥", "#10B981")
    with col4:
        est_cost = stats['total_tokens'] * 0.00000015  # rough estimate for free models
        render_metric_card("Est. Cost", f"${est_cost:.2f}", "💰", "#F59E0B")

    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)

    # === CHARTS ===
    tab_usage, tab_users, tab_audit = st.tabs(["📈 Usage Analytics", "👥 User Management", "📋 Audit Logs"])

    with tab_usage:
        col_left, col_right = st.columns(2)

        with col_left:
            # Avatar Usage Pie Chart
            if stats["avatar_usage"]:
                avatar_data = []
                for aid, count in stats["avatar_usage"].items():
                    av = get_avatar(aid)
                    name = av.get("name", aid) if av else aid
                    color = av.get("color", "#7C3AED") if av else "#7C3AED"
                    avatar_data.append({"Avatar": name, "Queries": count, "Color": color})

                df_avatar = pd.DataFrame(avatar_data)
                fig = px.pie(
                    df_avatar, names="Avatar", values="Queries",
                    title="Queries by Avatar",
                    color_discrete_sequence=px.colors.qualitative.Set3,
                    hole=0.4,
                )
                fig.update_layout(
                    template="plotly_white",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#475569"),
                    title_font_size=14,
                    legend=dict(font=dict(size=10)),
                    height=350,
                )
                st.plotly_chart(fig, use_container_width=True)

        with col_right:
            # Model Usage Bar Chart
            if stats["model_usage"]:
                df_model = pd.DataFrame([
                    {"Model": k.split("/")[-1], "Queries": v}
                    for k, v in stats["model_usage"].items()
                ])
                fig = px.bar(
                    df_model, x="Model", y="Queries",
                    title="Queries by Model",
                    color="Queries",
                    color_continuous_scale=["#7C3AED", "#06B6D4"],
                )
                fig.update_layout(
                    template="plotly_white",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#475569"),
                    title_font_size=14,
                    showlegend=False,
                    height=350,
                )
                st.plotly_chart(fig, use_container_width=True)

        # Daily Usage Trend
        if stats["daily_usage"]:
            df_daily = pd.DataFrame([
                {"Date": k, "Queries": v}
                for k, v in sorted(stats["daily_usage"].items())
            ])
            fig = px.area(
                df_daily, x="Date", y="Queries",
                title="Daily Query Volume (Last 30 Days)",
                color_discrete_sequence=["#7C3AED"],
            )
            fig.update_layout(
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                title_font_size=14,
                xaxis_title="",
                height=300,
            )
            fig.update_traces(fill="tozeroy", fillcolor="rgba(124, 58, 237, 0.15)")
            st.plotly_chart(fig, use_container_width=True)

        # User Query Distribution
        if stats["user_usage"]:
            df_users = pd.DataFrame([
                {"User": k, "Queries": v}
                for k, v in sorted(stats["user_usage"].items(), key=lambda x: x[1], reverse=True)
            ])
            fig = px.bar(
                df_users, x="User", y="Queries",
                title="Queries by User",
                color="Queries",
                color_continuous_scale=["#06B6D4", "#7C3AED"],
            )
            fig.update_layout(
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#475569"),
                title_font_size=14,
                showlegend=False,
                height=300,
            )
            st.plotly_chart(fig, use_container_width=True)

    with tab_users:
        st.markdown("### 👥 Organization Users")
        users = get_org_users(st.session_state.get("org_id", "demo-org"))

        if users:
            df = pd.DataFrame(users)
            display_cols = [c for c in ["name", "email", "role", "tokens_used"] if c in df.columns]
            if display_cols:
                st.dataframe(
                    df[display_cols],
                    use_container_width=True,
                    column_config={
                        "name": st.column_config.TextColumn("Name", width="medium"),
                        "email": st.column_config.TextColumn("Email", width="large"),
                        "role": st.column_config.TextColumn("Role", width="small"),
                        "tokens_used": st.column_config.NumberColumn("Tokens Used", format="%d"),
                    },
                    hide_index=True,
                )

    with tab_audit:
        st.markdown("### 📋 Audit Trail")
        logs = stats.get("logs", [])

        if logs:
            df_logs = pd.DataFrame(logs)
            display_cols = [c for c in ["created_at", "user_email", "avatar", "model", "tokens_used", "action"]
                           if c in df_logs.columns]
            if display_cols:
                df_display = df_logs[display_cols].head(50)
                if "created_at" in df_display.columns:
                    df_display["created_at"] = pd.to_datetime(df_display["created_at"]).dt.strftime("%Y-%m-%d %H:%M")

                st.dataframe(
                    df_display,
                    use_container_width=True,
                    column_config={
                        "created_at": st.column_config.TextColumn("Timestamp", width="medium"),
                        "user_email": st.column_config.TextColumn("User", width="medium"),
                        "avatar": st.column_config.TextColumn("Avatar", width="small"),
                        "model": st.column_config.TextColumn("Model", width="medium"),
                        "tokens_used": st.column_config.NumberColumn("Tokens", format="%d"),
                        "action": st.column_config.TextColumn("Action", width="small"),
                    },
                    hide_index=True,
                )

                # Export audit log
                csv_data = df_display.to_csv(index=False)
                st.download_button(
                    "📥 Export Audit Log (CSV)",
                    data=csv_data,
                    file_name="dev_audit_log.csv",
                    mime="text/csv",
                    key="export_audit",
                )
        else:
            st.info("No audit logs yet. Start chatting to generate activity!")
