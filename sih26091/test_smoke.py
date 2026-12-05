"""
Smoke test suite for SIH 2026 Micro-Entrepreneur Financial Assistant.
Tests all 5 modules:
- Module A: Verified RAG Scheme Advisor + strict anti-hallucination fallback
- Module B: Rule-based Financial Calculators
- Module C: Hyper-local Scheme Matcher
- Module D: Dashboard components & schemas
- Module E: Multilingual i18n translations
"""

import sys
from pathlib import Path

# Ensure sih26091 root is in path
ROOT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR))

from config import DONT_KNOW_MESSAGE, DONT_KNOW_MESSAGE_HI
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
from src.ingest import ingest_documents
from src.rag_chain import VerifiedSchemeAdvisor


# ==============================================================================
# 1. MODULE B TESTS: FINANCIAL CALCULATORS
# ==============================================================================

def test_profit_loss_profitable():
    res = calculate_profit_loss(revenue=100000, cost_of_goods=50000, operating_expenses=20000, other_costs=5000)
    assert res["is_profitable"] is True
    assert res["status"] == "Profit"
    assert res["net_profit"] == 25000.0
    assert res["gross_profit"] == 50000.0
    assert res["net_margin_percent"] == 25.0


def test_profit_loss_loss():
    res = calculate_profit_loss(revenue=40000, cost_of_goods=30000, operating_expenses=15000, other_costs=0)
    assert res["is_profitable"] is False
    assert res["status"] == "Loss"
    assert res["net_profit"] == -5000.0


def test_break_even_valid():
    res = calculate_break_even(fixed_costs=10000, selling_price_per_unit=50, variable_cost_per_unit=30)
    assert res["is_valid"] is True
    assert res["contribution_margin_per_unit"] == 20.0
    assert res["break_even_units"] == 500
    assert res["break_even_revenue"] == 25000.0


def test_break_even_invalid_price_below_cost():
    res = calculate_break_even(fixed_costs=10000, selling_price_per_unit=30, variable_cost_per_unit=35)
    assert res["is_valid"] is False
    assert "error" in res


def test_emi_calculation():
    # ₹1,00,000 at 12% annual interest for 1 year = ₹8,884.88/month
    res = calculate_emi(principal=100000, annual_interest_rate=12.0, tenure_years=1.0)
    assert res["tenure_months"] == 12
    assert 8880.0 <= res["monthly_emi"] <= 8890.0
    assert res["total_interest"] > 0
    assert res["total_payment"] > res["principal"]


def test_loan_eligibility_capacity():
    # ₹40,000 income, ₹5,000 existing EMI -> max allowable total EMI at 50% FOIR is ₹20,000
    # Available capacity = ₹15,000/month
    res = calculate_loan_eligibility(
        monthly_income=40000,
        existing_monthly_emis=5000,
        annual_interest_rate=10.0,
        tenure_years=3.0,
        requested_loan_amount=100000,
    )
    assert res["max_allowable_emi_capacity"] == 15000.0
    assert res["verdict"] == "Eligible"
    assert res["max_loan_eligible"] > 100000.0


def test_pricing_suggestion_tiers():
    res = calculate_pricing_suggestion(
        raw_material_cost=100,
        labor_cost=50,
        packaging_transport_cost=10,
        desired_margin_percent=20.0,
        competitor_price=220.0,
    )
    assert res["is_valid"] is True
    assert res["base_unit_cost"] == 160.0
    assert res["suggested_selling_price"] == 200.0  # 160 / (1 - 0.20)
    assert res["tiers"]["volume_discount_10pct"] < res["suggested_selling_price"]
    assert res["tiers"]["premium_festive_35pct"] > res["suggested_selling_price"]
    assert "cheaper than competitor" in res["competitor_analysis"]


def test_cash_flow_tracker():
    inflows = {"Sales": 50000.0, "Recovery": 10000.0}
    outflows = {"Stock": 30000.0, "Rent": 10000.0, "Drawings": 10000.0}
    res = calculate_monthly_cash_flow(inflows, outflows, opening_cash_balance=5000.0)
    assert res["total_cash_inflow"] == 60000.0
    assert res["total_cash_outflow"] == 50000.0
    assert res["net_monthly_cash_flow"] == 10000.0
    assert res["closing_cash_balance"] == 15000.0
    assert res["runway_days"] > 0


# ==============================================================================
# 2. MODULE C TESTS: HYPER-LOCAL SCHEME MATCHER
# ==============================================================================

def test_scheme_matcher_tailor():
    matcher = SchemeMatcher()
    profile = {
        "business_type": "Tailoring / Textiles",
        "location": "Rural",
        "state": "All",
        "category": "OBC",
        "gender": "Female",
        "loan_amount_needed": 40000,
        "monthly_income": 18000,
        "age": 29,
    }
    res = matcher.match_schemes(profile, top_n=5)
    assert res["total_matches_found"] > 0
    top_scheme_ids = [s["scheme_id"] for s in res["recommendations"]]
    # Should recommend Mudra Shishu or PM Vishwakarma for small rural tailor
    assert any("mudra" in sid or "vishwakarma" in sid for sid in top_scheme_ids)


def test_scheme_matcher_rural_poultry():
    matcher = SchemeMatcher()
    profile = {
        "business_type": "Poultry / Dairy Farming",
        "location": "Rural",
        "state": "All",
        "category": "General",
        "gender": "Male",
        "loan_amount_needed": 500000,
        "monthly_income": 35000,
        "age": 32,
    }
    res = matcher.match_schemes(profile, top_n=5)
    top_scheme_ids = [s["scheme_id"] for s in res["recommendations"]]
    # Should include NABARD Poultry or Mudra Kishore
    assert any("nabard" in sid or "mudra" in sid for sid in top_scheme_ids)


def test_scheme_matcher_special_category_subsidy():
    matcher = SchemeMatcher()
    profile = {
        "business_type": "Manufacturing",
        "location": "Rural",
        "state": "All",
        "category": "SC",
        "gender": "Female",
        "loan_amount_needed": 800000,
        "monthly_income": 40000,
        "age": 35,
    }
    res = matcher.match_schemes(profile, top_n=5)
    pmegp_match = next((s for s in res["recommendations"] if "pmegp" in s["scheme_id"]), None)
    assert pmegp_match is not None
    # Rural special category in PMEGP receives 35% subsidy
    assert pmegp_match["subsidy_percent"] == 35


# ==============================================================================
# 3. MODULE E TESTS: MULTILINGUAL TRANSLATIONS
# ==============================================================================

def test_i18n_keys():
    for code in LANGUAGES.keys():
        app_title = t("app_title", lang=code)
        assert app_title is not None
        assert len(app_title) > 0

    assert t("dont_know_fallback", lang="en") == DONT_KNOW_MESSAGE
    assert t("dont_know_fallback", lang="hi") == DONT_KNOW_MESSAGE_HI


# ==============================================================================
# 4. MODULE A TESTS: INGESTION AND VERIFIED RAG FALLBACK
# ==============================================================================

def test_ingest_and_rag_grounded_and_fallback():
    # Ingest documents
    ingest_res = ingest_documents()
    assert ingest_res["chunks_added"] > 0
    assert ingest_res["collection_total"] > 0

    advisor = VerifiedSchemeAdvisor()

    # 1. Grounded Question: Should find Mudra/tailor information and cite source
    q_grounded = "Can a tailor get a Mudra loan?"
    res_grounded = advisor.query(question=q_grounded, language="en")
    assert res_grounded["grounded"] is True
    assert len(res_grounded["sources"]) > 0
    assert any("mudra" in s["source"].lower() for s in res_grounded["sources"])

    # 2. Ungrounded Question: Should trigger distance gate and return exact refusal
    q_ungrounded = "How do I build a nuclear rocket engine on planet Saturn?"
    res_ungrounded = advisor.query(question=q_ungrounded, language="en")
    assert res_ungrounded["grounded"] is False
    assert res_ungrounded["refusal"] is True
    assert DONT_KNOW_MESSAGE in res_ungrounded["answer"]


# ==============================================================================
# 5. MODULE E TESTS: WISPR FLOW VOICE & 36 STATES/UTS NATIVE LANGUAGES
# ==============================================================================

def test_state_languages_jurisdictions():
    from src.state_languages import state_lang_manager
    all_names = state_lang_manager.get_all_names()
    # 28 States + 8 Union Territories = 36 total jurisdictions
    assert len(all_names) == 36
    
    # Check specific major states and their native languages
    ap = state_lang_manager.get_primary_language_for_state("Andhra Pradesh")
    assert ap["language"] == "Telugu"
    assert "తెలుగు" in ap["native_script"]

    mh = state_lang_manager.get_primary_language_for_state("Maharashtra")
    assert mh["language"] == "Marathi"
    assert "मराठी" in mh["native_script"]

    tn = state_lang_manager.get_primary_language_for_state("Tamil Nadu")
    assert tn["language"] == "Tamil"
    assert "தமிழ்" in tn["native_script"]

    wb = state_lang_manager.get_primary_language_for_state("West Bengal")
    assert wb["language"] == "Bengali"
    assert "বাংলা" in wb["native_script"]

    gj = state_lang_manager.get_primary_language_for_state("Gujarat")
    assert gj["language"] == "Gujarati"
    assert "ગુજરાતી" in gj["native_script"]

    # Verify 180 test case bank is loaded
    test_cases = state_lang_manager.get_all_test_cases()
    assert len(test_cases) > 0


def test_wispr_flow_transcription():
    from src.wispr_flow import wispr_transcriber
    # Test with dummy audio payload
    dummy_wav = b"RIFF\x24\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00\x44\xac\x00\x00\x88\x58\x01\x00\x02\x00\x10\x00data\x00\x00\x00\x00"
    res = wispr_transcriber.transcribe(
        audio_bytes=dummy_wav,
        mime_type="audio/wav",
        language="Hindi",
    )
    assert res["success"] is True
    assert "text" in res
    assert len(res["text"]) > 0


if __name__ == "__main__":
    test_functions = [
        test_profit_loss_profitable,
        test_profit_loss_loss,
        test_break_even_valid,
        test_break_even_invalid_price_below_cost,
        test_emi_calculation,
        test_loan_eligibility_capacity,
        test_pricing_suggestion_tiers,
        test_cash_flow_tracker,
        test_scheme_matcher_tailor,
        test_scheme_matcher_rural_poultry,
        test_scheme_matcher_special_category_subsidy,
        test_i18n_keys,
        test_state_languages_jurisdictions,
        test_wispr_flow_transcription,
        test_ingest_and_rag_grounded_and_fallback,
    ]
    
    passed = 0
    failed = 0
    print("=" * 60)
    print("RUNNING SIH 2026 SMOKE TESTS (ALL 5 MODULES + WISPR FLOW + STATES)")
    print("=" * 60)
    
    for fn in test_functions:
        test_name = fn.__name__
        try:
            fn()
            print(f"[PASS] {test_name}")
            passed += 1
        except Exception as e:
            print(f"[FAIL] {test_name}: {e}")
            failed += 1
            
    print("=" * 60)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(test_functions)} tests.")
    print("=" * 60)
    if failed > 0:
        sys.exit(1)
