import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import streamlit as st
from ai_management_consulting_firm.config_loader import load_config
from ai_management_consulting_firm.main import run
from ai_management_consulting_firm.utils import friendly_error, validate

st.set_page_config(page_title="AI Management Consulting Firm", layout="wide")
st.title("AI Management Consulting Firm")
try:
    crew, agents, tasks = load_config()
except (ValueError, KeyError) as e:
    st.error(f"Configuration error: {e}")
    st.stop()

SAMPLE = {"client_name": "ABC Healthcare Technologies", "industry": "Healthcare Technology",
    "domain": "Healthcare platforms", "geography": "India",
    "situation": "Operations rely on manual processes.",
    "problem": "Improve operational efficiency, reduce manual processes and introduce Generative AI into healthcare platforms.",
    "objectives": "Improve efficiency; reduce operating costs; AI automation; better customer experience; 12-month AI roadmap.",
    "company_size": "201-1000", "amount": 5000000, "months": 12,
    "areas_list": ["AI Strategy", "Generative AI Adoption", "Operational Excellence"]}
if st.button("Load sample client"):
    st.session_state.update(SAMPLE)

st.header("Client information")
left, right = st.columns(2)
v = {}
v["client_name"] = left.text_input("Client/company name", key="client_name")
v["industry"] = right.text_input("Industry", key="industry")
v["company_size"] = left.selectbox("Company size", ["1-50", "51-200", "201-1000", "1000+"], key="company_size")
v["geography"] = right.text_input("Country/geography", key="geography")
v["domain"] = st.text_input("Business domain", key="domain")
v["situation"] = st.text_area("Current business situation", key="situation")
v["problem"] = st.text_area("Main business problem", key="problem")
v["objectives"] = st.text_area("Business objectives", key="objectives")
amount = left.number_input("Budget (0 = not given)", min_value=0, step=10000, key="amount")
currency = right.selectbox("Currency", ["INR", "USD", "EUR", "GBP"])
v["budget"] = f"{currency} {amount}" if amount else "Not provided"
st.session_state.setdefault("months", 12)
v["timeline"] = f"{st.number_input('Timeline (months)', 1, 60, key='months')} months"
v["instructions"] = st.text_area("Additional instructions") or "None"

st.header("Consulting options")
v["areas"] = ", ".join(st.multiselect("Consulting areas", [
    "Business Transformation", "Digital Transformation", "AI Strategy", "Generative AI Adoption",
    "Technology Strategy", "Operational Excellence", "Cost Optimization", "Market Expansion",
    "Financial Analysis", "Organizational Transformation"], key="areas_list"))

st.header("Agent configuration")
st.caption(f"Model: {crew['llm']['model']}")
done = st.session_state.get("outputs", {})
for name, a in agents.items():
    mine = [t for t, c in tasks.items() if c["agent"] == name]
    status = "Completed in last run" if all(t in done for t in mine) else "Ready"
    with st.expander(f"{name.replace('_', ' ').title()}: {status}"):
        st.write(f"**Role:** {a['role']}\n\n**Goal:** {a['goal']}\n\n**Tasks:** {', '.join(mine)}")
        st.json(a)

st.header("Run consulting project")
if st.button("RUN AI CONSULTING PROJECT", type="primary", use_container_width=True):
    st.session_state.pop("outputs", None)
    problems = validate(v)
    if problems:
        st.error("; ".join(problems))
    else:
        bar = st.progress(0.0, "Running. Progress updates when each task finishes.")
        count = []
        def finished(name):
            count.append(name)
            bar.progress(len(count) / len(tasks), f"Finished: {name}")
        try:
            outputs, folder = run(v, finished)
            st.session_state.update(outputs=outputs, folder=str(folder))
            st.success(f"Saved to {folder}")
        except Exception as e:
            st.error(friendly_error(e) + " Any finished tasks are saved in output/.")

if st.session_state.get("outputs"):
    st.header("Results")
    folder = Path(st.session_state["folder"])
    for name, text in st.session_state["outputs"].items():
        with st.expander(name.replace("_", " ").title()):
            st.markdown(text)
            st.download_button("Download this report", text, f"{name}.md", key=f"d_{name}")
    st.download_button("Download Markdown report", (folder / "report.md").read_bytes(), "report.md")
    st.download_button("Download PDF report", (folder / "report.pdf").read_bytes(), "report.pdf")