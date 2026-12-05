"""
Module E — State & Native Language Knowledge Base and Test Case Engine.
Maps 28 Indian States and 8 Union Territories with official primary languages,
vernacular scripts, regional dialects, and test case scenarios based on
India_States_UTs_Language_Test_Cases_180.
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Optional

STATES_JSON_PATH = Path(__file__).resolve().parent.parent / "data" / "states_languages.json"


class StateLanguageManager:
    def __init__(self, json_path: Path = STATES_JSON_PATH):
        self.json_path = json_path
        self._data: Dict[str, Any] = self._load()
        self.jurisdictions: List[Dict[str, Any]] = self._data.get("jurisdictions", [])
        self.test_cases: List[Dict[str, Any]] = self._data.get("test_cases", [])

    def _load(self) -> Dict[str, Any]:
        if not self.json_path.exists():
            return {"jurisdictions": [], "test_cases": []}
        try:
            with open(self.json_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {"jurisdictions": [], "test_cases": []}

    def get_all_names(self) -> List[str]:
        """Returns sorted list of all 36 States and Union Territories."""
        return [j["name"] for j in self.jurisdictions]

    def get_state_info(self, name_or_id: str) -> Optional[Dict[str, Any]]:
        """Lookup jurisdiction by name, ID, or slug."""
        query = name_or_id.strip().lower().replace("-", "_").replace(" ", "_")
        for j in self.jurisdictions:
            if j["id"] == query or j["name"].lower() == name_or_id.strip().lower():
                return j
        return None

    def get_primary_language_for_state(self, state_name: str) -> Dict[str, str]:
        """
        Returns primary native language details for a given state.
        Defaults to Hindi/English if not found or 'All India'.
        """
        info = self.get_state_info(state_name)
        if not info:
            return {
                "language": "Hindi",
                "code": "hi-IN",
                "lang_key": "hi",
                "native_script": "हिन्दी",
            }

        lang = info.get("primary_language", "Hindi")
        # Map to app language code
        lang_code_map = {
            "Hindi": "hi",
            "Telugu": "te",
            "Tamil": "ta",
            "Marathi": "mr",
            "Bengali": "bn",
            "Gujarati": "gu",
            "Kannada": "kn",
            "Malayalam": "ml",
            "Odia": "or",
            "Punjabi": "pa",
            "Assamese": "as",
            "English": "en",
            "Konkani": "mr",
            "Nepali": "hi",
            "Kashmiri": "hi",
            "Manipuri": "bn",
        }
        return {
            "language": lang,
            "bcp47_code": info.get("primary_language_code", "hi-IN"),
            "lang_key": lang_code_map.get(lang, "hi"),
            "native_script": info.get("native_language_name", lang),
            "native_name": info.get("native_name", info["name"]),
            "other_languages": info.get("other_languages", []),
        }

    def get_all_test_cases(self) -> List[Dict[str, Any]]:
        """Returns verified test cases."""
        return self.test_cases

    def get_test_cases_for_state(self, state_name: str) -> List[Dict[str, Any]]:
        """Returns test cases specific to a state."""
        return [tc for tc in self.test_cases if tc.get("jurisdiction", "").lower() == state_name.lower()]


# Default singleton instance
state_lang_manager = StateLanguageManager()
