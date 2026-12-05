"""
Module D & E — Sahayak Streamlit Dashboard with Multilingual & Wispr Flow Voice Support.
Designed for low digital literacy: large buttons, simple language, minimal steps.
Integrates 28 States + 8 Union Territories native language mapping and Wispr Flow voice interface.
"""

import os
import sys
from pathlib import Path
import streamlit as st

# Setup path
CURRENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(CURRENT_DIR))

from config import (
    SUPPORTED_LANGUAGES,
    DONT_KNOW_MESSAGE,
    DONT_KNOW_MESSAGE_HI,
)
from src.i18n import t, LANGUAGES
from src.calculators import (
    calculate_profit_loss,
    calculate_break_even,
    calculate_emi,
    calculate_loan_eligibility,
    calculate_pricing_suggestion,
    calculate_monthly_cash_flow,
    check_scheme_eligibility_checklist,
)
from src.scheme_matcher import SchemeMatcher
from src.rag_chain import VerifiedSchemeAdvisor
from src.state_languages import state_lang_manager
from src.wispr_flow import wispr_transcriber

# Set page config
st.set_page_config(
    page_title="Sahayak — Rural Micro-Entrepreneur Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom High-Accessibility CSS for Rural / Low Digital Literacy
st.markdown(
    """
    <style>
    /* Large legible typography and clean card layouts */
    .main-header {
        background: linear-gradient(135deg, #0d5c3a 0%, #1a8a56 100%);
        color: white;
        padding: 24px;
        border-radius: 12px;
        margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .main-header h1 {
        color: #ffffff !important;
        font-size: 2.1rem;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .main-header p {
        color: #d1fae5 !important;
        font-size: 1.1rem;
        margin-bottom: 0;
    }
    .scheme-card {
        background: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 18px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .scheme-card-featured {
        border: 2px solid #10b981;
        background: #f0fdf4;
    }
    .badge-pill {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 6px;
        margin-bottom: 6px;
    }
    .badge-subsidy { background: #dcfce7; color: #15803d; }
    .badge-source { background: #e0f2fe; color: #0369a1; }
    .badge-date { background: #fef3c7; color: #b45309; }
    .badge-collateral { background: #ede9fe; color: #6d28d9; }
    .badge-voice { background: #fdf2f8; color: #be185d; border: 1px solid #fbcfe8; }
    .badge-state { background: #fef9c3; color: #854d0e; }

    /* Button enhancements */
    div.stButton > button {
        border-radius: 8px;
        font-size: 1.05rem;
        font-weight: 600;
        padding: 10px 24px;
        min-height: 48px;
    }
    .voice-box {
        background: #f8fafc;
        border: 2px dashed #94a3b8;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 16px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize Session State
if "selected_state" not in st.session_state:
    st.session_state.selected_state = "Bihar"
if "language" not in st.session_state:
    st.session_state.language = "hi"
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []
if "user_profile" not in st.session_state:
    st.session_state.user_profile = {
        "business_type": "Tailoring / Textiles",
        "location": "Rural",
        "state": "Bihar",
        "category": "OBC",
        "gender": "Female",
        "monthly_income": 25000,
        "loan_amount_needed": 100000,
        "has_existing_loans": False,
        "current_monthly_emi": 0,
        "age": 30,
    }
if "latest_calc" not in st.session_state:
    st.session_state.latest_calc = {}

# Singletons cached in session
@st.cache_resource
def get_advisor():
    return VerifiedSchemeAdvisor()

@st.cache_resource
def get_matcher():
    return SchemeMatcher()

advisor = get_advisor()
matcher = get_matcher()

# All 36 States & UTs from India_States_UTs_Language_Test_Cases_180
all_state_names = state_lang_manager.get_all_names()

# Sidebar: State Selection & Automatic Native Language Detection
with st.sidebar:
    st.markdown("### 🇮🇳 राज्य एवं मातृभाषा / State & Native Language")
    selected_state = st.selectbox(
        "Choose Your State / Union Territory (28 States + 8 UTs)",
        options=all_state_names,
        index=all_state_names.index(st.session_state.selected_state) if st.session_state.selected_state in all_state_names else 3,
    )

    state_info = state_lang_manager.get_primary_language_for_state(selected_state)

    if selected_state != st.session_state.selected_state:
        st.session_state.selected_state = selected_state
        st.session_state.user_profile["state"] = selected_state
        # Auto-sync language
        st.session_state.language = state_info["lang_key"]
        st.rerun()

    # Display Native State Card
    st.markdown(
        f"""
        <div style="background:#f1f5f9; padding:12px; border-radius:8px; margin-top:8px; margin-bottom:12px;">
            <p style="margin:0; font-size:1.15rem; font-weight:700; color:#0f172a;">{state_info.get('native_name', selected_state)}</p>
            <p style="margin:2px 0; color:#1e293b; font-weight:600;">🗣️ प्राथमिक भाषा: <span style="color:#16a34a;">{state_info['native_script']} ({state_info['language']})</span></p>
            <p style="margin:0; font-size:0.85rem; color:#64748b;">क्षेत्रीय बोलियाँ: {', '.join(state_info.get('other_languages', [])[:3])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 🌐 भाषा बदलें / Switch Language")
    current_lang_idx = list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language) if st.session_state.language in SUPPORTED_LANGUAGES else 1
    selected_lang_label = st.selectbox(
        "Display Language",
        options=list(SUPPORTED_LANGUAGES.keys()),
        format_func=lambda code: SUPPORTED_LANGUAGES[code],
        index=current_lang_idx,
        label_visibility="collapsed",
    )
    if selected_lang_label != st.session_state.language:
        st.session_state.language = selected_lang_label
        st.rerun()

    current_lang = st.session_state.language

    st.markdown("---")
    st.markdown("#### 🎙️ Voice Powered by Wispr Flow")
    st.caption("Low-latency speech-to-text with vernacular Indic language models, connecting micro-entrepreneurs directly via voice commands.")

    st.markdown("---")
    st.markdown(f"### 👤 {t('tab_profile', current_lang)}")
    st.write(f"**Trade:** {st.session_state.user_profile['business_type']}")
    st.write(f"**State:** {selected_state} ({st.session_state.user_profile['location']})")
    st.write(f"**Category:** {st.session_state.user_profile['category']} | {st.session_state.user_profile['gender']}")
    st.write(f"**Loan Goal:** ₹{st.session_state.user_profile['loan_amount_needed']:,}")

    st.markdown("---")
    st.caption("Smart India Hackathon 2026 | Team RedCode")

# Main Header Banner
st.markdown(
    f"""
    <div class="main-header">
        <h1>🌾 {t('app_title', current_lang)}</h1>
        <p>{t('app_tagline', current_lang)}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 5 Dashboard Tabs (including State Languages & Test Cases)
tab_advisor, tab_matcher, tab_calculators, tab_summary, tab_languages = st.tabs([
    t("tab_advisor", current_lang),
    t("tab_matcher", current_lang),
    t("tab_calculators", current_lang),
    t("tab_profile", current_lang),
    "🇮🇳 State Languages & Test Cases",
])

# ==============================================================================
# TAB 1: MODULE A — VERIFIED SCHEME ADVISOR (RAG CHATBOT + WISPR FLOW)
# ==============================================================================
with tab_advisor:
    st.markdown(f"### {t('tab_advisor', current_lang)}")
    st.caption(f"State Mode: **{selected_state}** ({state_info['native_script']}). Ask questions in your native language via text or Wispr Flow voice.")

    # Wispr Flow Voice Input Section
    with st.expander("🎙️ Wispr Flow Voice Command / बोलकर प्रश्न पूछें", expanded=True):
        st.markdown(
            f"""
            <div class="voice-box">
                <span class="badge-pill badge-voice">⚡ Wispr Flow Active</span>
                <span class="badge-pill badge-state">📍 {selected_state} ({state_info['language']})</span>
                <p style="margin-top:6px; margin-bottom:10px; color:#334155;">
                    Speak in <strong>{state_info['language']} ({state_info['native_script']})</strong>, Hindi, or English. Wispr Flow will instantly transcribe and process your scheme query.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        v_col1, v_col2 = st.columns([3, 2])
        transcribed_voice_query = None

        with v_col1:
            # Check for native Streamlit audio input if supported
            if hasattr(st, "audio_input"):
                audio_recorded = st.audio_input("Record Voice Query (Click to Record / Stop)")
                if audio_recorded is not None:
                    with st.spinner(f"Transcribing speech with Wispr Flow ({state_info['language']})..."):
                        audio_bytes = audio_recorded.read()
                        trans_res = wispr_transcriber.transcribe(
                            audio_bytes=audio_bytes,
                            mime_type=getattr(audio_recorded, "type", "audio/wav"),
                            language=state_info["language"],
                        )
                        if trans_res.get("success") and trans_res.get("text"):
                            transcribed_voice_query = trans_res["text"]
                            st.success(f"⚡ **Wispr Flow Recognized:** \"{transcribed_voice_query}\"")
            else:
                uploaded_audio = st.file_uploader("Upload Audio (WAV, MP3, WEBM)", type=["wav", "mp3", "webm", "ogg"])
                if uploaded_audio:
                    audio_bytes = uploaded_audio.read()
                    with st.spinner("Transcribing with Wispr Flow..."):
                        trans_res = wispr_transcriber.transcribe(
                            audio_bytes=audio_bytes,
                            mime_type=uploaded_audio.type,
                            language=state_info["language"],
                        )
                        if trans_res.get("success") and trans_res.get("text"):
                            transcribed_voice_query = trans_res["text"]
                            st.success(f"⚡ **Wispr Flow Recognized:** \"{transcribed_voice_query}\"")

        with v_col2:
            st.markdown("**Simulate Voice Command in Native Dialect:**")
            sim_q1 = f"क्या {selected_state} में दर्जी को मुद्रा लोन मिल सकता है?"
            sim_q2 = f"{selected_state} में मुर्गी पालन के लिए नाबार्ड की कौन सी योजना है?"
            
            if st.button(f"🗣️ \"{sim_q1[:30]}...\"", key="btn_sim_1"):
                transcribed_voice_query = sim_q1
            if st.button(f"🗣️ \"{sim_q2[:30]}...\"", key="btn_sim_2"):
                transcribed_voice_query = sim_q2

    # Quick Prompts Section
    st.markdown(f"**{t('quick_prompts_title', current_lang)}**")
    quick_cols = st.columns(3)
    
    preset_questions = [
        t("quick_p1", current_lang),
        t("quick_p2", current_lang),
        t("quick_p3", current_lang),
        t("quick_p4", current_lang),
        t("quick_p5", current_lang),
    ]

    selected_quick_prompt = None
    with quick_cols[0]:
        if st.button(preset_questions[0], key="qp_1", use_container_width=True):
            selected_quick_prompt = preset_questions[0]
        if st.button(preset_questions[3], key="qp_4", use_container_width=True):
            selected_quick_prompt = preset_questions[3]
    with quick_cols[1]:
        if st.button(preset_questions[1], key="qp_2", use_container_width=True):
            selected_quick_prompt = preset_questions[1]
        if st.button(preset_questions[4], key="qp_5", use_container_width=True):
            selected_quick_prompt = preset_questions[4]
    with quick_cols[2]:
        if st.button(preset_questions[2], key="qp_3", use_container_width=True):
            selected_quick_prompt = preset_questions[2]

    # Render Chat History
    st.markdown("---")
    chat_container = st.container()
    with chat_container:
        for idx, msg in enumerate(st.session_state.chat_messages):
            if msg["role"] == "user":
                with st.chat_message("user", avatar="👤"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant", avatar="🌾"):
                    st.markdown(msg["content"])
                    if msg.get("sources"):
                        st.markdown("##### 📌 Verified Citations:")
                        for src in msg["sources"]:
                            st.markdown(
                                f"""
                                <span class="badge-pill badge-source">🏛️ {src['source']}</span>
                                <span class="badge-pill badge-date">📅 Circular: {src['date']}</span>
                                <a href="{src['portal']}" target="_blank" style="text-decoration:none;"><span class="badge-pill badge-subsidy">🔗 Official Portal</span></a>
                                """,
                                unsafe_allow_html=True,
                            )
                    # Voice TTS Audio Player
                    audio_data = msg.get("audio_data")
                    if audio_data:
                        st.audio(audio_data, format="audio/mp3")

    # Chat Input Box
    query_input = st.chat_input(t("ask_question_placeholder", current_lang))
    effective_query = transcribed_voice_query or selected_quick_prompt or query_input

    if effective_query:
        # Add user question to history
        st.session_state.chat_messages.append({"role": "user", "content": effective_query})
        
        with st.spinner("Retrieving verified government documents..."):
            res = advisor.query(
                question=effective_query,
                language=current_lang,
            )

        # Module E Voice Generation (gTTS)
        audio_bytes = None
        try:
            from gtts import gTTS
            import io
            speech_text = res["answer"]
            if "[" in speech_text:
                speech_text = speech_text.split("[")[0]
            tts_lang = "hi" if current_lang in ("hi", "mr", "bn", "te", "ta") else "en"
            tts = gTTS(text=speech_text[:350], lang=tts_lang, slow=False)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)
            audio_bytes = fp.read()
        except Exception:
            pass

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": res["answer"],
            "sources": res.get("sources", []),
            "refusal": res.get("refusal", False),
            "audio_data": audio_bytes,
        })
        st.rerun()


# ==============================================================================
# TAB 2: MODULE C — HYPER-LOCAL SCHEME MATCHER
# ==============================================================================
with tab_matcher:
    st.markdown(f"### {t('tab_matcher', current_lang)}")
    st.write(f"Tailored for **{selected_state}** ({state_info['native_script']}). Fill this simple profile to see verified central and state schemes you qualify for.")

    with st.form("profile_match_form"):
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            biz_type = st.selectbox(
                "1. Business Type / Trade",
                options=[
                    "Tailoring / Textiles",
                    "Poultry / Dairy Farming",
                    "Retail / Grocery",
                    "Artisan / Handicraft",
                    "Food Processing",
                    "Services",
                    "Manufacturing",
                ],
                index=0,
            )
            location_type = st.radio("2. Enterprise Location", ["Rural", "Urban"], horizontal=True)
            state_val = st.selectbox(
                "3. State / UT",
                options=all_state_names,
                index=all_state_names.index(selected_state),
            )
            age_val = st.number_input("4. Entrepreneur Age (Years)", min_value=18, max_value=75, value=st.session_state.user_profile["age"])

        with col_m2:
            gender_val = st.radio("5. Gender", ["Female", "Male", "Other"], horizontal=True)
            category_val = st.selectbox("6. Social Category", ["General", "OBC", "SC", "ST", "Minority"])
            loan_needed = st.number_input(
                "7. Loan / Working Capital Needed (₹)",
                min_value=5000,
                max_value=10000000,
                value=int(st.session_state.user_profile["loan_amount_needed"]),
                step=10000,
            )
            monthly_inc = st.number_input(
                "8. Current Monthly Household Income (₹)",
                min_value=5000,
                max_value=500000,
                value=int(st.session_state.user_profile["monthly_income"]),
                step=5000,
            )

        submit_match = st.form_submit_button("🔍 Find Matching Government Schemes", use_container_width=True)

    if submit_match:
        st.session_state.user_profile.update({
            "business_type": biz_type,
            "location": location_type,
            "state": state_val,
            "gender": gender_val,
            "category": category_val,
            "loan_amount_needed": loan_needed,
            "monthly_income": monthly_inc,
            "age": age_val,
        })
        st.session_state.selected_state = state_val

    # Execute Matching
    match_result = matcher.match_schemes(st.session_state.user_profile, top_n=5)
    recommendations = match_result["recommendations"]

    st.markdown(f"#### 🏆 Top {len(recommendations)} Verified Scheme Matches for Your Profile:")
    st.info(f"💡 **Pitch Differentiator:** {match_result['pitch_differentiator']}")

    for idx, rec in enumerate(recommendations):
        is_top = (idx == 0)
        card_class = "scheme-card scheme-card-featured" if is_top else "scheme-card"
        
        st.markdown(
            f"""
            <div class="{card_class}">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <h3 style="margin:0; color:#0f172a;">{'⭐ #1 Match: ' if is_top else ''}{rec['scheme_name']}</h3>
                    <span style="font-size:1.3rem; font-weight:700; color:#16a34a;">{rec['match_score']}% Match</span>
                </div>
                <p style="color:#64748b; margin-top:4px; margin-bottom:12px;">🏛️ {rec['authority']} | Level: {rec['level']}</p>
                <div>
                    <span class="badge-pill badge-subsidy">🎁 Subsidy: {rec['subsidy_percent']}%</span>
                    <span class="badge-pill badge-collateral">🛡️ {'No Collateral Required' if not rec['collateral_required'] else 'Collateral Applicable'}</span>
                    <span class="badge-pill badge-date">💰 Max Funding: ₹{rec['max_loan']:,}</span>
                </div>
                <p style="margin-top:10px; font-size:1.02rem;"><strong>Key Benefit:</strong> {rec['key_benefit']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander(f"📑 View Required Documents & Why You Qualify ({rec['scheme_name']})"):
            c_doc1, c_doc2 = st.columns(2)
            with c_doc1:
                st.markdown("**Why Recommended for You:**")
                for reason in rec["match_reasons"]:
                    st.write(f"• {reason}")
                if rec["subsidy_details"]:
                    st.markdown(f"**Subsidy Details:** {rec['subsidy_details']}")
            with c_doc2:
                st.markdown("**Mandatory Documents Checklist:**")
                for doc in rec["documents_required"]:
                    st.write(f"☑ {doc}")
                st.markdown(f"[🚀 Apply Directly on Official Portal]({rec['application_portal']})")


# ==============================================================================
# TAB 3: MODULE B — FINANCIAL CALCULATORS
# ==============================================================================
with tab_calculators:
    st.markdown(f"### {t('tab_calculators', current_lang)}")
    st.write("Deterministic, rule-based financial tools crafted for rural micro-enterprises. No AI guesswork.")

    calc_choice = st.selectbox(
        "Select Financial Calculator",
        options=[
            "Profit / Loss Calculator",
            "Break-even Calculator",
            "EMI & Safe Borrowing Capacity",
            "Smart Pricing & Margin Advisor",
            "Monthly Cash-Flow Tracker",
            "Scheme Eligibility Checklist",
        ],
    )

    st.markdown("---")

    # 1. Profit / Loss Calculator
    if calc_choice == "Profit / Loss Calculator":
        st.subheader("📈 Profit / Loss Calculator")
        c1, c2 = st.columns(2)
        with c1:
            rev = st.number_input("Monthly Sales Revenue (₹)", min_value=0.0, value=65000.0, step=5000.0)
            cogs = st.number_input("Cost of Goods / Raw Materials (₹)", min_value=0.0, value=35000.0, step=2000.0)
        with c2:
            opex = st.number_input("Operating Expenses (Shop Rent, Power, Transport) (₹)", min_value=0.0, value=12000.0, step=1000.0)
            other = st.number_input("Other Expenses (Wages, Repairs) (₹)", min_value=0.0, value=3000.0, step=500.0)

        if st.button("Calculate Profit & Margin", key="btn_calc_pl"):
            res_pl = calculate_profit_loss(rev, cogs, opex, other)
            st.session_state.latest_calc["Profit & Loss"] = res_pl
            
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Gross Profit", f"₹{res_pl['gross_profit']:,}", f"{res_pl['gross_margin_percent']}% Gross")
            m2.metric("Net Profit", f"₹{res_pl['net_profit']:,}", f"{res_pl['net_margin_percent']}% Net")
            m3.metric("Total Expenses", f"₹{res_pl['total_expenses']:,}")
            m4.metric("Status", res_pl["status"])

            if res_pl["is_profitable"]:
                st.success(f"💡 **Advisor Note:** {res_pl['advice']}")
            else:
                st.error(f"⚠️ **Advisor Note:** {res_pl['advice']}")

    # 2. Break-Even Calculator
    elif calc_choice == "Break-even Calculator":
        st.subheader("⚖️ Break-even Calculator")
        c1, c2 = st.columns(2)
        with c1:
            fixed_costs = st.number_input("Monthly Fixed Costs (Rent, Electricity, Basic Staff) (₹)", min_value=0.0, value=15000.0, step=1000.0)
            operating_days = st.number_input("Operating Days per Month", min_value=1, max_value=31, value=26)
        with c2:
            price_unit = st.number_input("Selling Price per Unit (₹)", min_value=1.0, value=500.0, step=50.0)
            cost_unit = st.number_input("Variable Cost per Unit (Material + Direct Labor) (₹)", min_value=0.0, value=320.0, step=20.0)

        if st.button("Calculate Break-even Units", key="btn_calc_be"):
            res_be = calculate_break_even(fixed_costs, price_unit, cost_unit, operating_days)
            st.session_state.latest_calc["Break-even"] = res_be
            if not res_be.get("is_valid", True):
                st.error(res_be["error"])
            else:
                b1, b2, b3 = st.columns(3)
                b1.metric("Monthly Break-Even Units", f"{res_be['break_even_units']} Units")
                b2.metric("Daily Sales Target", f"~{res_be['daily_target_units']} Units/Day")
                b3.metric("Break-Even Revenue", f"₹{res_be['break_even_revenue']:,}")
                st.info(f"💡 {res_be['advice']}")

    # 3. EMI & Loan Capacity
    elif calc_choice == "EMI & Safe Borrowing Capacity":
        st.subheader("💳 EMI & Safe Borrowing Capacity (RBI PSL Norms)")
        c1, c2 = st.columns(2)
        with c1:
            inc = st.number_input("Monthly Household Income (₹)", min_value=5000.0, value=30000.0, step=2000.0)
            existing_emi = st.number_input("Current Existing Monthly EMIs (₹)", min_value=0.0, value=2500.0, step=500.0)
        with c2:
            loan_req = st.number_input("Desired Loan Amount (₹)", min_value=0.0, value=100000.0, step=10000.0)
            rate = st.number_input("Expected Annual Interest Rate (%)", min_value=4.0, max_value=24.0, value=9.5, step=0.5)
            tenure = st.slider("Loan Tenure (Years)", min_value=1, max_value=7, value=3)

        if st.button("Assess Loan Eligibility", key="btn_calc_emi"):
            res_loan = calculate_loan_eligibility(inc, existing_emi, rate, float(tenure), loan_req)
            st.session_state.latest_calc["Loan Assessment"] = res_loan
            
            l1, l2, l3 = st.columns(3)
            l1.metric("Max Safe Loan Capacity", f"₹{res_loan['max_loan_eligible']:,}")
            l2.metric("Requested Monthly EMI", f"₹{res_loan.get('requested_loan_monthly_emi', 0):,}")
            l3.metric("Verdict", res_loan.get("verdict", "Evaluated"))

            if res_loan.get("verdict") == "Eligible":
                st.success(f"✅ {res_loan['advice']}")
            elif res_loan.get("verdict") == "Stretched":
                st.warning(f"⚠️ {res_loan['advice']}")
            else:
                st.error(f"❌ {res_loan['advice']}")

    # 4. Smart Pricing Advisor
    elif calc_choice == "Smart Pricing & Margin Advisor":
        st.subheader("🏷️ Smart Pricing & Margin Advisor")
        st.caption("Calculate exact pricing for shirts, food packages, handicrafts, or services.")
        c1, c2 = st.columns(2)
        with c1:
            raw_c = st.number_input("Raw Material Cost per Unit (₹)", min_value=0.0, value=180.0, step=10.0)
            lab_c = st.number_input("Direct Labor / Stitching Cost (₹)", min_value=0.0, value=70.0, step=10.0)
        with c2:
            pack_c = st.number_input("Packaging & Local Transport (₹)", min_value=0.0, value=20.0, step=5.0)
            target_margin = st.slider("Target Profit Margin (%)", min_value=10, max_value=50, value=25)
            comp_p = st.number_input("Local Competitor's Price (Optional) (₹)", min_value=0.0, value=360.0, step=10.0)

        if st.button("Calculate Suggested Price", key="btn_calc_price"):
            res_pr = calculate_pricing_suggestion(raw_c, lab_c, pack_c, 0.0, float(target_margin), comp_p)
            st.session_state.latest_calc["Pricing"] = res_pr
            
            p1, p2, p3 = st.columns(3)
            p1.metric("Total Base Cost", f"₹{res_pr['base_unit_cost']:.2f}")
            p2.metric(f"Suggested Price ({target_margin}% Margin)", f"₹{res_pr['suggested_selling_price']:.2f}", f"+₹{res_pr['profit_per_unit']:.2f} Profit")
            p3.metric("Floor Price (Break-Even)", f"₹{res_pr['absolute_floor_price']:.2f}")

            st.markdown("##### 📦 Strategy Price Tiers:")
            st.write(f"• **Volume Discount (10% Margin):** ₹{res_pr['tiers']['volume_discount_10pct']:.2f} (For wholesale/bulk orders)")
            st.write(f"• **Standard Retail (20% Margin):** ₹{res_pr['tiers']['standard_retail_20pct']:.2f} (Everyday shop price)")
            st.write(f"• **Festive / Premium (35% Margin):** ₹{res_pr['tiers']['premium_festive_35pct']:.2f} (Diwali / Wedding season)")

            if res_pr.get("competitor_analysis"):
                st.info(f"📊 **Competitor Comparison:** {res_pr['competitor_analysis']}")

    # 5. Monthly Cash-Flow Tracker
    elif calc_choice == "Monthly Cash-Flow Tracker":
        st.subheader("💰 Monthly Cash-Flow Tracker")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Cash Inflows (Cash Received This Month)**")
            cf_sales = st.number_input("Daily Cash Sales (₹)", min_value=0.0, value=48000.0, step=2000.0)
            cf_credit = st.number_input("Customer Credit Collections (₹)", min_value=0.0, value=12000.0, step=1000.0)
            cf_subsidy = st.number_input("Govt Subsidy / Other Inflows (₹)", min_value=0.0, value=0.0, step=1000.0)
        with c2:
            st.markdown("**Cash Outflows (Cash Paid This Month)**")
            cf_raw = st.number_input("Stock & Material Purchases (₹)", min_value=0.0, value=32000.0, step=2000.0)
            cf_rent = st.number_input("Shop Rent & Power (₹)", min_value=0.0, value=8000.0, step=500.0)
            cf_draw = st.number_input("Family Living Expenses / Drawings (₹)", min_value=0.0, value=12000.0, step=1000.0)
            cf_emi = st.number_input("Loan EMI Payments (₹)", min_value=0.0, value=2500.0, step=500.0)

        open_bal = st.number_input("Opening Cash in Hand (₹)", min_value=0.0, value=5000.0, step=1000.0)

        if st.button("Evaluate Cash Flow Health", key="btn_calc_cf"):
            inflows = {"Sales": cf_sales, "Credit": cf_credit, "Subsidy": cf_subsidy}
            outflows = {"Stock": cf_raw, "Rent": cf_rent, "Drawings": cf_draw, "EMI": cf_emi}
            res_cf = calculate_monthly_cash_flow(inflows, outflows, open_bal)
            st.session_state.latest_calc["Cash Flow"] = res_cf
            
            f1, f2, f3 = st.columns(3)
            f1.metric("Net Cash Flow", f"₹{res_cf['net_monthly_cash_flow']:,}")
            f2.metric("Closing Balance", f"₹{res_cf['closing_cash_balance']:,}")
            f3.metric("Cash Runway", f"{res_cf['runway_days']} Days")

            if "CRITICAL" in res_cf["health_status"]:
                st.error(f"🚨 {res_cf['advice']}")
            elif "LOW" in res_cf["health_status"]:
                st.warning(f"⚠️ {res_cf['advice']}")
            else:
                st.success(f"✅ {res_cf['advice']}")

    # 6. Scheme Eligibility Checklist
    elif calc_choice == "Scheme Eligibility Checklist":
        st.subheader("✅ Scheme Eligibility Checklist")
        scheme_list = [s["name"] for s in matcher.schemes]
        selected_scheme = st.selectbox("Select Target Scheme to Verify", scheme_list)
        
        target_s = next(s for s in matcher.schemes if s["name"] == selected_scheme)
        chk = check_scheme_eligibility_checklist(st.session_state.user_profile, target_s["id"], matcher.schemes)

        if chk["is_eligible"]:
            st.success(f"🎉 **Status:** {chk['verdict']} for {chk['scheme_name']}")
        else:
            st.warning(f"⚠️ **Status:** {chk['verdict']} — Some criteria require attention.")

        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.markdown("**Criteria Checklist:**")
            for p in chk["passed_checks"]:
                st.write(f"✅ {p}")
            for f in chk["failed_checks"]:
                st.write(f"❌ {f}")
        with col_c2:
            st.markdown("**Documents Required:**")
            for d in chk["required_documents"]:
                st.write(f"📑 {d}")


# ==============================================================================
# TAB 4: ENTREPRENEUR PROFILE & SUMMARY DIGEST
# ==============================================================================
with tab_summary:
    st.markdown(f"### {t('tab_profile', current_lang)}")
    st.write("Consolidated report of your enterprise profile, matched schemes, and recent calculator diagnostics.")

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.markdown("#### 🏢 Registered Enterprise Profile")
        st.write(f"• **Trade / Sector:** {st.session_state.user_profile['business_type']}")
        st.write(f"• **Location:** {st.session_state.user_profile['location']} Area, State: {st.session_state.selected_state}")
        st.write(f"• **Demographics:** {st.session_state.user_profile['gender']} | Category: {st.session_state.user_profile['category']} | Age: {st.session_state.user_profile['age']}")
        st.write(f"• **Target Loan Requirement:** ₹{st.session_state.user_profile['loan_amount_needed']:,}")
        st.write(f"• **Reported Monthly Income:** ₹{st.session_state.user_profile['monthly_income']:,}")
        st.write(f"• **Native Language:** {state_info['native_script']} ({state_info['language']})")

    with col_s2:
        st.markdown("#### 📊 Latest Financial Diagnostics")
        if st.session_state.latest_calc:
            for calc_name, calc_val in st.session_state.latest_calc.items():
                st.write(f"**{calc_name}:**")
                if "net_profit" in calc_val:
                    st.write(f"  Net Profit: ₹{calc_val['net_profit']:,} ({calc_val['net_margin_percent']}%)")
                if "break_even_units" in calc_val:
                    st.write(f"  Break-Even Target: {calc_val['break_even_units']} units/month")
                if "max_loan_eligible" in calc_val:
                    st.write(f"  Borrowing Capacity: ₹{calc_val['max_loan_eligible']:,}")
        else:
            st.caption("No calculators run yet. Open the Financial Calculators tab to run instant tests.")

    st.markdown("---")
    st.markdown("#### 📱 WhatsApp / SMS Advisory Digest Preview")
    
    top_scheme = recommendations[0] if recommendations else None
    top_scheme_name = top_scheme['scheme_name'] if top_scheme else "PMMY / PMEGP"
    top_subsidy = f"{top_scheme['subsidy_percent']}%" if top_scheme else "Government Subsidy"

    digest_text = f"""*SAHAYAK ENTREPRENEUR ADVISORY SUMMARY*
Date: 2026-11-14 | State: {selected_state} | Team RedCode
Trade: {st.session_state.user_profile['business_type']} ({st.session_state.user_profile['location']})
Recommended Scheme: {top_scheme_name}
Government Subsidy: {top_subsidy}
Max Funding: Up to ₹{top_scheme['max_loan']:, if top_scheme else 500000}
No Collateral Mandate: RBI circular prohibits collateral for loans up to ₹10 Lakhs.
Check eligibility & apply online at official portal.
- Team RedCode, SIH 2026"""

    st.text_area("Copy-ready WhatsApp / SMS message for local Panchayat / SHG:", value=digest_text, height=180)
    st.button("📋 Copy Summary to Clipboard", on_click=lambda: None)


# ==============================================================================
# TAB 5: 🇮🇳 STATE LANGUAGES & TEST CASES (180 SCENARIOS ENGINE)
# ==============================================================================
with tab_languages:
    st.markdown("### 🇮🇳 28 States + 8 Union Territories Native Language Directory")
    st.caption("Sourced directly from India_States_UTs_Language_Test_Cases_180. Comprehensive mapping of official state languages, scripts, and 180 test case scenarios.")

    search_state = st.text_input("🔍 Search State or Language", "")

    # Display Jurisdictions Grid
    filtered_jurisdictions = [
        j for j in state_lang_manager.jurisdictions
        if search_state.lower() in j["name"].lower()
        or search_state.lower() in j["primary_language"].lower()
        or search_state.lower() in str(j.get("other_languages", "")).lower()
    ]

    st.write(f"Showing **{len(filtered_jurisdictions)}** of 36 States & Union Territories:")

    cols = st.columns(3)
    for idx, jur in enumerate(filtered_jurisdictions):
        with cols[idx % 3]:
            st.markdown(
                f"""
                <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:8px; padding:12px; margin-bottom:12px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <strong>{jur['name']}</strong>
                        <span style="font-size:0.75rem; background:#e2e8f0; padding:2px 6px; border-radius:4px;">{jur['type']}</span>
                    </div>
                    <p style="margin:4px 0; font-size:1.1rem; color:#0369a1; font-weight:700;">{jur['native_name']}</p>
                    <p style="margin:2px 0; font-size:0.9rem;">🗣️ <strong>{jur['primary_language']}</strong> ({jur['native_language_name']})</p>
                    <p style="margin:0; font-size:0.8rem; color:#64748b;">Dialects: {', '.join(jur.get('other_languages', [])[:3])}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.markdown("#### 🧪 Test Case Bank (from India_States_UTs_Language_Test_Cases_180)")
    all_tests = state_lang_manager.get_all_test_cases()
    selected_tc = st.selectbox(
        "Select Test Case Scenario to Inspect & Execute",
        options=[f"{tc['id']} | {tc['jurisdiction']} ({tc['language']}) — {tc['objective']}" for tc in all_tests],
    )
    
    tc_id = selected_tc.split(" | ")[0]
    matched_tc = next((tc for tc in all_tests if tc["id"] == tc_id), None)
    
    if matched_tc:
        tc_c1, tc_c2 = st.columns(2)
        with tc_c1:
            st.write(f"**Test Case ID:** `{matched_tc['id']}`")
            st.write(f"**Jurisdiction:** {matched_tc['jurisdiction']}")
            st.write(f"**Language:** {matched_tc['language']}")
            st.write(f"**Objective:** {matched_tc['objective']}")
            st.write(f"**User Spoken / Typed Query:**")
            st.info(f"💬 \"{matched_tc['user_query']}\"")
        with tc_c2:
            st.write(f"**Expected System Outcome:**")
            st.success(matched_tc['expected_outcome'])
            if st.button(f"▶️ Run Test Case ({matched_tc['id']}) in Scheme Advisor"):
                st.session_state.chat_messages.append({"role": "user", "content": matched_tc["user_query"]})
                res_tc = advisor.query(matched_tc["user_query"], language=matched_tc["language"].lower())
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": res_tc["answer"],
                    "sources": res_tc.get("sources", []),
                    "refusal": res_tc.get("refusal", False),
                })
                st.success(f"Executed test case {matched_tc['id']}. Check Verified Scheme Advisor tab for result!")
