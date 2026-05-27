# ui/app.py
import streamlit as st
import sys
import os
import sqlite3
from datetime import datetime
from fpdf import FPDF

# Root path setup
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.graph import sentinel_agent

# --- DATABASE SETUP ---
def init_db():
    conn = sqlite3.connect('sentinel_history.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS history 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, mode TEXT, target TEXT, report TEXT)''')
    conn.commit()
    conn.close()

def save_to_history(mode, target, report):
    conn = sqlite3.connect('sentinel_history.db')
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO history (timestamp, mode, target, report) VALUES (?, ?, ?, ?)",
              (timestamp, mode, target, report))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect('sentinel_history.db')
    c = conn.cursor()
    c.execute("SELECT * FROM history ORDER BY id DESC")
    data = c.fetchall()
    conn.close()
    return data

# --- PDF GENERATOR ---
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Sentinel AI Security Report', 0, 1, 'C')
        self.ln(5)

def create_pdf(report_text, target):
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, txt=f"Target: {target}\nGenerated on: {datetime.now()}\n\n" + report_text)
    return pdf.output(dest='S').encode('latin-1', 'replace')

# --- MAIN UI ---
st.set_page_config(page_title="Sentinel AI Auditor", page_icon="🛡️", layout="wide")
init_db()

st.title("🛡️ Sentinel: Autonomous AI Security Auditor")

# Sidebar for History
st.sidebar.title("📚 Scan History")
history_data = get_history()
for h in history_data:
    if st.sidebar.button(f"{h[1]} | {h[2][:10]}", key=h[0]):
        st.session_state['view_report'] = h[4]
        st.session_state['view_target'] = h[3]

# Mode Selector
scan_mode = st.selectbox("🎯 Choose Scanning Mode:", ["Code Auditor", "URL Scanner"])

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Input Source")
    input_data = ""
    if scan_mode == "Code Auditor":
        input_data = st.text_area("Paste Python code:", height=300)
    else:
        input_data = st.text_input("Enter URL:", placeholder="scanme.nmap.org")

    if st.button("🚀 Analyze with Sentinel", use_container_width=True):
        if input_data.strip():
            with st.spinner(f"Running {scan_mode}..."):
                initial_state = {"input_type": scan_mode, "input_value": input_data, "scan_raw_output": "", "final_report": ""}
                result = sentinel_agent.invoke(initial_state)
                
                # Save to DB
                save_to_history(scan_mode, input_data[:30], result["final_report"])
                st.session_state['last_report'] = result["final_report"]
                st.session_state['last_target'] = input_data[:30]
                st.rerun()

with col2:
    st.subheader("📊 Security Audit Report")
    report_to_show = st.session_state.get('view_report', st.session_state.get('last_report', ""))
    target_name = st.session_state.get('view_target', st.session_state.get('last_target', "Scan"))

    if report_to_show:
        st.markdown(report_to_show)
        
        # Download PDF Button
        pdf_bytes = create_pdf(report_to_show, target_name)
        st.download_button(
            label="📥 Download Report as PDF",
            data=pdf_bytes,
            file_name=f"Sentinel_Report_{target_name}.pdf",
            mime="application/pdf"
        )
    else:
        st.info("Run a scan or select from history to see results.")