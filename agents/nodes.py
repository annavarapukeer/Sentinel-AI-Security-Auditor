# agents/nodes.py
import subprocess
import tempfile
import os
from typing import Dict, Any
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI 
from agents.state import SentinelState

# --- TOOL 1: Code Auditor Logic (Bandit) ---
def run_bandit_logic(code_content: str) -> str:
    print("🤖 [Sentinel] Running Static Analysis via Bandit...")
    with tempfile.NamedTemporaryFile(suffix=".py", delete=False) as temp_file:
        temp_file.write(code_content.encode('utf-8'))
        temp_path = temp_file.name
    try:
        result = subprocess.run(
            ["python", "-m", "bandit", "-r", temp_path, "-f", "txt"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return result.stdout if result.stdout else result.stderr
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

# --- TOOL 2: Network Scanner Logic (Nmap) ---
def run_nmap_logic(url: str) -> str:
    print(f"🌐 [Sentinel] Running Network Scan via Nmap on: {url}")
    try:
        # -F అంటే Fast Scan (త్వరగా అవ్వడానికి)
        result = subprocess.run(
            ["nmap", "-F", url],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return f"Error running Nmap. Make sure Nmap is installed on your system. Details: {e}"

# --- LANGGRAPH NODES ---
def execution_node(state: SentinelState) -> Dict[str, Any]:
    # UI నుండి వచ్చే మోడ్ ని బట్టి ఏ టూల్ రన్ అవ్వాలో డిసైడ్ చేస్తుంది
    if state["input_type"] == "URL Scanner":
        raw_output = run_nmap_logic(state["input_value"])
    else:
        raw_output = run_bandit_logic(state["input_value"])
    
    return {"scan_raw_output": raw_output}

def cia_mapping_node(state: SentinelState) -> Dict[str, Any]:
    print("🧠 [Sentinel] Mapping findings to CIA Triad (Gemini Free Tier)...")
    
    # స్థిరంగా పనిచేసే మోడల్ మరియు ఆటో-రీట్రై సెటప్
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        temperature=0.2,
        max_retries=5
    )
    
    prompt = PromptTemplate.from_template(
        "You are an expert security engineer. Analyze this raw scan data from a {input_type} scan:\n\n"
        "{scan_output}\n\n"
        "Identify risks and vulnerabilities, then map them to the CIA Triad:\n"
        "1. Confidentiality\n2. Integrity\n3. Availability\n\n"
        "Provide a professional Markdown report with 'Remediation' (how to fix/secure) steps."
    )
    
    chain = prompt | llm
    ai_analysis = chain.invoke({
        "input_type": state["input_type"],
        "scan_output": state["scan_raw_output"]
    })
    
    return {"final_report": ai_analysis.content}