🛡️ Sentinel: Autonomous AI Security Auditor
Sentinel is an advanced, AI-powered security orchestration agent designed to perform automated security audits. It leverages LangGraph for agentic workflow management and Google Gemini 1.5 Flash to analyze technical scan data, mapping vulnerabilities directly to the CIA Triad (Confidentiality, Integrity, Availability).

The system features two primary modes: Static Code Analysis (for Python) and Dynamic Network Scanning (for URLs).

🚀 Key Features
Dual-Mode Auditing:

Code Auditor: Uses Bandit to perform static analysis on Python source code to detect hardcoded secrets, shell injections, and logic flaws.

URL Scanner: Integrates with Nmap to perform live network reconnaissance, identifying open ports and exposed services.

AI-Driven Mapping: Automatically translates raw technical logs into professional security reports mapped to the CIA Triad.

Agentic Workflow: Built with LangGraph to manage state and complex decision-making between tools.

Persistent History: Integrated with SQLite to track and review past security audits.

Exportable Reports: One-click PDF generation for professional documentation.

🛠️ Tech Stack
Orchestration: LangGraph, LangChain

Artificial Intelligence: Google Gemini 1.5 Flash (via langchain-google-genai)

Security Tools: Bandit (SAST), Nmap (DAST)

Frontend: Streamlit

Database: SQLite3

Language: Python 3.10+

📂 Project Structure
Plaintext
├── agents/
│   ├── state.py      # Defined LangGraph state
│   ├── nodes.py      # Logic for tool execution & AI analysis
│   └── graph.py      # Workflow orchestration
├── data/             # Persistent SQLite history
├── sandbox/          # Secure environment for temporary code analysis
├── ui/
│   └── app.py        # Streamlit Dashboard
└── README.md
🔧 Installation & Setup
Clone the repository:

git clone https://github.com/your-username/sentinel-ai-auditor.git
cd sentinel-ai-auditor


2. **Install Dependencies**:
   ```bash
pip install -r requirements.txt
Install Nmap:
Ensure nmap is installed on your system and added to your PATH.

Download Nmap

Set Environment Variables:
Create a .env file or export your Gemini API Key:

export GOOGLE_API_KEY='your_api_key_here'


5. **Run the Application**:
   ```bash
python -m streamlit run ui/app.py
📊 Sample Output
Sentinel provides detailed remediation steps for each identified vulnerability:

High Severity: OS Command Injection found in code.

Remediation: Use subprocess.run(shell=False) and implement input validation.

CIA Impact: High impact on Integrity and Availability.