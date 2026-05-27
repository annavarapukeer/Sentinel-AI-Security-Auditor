# main.py
import os
from dotenv import load_dotenv
from agents.graph import sentinel_agent

# Local environment key validation setups
load_dotenv()

if __name__ == "__main__":
    # Test case execution source
    vulnerable_code_sample = """
import os

def connect_to_database():
    db_password = "SuperSecretAdminPassword123!"
    print(f"Connecting with password: {db_password}")

def execute_user_query(user_input):
    os.system(f"echo Log Entry: {user_input}")
"""

    initial_input = {
        "code_content": vulnerable_code_sample,
        "bandit_raw_output": "",
        "parsed_vulnerabilities": [],
        "cia_mapping": {},
        "final_report": ""
    }

    print("🚀 Invoking Sentinel Code Auditor...")
    final_output = sentinel_agent.invoke(initial_input)
    
    print("\n================== SENTINEL ACTION REPORT ==================\n")
    print(final_output["final_report"])