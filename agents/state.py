# agents/state.py
from typing import TypedDict, List, Dict, Any

class SentinelState(TypedDict):
    input_type: str                 # యూజర్ సెలెక్ట్ చేసిన మోడ్: "Code Auditor" లేదా "URL Scanner"
    input_value: str                # యూజర్ ఇచ్చిన కోడ్ టెక్స్ట్ లేదా వెబ్‌సైట్ URL
    scan_raw_output: str            # Bandit లేదా Nmap నుండి వచ్చే రికార్డ్ అవుట్‌పుట్
    final_report: str               # Gemini AI జనరేట్ చేసే ఫైనల్ మార్క్‌డౌన్ రిపోర్ట్