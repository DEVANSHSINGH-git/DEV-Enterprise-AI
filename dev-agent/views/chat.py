"""
DEV — Main Chat Interface
The core chat page with streaming responses, avatar-specific UI, and export.
"""
import streamlit as st
from config.avatars import get_avatar
from config.settings import get_available_models, get_default_model, has_any_llm_key
from llm.prompts import get_avatar_greeting
from llm.streaming import build_messages, get_streaming_response
from llm.prompts import get_system_prompt
from database.conversations import save_conversation
from database.audit import log_action
from utils.token_counter import estimate_tokens, format_token_count
from utils.export import export_as_markdown, get_download_buffer
from utils.ui_helpers import (
    render_chat_header, render_feature_pills, render_empty_state,
    render_small_logo, get_avatar_icon_html,
)
from utils.guardrails import run_all_guardrails
from utils.voice import speech_to_text, text_to_speech, get_audio_player_html, audio_hash

import os
_THUMB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "avatars", "thumbs")


def _get_avatar_instance(avatar_id: str):
    """Get the avatar class instance for avatar-specific UI/logic."""
    avatar_map = {
        "code_writer": ("avatars.code_writer", "CodeWriterAvatar"),
        "mail_maven": ("avatars.mail_maven", "MailMavenAvatar"),
        "sop_architect": ("avatars.sop_architect", "SOPArchitectAvatar"),
        "grammar_guardian": ("avatars.grammar_guardian", "GrammarGuardianAvatar"),
        "deck_designer": ("avatars.deck_designer", "DeckDesignerAvatar"),
        "scheduler_pro": ("avatars.scheduler_pro", "SchedulerProAvatar"),
        "data_analyst": ("avatars.data_analyst", "DataAnalystAvatar"),
        "hr_helper": ("avatars.hr_helper", "HRHelperAvatar"),
        "research_ranger": ("avatars.research_ranger", "ResearchRangerAvatar"),
        "customer_support": ("avatars.customer_support", "CustomerSupportAvatar"),
    }
    if avatar_id in avatar_map:
        module_name, class_name = avatar_map[avatar_id]
        import importlib
        module = importlib.import_module(module_name)
        cls = getattr(module, class_name)
        return cls()
    return None


def render_chat_page():
    """Render the main chat interface."""
    avatar_id = st.session_state.get("current_avatar", "mail_maven")
    avatar_config = get_avatar(avatar_id)

    if not avatar_config:
        st.error("No avatar selected. Please go back and select an avatar.")
        return

    # Initialize messages
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Get avatar instance for custom UI
    avatar_instance = _get_avatar_instance(avatar_id)

    # === SIDEBAR ===
    with st.sidebar:
        render_small_logo()
        st.markdown("---")

        # Avatar badge with PNG image — native Streamlit rendering
        thumb_path = os.path.join(_THUMB_DIR, f"{avatar_id}.jpg")
        badge_cols = st.columns([1, 3])
        with badge_cols[0]:
            if os.path.exists(thumb_path):
                st.image(thumb_path, width=48)
        with badge_cols[1]:
            st.markdown(f"""
            <div style="padding-top: 0.3rem;">
                <div style="color: {avatar_config['color']}; font-weight: 700; font-size: 0.95rem; letter-spacing: -0.01em;">
                    {avatar_config['name']}
                </div>
                <div style="font-size: 0.68rem; color: #706E8A; margin-top: 0.1rem;">Specialist AI Agent</div>
            </div>
            """, unsafe_allow_html=True)

        if st.button("🔄 Switch Avatar", use_container_width=True, key="switch_avatar_btn"):
            st.session_state["current_page"] = "avatar_select"
            st.rerun()

        st.markdown("---")

        # Model selector
        st.markdown("""<p style='color: #706E8A; font-size: 0.72rem; font-weight: 600;
            letter-spacing: 0.08em; text-transform: uppercase;'>&#129504; AI MODEL</p>""",
                    unsafe_allow_html=True)
        available = get_available_models()
        if available:
            model_names = {v["name"]: k for k, v in available.items()}
            default_model = avatar_config.get("default_model", get_default_model())
            default_name = available.get(default_model, {}).get("name", list(model_names.keys())[0])

            selected_name = st.selectbox(
                "Model",
                list(model_names.keys()),
                index=list(model_names.keys()).index(default_name) if default_name in model_names else 0,
                key="model_selector",
                label_visibility="collapsed",
            )
            st.session_state["selected_model"] = model_names[selected_name]

            model_info = available.get(model_names[selected_name], {})
            st.markdown(f"""
            <div style="font-size: 0.68rem; color: #706E8A; margin-top: -0.5rem; display: flex; gap: 0.4rem; align-items: center;">
                <span style="background: rgba(16, 185, 129, 0.12); color: #10B981; padding: 0.1rem 0.4rem; border-radius: 8px; font-size: 0.6rem; font-weight: 600;">{model_info.get('cost', 'FREE')}</span>
                <span style="color: #706E8A;">&middot;</span>
                <span>{model_info.get('speed', 'Fast')}</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("No LLM API keys configured")

        st.markdown("---")

        # Token counter
        session_tokens = st.session_state.get("session_tokens_count", 0)
        st.markdown(f"""
        <div style="
            background: rgba(17, 17, 40, 0.7);
            border: 1px solid rgba(167, 139, 250, 0.1);
            border-radius: 14px;
            padding: 0.8rem;
            text-align: center;
            animation: fadeIn 0.5s ease;
        ">
            <div style="color: #706E8A; font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.08em; font-weight: 600;">Session Tokens</div>
            <div style="color: #A78BFA; font-size: 1.3rem; font-weight: 800; margin-top: 0.2rem; letter-spacing: -0.02em;">{format_token_count(session_tokens)}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Voice Assistant toggle
        st.markdown("""<p style='color: #706E8A; font-size: 0.72rem; font-weight: 600;
            letter-spacing: 0.08em; text-transform: uppercase;'>&#127908; VOICE ASSISTANT</p>""",
                    unsafe_allow_html=True)
        voice_mode = st.toggle(
            "Voice Mode",
            value=st.session_state.get("voice_mode", False),
            key="voice_toggle",
            help="Enable microphone input & auto-read responses aloud",
        )
        st.session_state["voice_mode"] = voice_mode
        if voice_mode:
            st.markdown("""
            <div style="font-size: 0.65rem; color: #A78BFA; line-height: 1.35; margin-top: -0.4rem;">
                🎤 Mic input active &bull; 🔊 Auto-read ON
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Actions
        st.markdown("""<p style='color: #706E8A; font-size: 0.68rem; font-weight: 600;
            letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 0.3rem;'>ACTIONS</p>""",
                    unsafe_allow_html=True)
        if st.session_state.get("messages"):
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Clear Chat", use_container_width=True, key="clear_chat", type="secondary"):
                    st.session_state["messages"] = []
                    st.rerun()
            with col2:
                md_content = export_as_markdown(
                    st.session_state["messages"],
                    avatar_config["name"],
                )
                st.download_button(
                    "Export",
                    data=md_content,
                    file_name=f"dev_{avatar_id}_chat.md",
                    mime="text/markdown",
                    use_container_width=True,
                    key="export_chat",
                )
        else:
            if st.button("Clear Chat", use_container_width=True, key="clear_chat", type="secondary", disabled=True):
                pass

        # Navigation
        st.markdown("---")

        # Quick share last response
        if st.session_state.get("messages"):
            last_assistant_msgs = [m for m in st.session_state["messages"] if m["role"] == "assistant"]
            if last_assistant_msgs:
                st.markdown("""<p style='color: #706E8A; font-size: 0.68rem; font-weight: 600;
                    letter-spacing: 0.06em; text-transform: uppercase;'>&#128228; SHARE LAST OUTPUT</p>""",
                                unsafe_allow_html=True)
                share_col1, share_col2 = st.columns(2)
                with share_col1:
                    from integrations.telegram_bot import is_telegram_configured as tg_ok
                    if tg_ok():
                        if st.button("✈️ Telegram", use_container_width=True, key="share_tg"):
                            from integrations.telegram_bot import send_notification
                            last_msg = last_assistant_msgs[-1]["content"]
                            r = send_notification(
                                title=avatar_config["name"],
                                body=last_msg[:3000],
                                avatar=f"{avatar_config['emoji']} {avatar_config['name']}",
                            )
                            st.toast(f"Telegram: {r['message']}", icon="✈️")
                with share_col2:
                    from integrations.whatsapp_service import is_whatsapp_configured as wa_ok
                    if wa_ok():
                        if st.button("💬 WhatsApp", use_container_width=True, key="share_wa"):
                            from integrations.whatsapp_service import send_notification
                            last_msg = last_assistant_msgs[-1]["content"]
                            r = send_notification(
                                title=avatar_config["name"],
                                body=last_msg[:1200],
                                avatar=f"{avatar_config['emoji']} {avatar_config['name']}",
                            )
                            st.toast(f"WhatsApp: {r['message']}", icon="💬")
                st.markdown("---")

        from auth.auth_handler import is_admin
        if is_admin():
            if st.button("Admin Dashboard", use_container_width=True, key="goto_admin"):
                st.session_state["current_page"] = "admin"
                st.rerun()
        if st.button("Settings", use_container_width=True, key="goto_settings"):
            st.session_state["current_page"] = "settings"
            st.rerun()
        if st.button("Sign Out", use_container_width=True, key="logout_btn"):
            from auth.auth_handler import logout
            logout()
            st.session_state["current_page"] = "landing"
            st.rerun()

    # === MAIN CONTENT ===

    # Chat header
    render_chat_header(avatar_config)

    # Avatar-specific UI controls
    if avatar_instance:
        with st.expander(f"⚙️ {avatar_config['name']} Options", expanded=False):
            avatar_instance.render_extra_ui()

    # Check for LLM keys
    if not has_any_llm_key():
        st.warning("⚠️ No LLM API keys configured. Add at least one key (Groq or Gemini) to your `.env` file to start chatting.")
        st.code("GROQ_API_KEY=your-key-here", language="bash")
        return

    # === VOICE RECORDER (when voice mode on) ===
    if st.session_state.get("voice_mode"):
        from audio_recorder_streamlit import audio_recorder
        # Jarvis-style voice assistant visualizer
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, {avatar_config['color']}06, rgba(6,182,212,0.03));
            border: 1px solid {avatar_config['color']}15; border-radius: 20px;
            padding: 1rem 1.2rem; margin-bottom: 0.8rem;
            animation: fadeIn 0.5s ease;
        ">
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.6rem;">
                <div style="display: flex; align-items: center; gap: 0.5rem;">
                    <div style="width: 10px; height: 10px; border-radius: 50%; background: #10B981; animation: voicePulse 2s infinite;"></div>
                    <span style="font-size: 0.82rem; color: {avatar_config['color']}; font-weight: 700;">Voice Assistant Active</span>
                </div>
                <span style="font-size: 0.68rem; color: #706E8A;">Jarvis Mode</span>
            </div>
            <!-- Audio waveform visualization -->
            <div style="display: flex; align-items: center; justify-content: center; gap: 3px; height: 36px; margin-bottom: 0.5rem;">
                <div style="width: 3px; background: {avatar_config['color']}60; border-radius: 3px; animation: voice-wave 0.8s ease-in-out infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}80; border-radius: 3px; animation: voice-wave 0.6s ease-in-out 0.1s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}A0; border-radius: 3px; animation: voice-wave 0.7s ease-in-out 0.2s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}C0; border-radius: 3px; animation: voice-wave 0.5s ease-in-out 0.15s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}E0; border-radius: 3px; animation: voice-wave 0.9s ease-in-out 0.05s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}; border-radius: 3px; animation: voice-wave 0.55s ease-in-out 0.25s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}E0; border-radius: 3px; animation: voice-wave 0.75s ease-in-out 0.3s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}C0; border-radius: 3px; animation: voice-wave 0.65s ease-in-out 0.1s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}A0; border-radius: 3px; animation: voice-wave 0.85s ease-in-out 0.2s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}80; border-radius: 3px; animation: voice-wave 0.45s ease-in-out 0.35s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}60; border-radius: 3px; animation: voice-wave 0.7s ease-in-out 0.15s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}80; border-radius: 3px; animation: voice-wave 0.6s ease-in-out 0.25s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}A0; border-radius: 3px; animation: voice-wave 0.5s ease-in-out 0.05s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}C0; border-radius: 3px; animation: voice-wave 0.8s ease-in-out 0.3s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}E0; border-radius: 3px; animation: voice-wave 0.55s ease-in-out 0.1s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}; border-radius: 3px; animation: voice-wave 0.65s ease-in-out 0.2s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}E0; border-radius: 3px; animation: voice-wave 0.7s ease-in-out 0.35s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}C0; border-radius: 3px; animation: voice-wave 0.8s ease-in-out 0.15s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}A0; border-radius: 3px; animation: voice-wave 0.6s ease-in-out 0.05s infinite;"></div>
                <div style="width: 3px; background: {avatar_config['color']}80; border-radius: 3px; animation: voice-wave 0.9s ease-in-out 0.25s infinite;"></div>
            </div>
            <div style="text-align: center;">
                <span style="font-size: 0.72rem; color: #706E8A;">&#127908; Tap mic to speak &mdash; or type below</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        audio_bytes = audio_recorder(
            text="",
            recording_color="#7C3AED",
            neutral_color="#94A3B8",
            icon_size="2x",
            pause_threshold=2.5,
            key="voice_recorder",
        )
        # Process new recording
        if audio_bytes:
            current_hash = audio_hash(audio_bytes)
            if st.session_state.get("_last_audio_hash") != current_hash:
                st.session_state["_last_audio_hash"] = current_hash
                with st.spinner("🎤 Transcribing your voice..."):
                    result = speech_to_text(audio_bytes)
                if result["success"]:
                    st.session_state["_voice_prompt"] = result["text"]
                    st.rerun()
                else:
                    st.warning(f"🎤 {result['error']}")

    # Display chat messages
    if not st.session_state["messages"]:
        greeting = get_avatar_greeting(avatar_id)
        render_empty_state(greeting, avatar_config["emoji"])

    for msg in st.session_state["messages"]:
        role = msg["role"]
        with st.chat_message(role, avatar=avatar_config["emoji"] if role == "assistant" else None):
            st.markdown(msg["content"])

    # === TTS: Listen button for last assistant message ===
    if st.session_state.get("messages"):
        last_asst = [m for m in st.session_state["messages"] if m["role"] == "assistant"]
        if last_asst:
            listen_col1, listen_col2, listen_col3 = st.columns([1, 1, 4])
            with listen_col1:
                if st.button("🔊 Listen", key="tts_listen_last", use_container_width=True):
                    with st.spinner("Generating audio..."):
                        tts_audio = text_to_speech(last_asst[-1]["content"])
                    if tts_audio:
                        st.session_state["_tts_audio"] = tts_audio
                        st.rerun()
            # Play audio if available
            if st.session_state.get("_tts_audio"):
                with listen_col2:
                    if st.button("⏹️ Close", key="tts_close", use_container_width=True):
                        del st.session_state["_tts_audio"]
                        st.rerun()
                st.markdown(
                    get_audio_player_html(st.session_state["_tts_audio"], autoplay=True),
                    unsafe_allow_html=True,
                )

    # Chat input — accept voice transcription OR typed text
    voice_prompt = st.session_state.pop("_voice_prompt", None)
    text_prompt = st.chat_input(f"Ask {avatar_config['name']} anything...")
    prompt = voice_prompt or text_prompt
    if prompt:
        # Show voice input indicator
        if voice_prompt:
            st.toast(f"🎤 Voice: \"{prompt[:80]}{'...' if len(prompt) > 80 else ''}\"", icon="🎙️")

        # ── Guardrail Check ──
        guard = run_all_guardrails(prompt)
        if not guard["allowed"]:
            st.warning(f"🛡️ {guard['reason']}")
            return

        # Add user message
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get response
        with st.chat_message("assistant", avatar=avatar_config["emoji"]):
            try:
                # Build context from avatar
                processed_msg = prompt
                context = ""
                if avatar_instance:
                    processed_msg, context = avatar_instance.process_input(prompt)
                    extra = avatar_instance.get_extra_context()
                    if extra:
                        context = f"{context}\n\n{extra}" if context else extra

                # Build messages
                system_prompt = get_system_prompt(avatar_id)
                messages = build_messages(
                    system_prompt=system_prompt,
                    chat_history=st.session_state["messages"][:-1],
                    user_message=processed_msg,
                    context=context,
                )

                # Get selected model
                selected_model = st.session_state.get("selected_model", None)

                # Stream the response
                response_gen = get_streaming_response(
                    messages=messages,
                    model=selected_model,
                )
                full_response = st.write_stream(response_gen)

                if not full_response:
                    full_response = "I apologize, but I couldn't generate a response. Please try again."

                # Estimate tokens
                prompt_tokens = estimate_tokens(processed_msg)
                response_tokens = estimate_tokens(full_response)
                total_tokens = prompt_tokens + response_tokens
                st.session_state["session_tokens_count"] = st.session_state.get("session_tokens_count", 0) + total_tokens

                # Save assistant message
                st.session_state["messages"].append({"role": "assistant", "content": full_response})

                # Persist conversation
                user_id = st.session_state.get("user_id", "anonymous")
                user_email = st.session_state.get("user_email", "")
                save_conversation(
                    user_id=user_id,
                    avatar=avatar_id,
                    title=prompt[:60],
                    messages=st.session_state["messages"],
                    model_used=selected_model or "default",
                    tokens_used=total_tokens,
                )

                # Audit log
                log_action(
                    user_id=user_id,
                    user_email=user_email,
                    avatar=avatar_id,
                    model=selected_model or "default",
                    tokens_used=total_tokens,
                    action="chat",
                )

                # Auto-read aloud if voice mode is on
                if st.session_state.get("voice_mode"):
                    tts_audio = text_to_speech(full_response)
                    if tts_audio:
                        st.markdown(
                            get_audio_player_html(tts_audio, autoplay=True),
                            unsafe_allow_html=True,
                        )

            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                st.session_state["messages"].append({"role": "assistant", "content": error_msg})

                # Stream response
                model = st.session_state.get("selected_model", avatar_config.get("default_model"))
                response_stream = get_streaming_response(messages=messages, model=model)
                response_text = st.write_stream(response_stream)

                # Save assistant response
                st.session_state["messages"].append({"role": "assistant", "content": response_text})

                # Auto-play TTS when voice mode is on
                if st.session_state.get("voice_mode") and response_text:
                    tts_bytes = text_to_speech(response_text)
                    if tts_bytes:
                        st.markdown(
                            get_audio_player_html(tts_bytes, autoplay=True),
                            unsafe_allow_html=True,
                        )

                # Track tokens
                tokens = estimate_tokens(prompt + (response_text or ""))
                st.session_state["session_tokens_count"] = st.session_state.get("session_tokens_count", 0) + tokens

                # Audit log
                log_action(
                    user_id=st.session_state.get("user_id", "anon"),
                    user_email=st.session_state.get("user_email", "anon"),
                    avatar=avatar_id,
                    model=model or "unknown",
                    tokens_used=tokens,
                    action="chat_query",
                )

            except Exception as e:
                error_msg = str(e)
                st.error(f"Error: {error_msg}")
                st.session_state["messages"].append({
                    "role": "assistant",
                    "content": f"⚠️ Sorry, I encountered an error: {error_msg}"
                })
