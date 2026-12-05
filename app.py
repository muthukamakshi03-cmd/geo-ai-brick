import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import date

st.set_page_config(page_title="GEO-AI BRICK", page_icon="🧱", layout="wide")

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)
RESULTS_FILE = DATA_DIR / "experimental_results.csv"

st.title("🧱 GEO-AI BRICK")
st.caption("Simple Sustainable Geopolymer Brick Dashboard")
st.info(
    "Research prototype: calculations and records are intended for preliminary "
    "academic exploration. Validate material properties, emission factors, costs, "
    "and test procedures before using results in research conclusions or construction."
)

PAGES = [
    "Home",
    "Mix Design",
    "Strength Prediction",
    "Mix Comparison",
    "Carbon & Cost",
    "Experimental Results",
]
page = st.sidebar.radio("Navigate", PAGES)
st.sidebar.markdown("---")
st.sidebar.caption("AI prediction is not active until a trained and validated model is supplied.")

def load_results():
    if RESULTS_FILE.exists():
        try:
            return pd.read_csv(RESULTS_FILE)
        except Exception:
            st.warning("Could not read the saved results file. Start with an empty table.")
    return pd.DataFrame(columns=[
        "Mix ID", "Test Date", "Curing Age (days)", "Compressive Strength (MPa)",
        "Notes"
    ])

if page == "Home":
    st.subheader("Project overview")
    st.write(
        "A starter workspace for recording geopolymer brick mix designs, comparing "
        "formulations, documenting laboratory results, and exploring preliminary "
        "carbon and cost estimates."
    )
    c1, c2, c3 = st.columns(3)
    results = load_results()
    c1.metric("Recorded test results", len(results))
    c2.metric("Mix designs in this session", len(st.session_state.get("mixes", [])))
    c3.metric("AI model status", "Not connected")
    st.markdown("### Dashboard modules")
    st.markdown(
        "- **Mix Design:** enter constituent quantities and save a formulation.\n"
        "- **Strength Prediction:** reserved for a future validated machine-learning model.\n"
        "- **Mix Comparison:** compare saved mix quantities.\n"
        "- **Carbon & Cost:** calculate estimates from factors and prices you provide.\n"
        "- **Experimental Results:** enter or import actual laboratory observations."
    )
    st.markdown("### Getting started")
    st.write("Begin in **Mix Design**, save at least two formulations, then compare them.")

elif page == "Mix Design":
    st.subheader("Geopolymer mix design")
    st.write("Enter constituent masses for one batch. Use consistent units (kg).")
    with st.form("mix_form"):
        mix_id = st.text_input("Mix ID", value=f"MIX-{len(st.session_state.get('mixes', []))+1:03d}")
        cols = st.columns(3)
        binder = cols[0].number_input("Binder / precursor (kg)", min_value=0.0, value=1.0, step=0.1)
        activator = cols[1].number_input("Alkaline activator solution (kg)", min_value=0.0, value=0.4, step=0.1)
        aggregate = cols[2].number_input("Fine aggregate (kg)", min_value=0.0, value=2.0, step=0.1)
        cols2 = st.columns(3)
        water = cols2[0].number_input("Additional water (kg)", min_value=0.0, value=0.1, step=0.05)
        fibre = cols2[1].number_input("Fibre / additive (kg)", min_value=0.0, value=0.0, step=0.05)
        curing = cols2[2].number_input("Planned curing age (days)", min_value=1, value=7, step=1)
        notes = st.text_input("Notes (optional)")
        submitted = st.form_submit_button("Save mix design")
    if submitted:
        if not mix_id.strip():
            st.error("Please enter a Mix ID.")
        else:
            record = {
                "Mix ID": mix_id.strip(), "Binder (kg)": binder,
                "Activator (kg)": activator, "Aggregate (kg)": aggregate,
                "Water (kg)": water, "Fibre/Additive (kg)": fibre,
                "Planned curing age (days)": curing, "Notes": notes
            }
            mixes = st.session_state.setdefault("mixes", [])
            if any(m["Mix ID"] == record["Mix ID"] for m in mixes):
                st.error("That Mix ID already exists in this session. Choose another ID.")
            else:
                mixes.append(record)
                st.success(f"Saved {mix_id}.")
    mixes = st.session_state.get("mixes", [])
    if mixes:
        df = pd.DataFrame(mixes)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button("Download mix designs (CSV)", df.to_csv(index=False), "geo_ai_mix_designs.csv", "text/csv")
    else:
        st.caption("No mix designs saved yet.")

elif page == "Strength Prediction":
    st.subheader("AI compressive-strength prediction")
    st.warning("Prediction is currently disabled. No trained model or validated dataset is included in this starter project.")
    st.write(
        "To activate this module, the research team must provide a properly prepared "
        "experimental dataset, define input features and target units, train and "
        "validate a model, and save the approved model file in the models folder."
    )
    st.markdown("**Suggested future inputs:** precursor composition, activator-to-binder ratio, "
                "liquid-to-solid ratio, aggregate content, curing temperature, and curing age.")
    st.markdown("**Required target:** measured compressive strength (MPa), with test method and specimen details documented.")
    st.caption("Do not treat sample values or unvalidated model outputs as laboratory evidence.")

elif page == "Mix Comparison":
    st.subheader("Compare saved mix designs")
    mixes = st.session_state.get("mixes", [])
    if len(mixes) < 1:
        st.info("Save mix designs in the Mix Design section to compare them here.")
    else:
        df = pd.DataFrame(mixes)
        st.dataframe(df, use_container_width=True, hide_index=True)
        numeric = ["Binder (kg)", "Activator (kg)", "Aggregate (kg)", "Water (kg)", "Fibre/Additive (kg)"]
        chart_df = df.melt(id_vars="Mix ID", value_vars=numeric, var_name="Constituent", value_name="Mass (kg)")
        fig = px.bar(chart_df, x="Mix ID", y="Mass (kg)", color="Constituent", barmode="group",
                     title="Constituent mass by mix")
        st.plotly_chart(fig, use_container_width=True)
        st.download_button("Download comparison (CSV)", df.to_csv(index=False), "geo_ai_mix_comparison.csv", "text/csv")

elif page == "Carbon & Cost":
    st.subheader("Preliminary carbon and cost estimator")
    st.warning(
        "This is a user-input calculator, not a verified life-cycle assessment. "
        "Enter factors from documented, appropriate sources for your materials and location."
    )
    mixes = st.session_state.get("mixes", [])
    if not mixes:
        st.info("Save a mix design first.")
    else:
        mix_names = [m["Mix ID"] for m in mixes]
        chosen = st.selectbox("Choose mix", mix_names)
        mix = next(m for m in mixes if m["Mix ID"] == chosen)
        st.markdown("#### Enter unit prices and emission factors")
        st.caption("All prices are per kg; all emission factors are kg CO₂e per kg of material.")
        inputs = {}
        for label, key in [
            ("Binder / precursor", "Binder (kg)"),
            ("Activator solution", "Activator (kg)"),
            ("Fine aggregate", "Aggregate (kg)"),
            ("Additional water", "Water (kg)"),
            ("Fibre / additive", "Fibre/Additive (kg)")
        ]:
            with st.expander(label, expanded=(key in ["Binder (kg)", "Activator (kg)", "Aggregate (kg)"])):
                a, b = st.columns(2)
                price = a.number_input(f"{label} price (₹/kg)", min_value=0.0, value=0.0, key=f"p_{key}")
                factor = b.number_input(f"{label} emission factor (kg CO₂e/kg)", min_value=0.0, value=0.0, key=f"e_{key}")
                inputs[key] = (price, factor)
        total_cost = sum(mix[k] * inputs[k][0] for k in inputs)
        total_carbon = sum(mix[k] * inputs[k][1] for k in inputs)
        total_mass = sum(mix[k] for k in inputs)
        a, b, c = st.columns(3)
        a.metric("Estimated material cost", f"₹{total_cost:,.2f}")
        b.metric("Estimated material emissions", f"{total_carbon:,.3f} kg CO₂e")
        c.metric("Total batch mass", f"{total_mass:,.3f} kg")
        st.caption("Excludes transport, processing energy, moulding, curing energy, waste, and end-of-life unless separately added to your factors.")

elif page == "Experimental Results":
    st.subheader("Experimental results")
    st.write("Enter measured laboratory results or import a CSV file. Imported records are not modified.")
    with st.form("result_form"):
        a, b = st.columns(2)
        rid = a.text_input("Mix ID")
        test_date = b.date_input("Test date", value=date.today())
        c, d = st.columns(2)
        age = c.number_input("Curing age (days)", min_value=1, value=7)
        strength = d.number_input("Measured compressive strength (MPa)", min_value=0.0, value=0.0, step=0.1)
        notes = st.text_input("Test notes / standard / specimen details")
        add = st.form_submit_button("Add laboratory result")
    current = load_results()
    if add:
        if not rid.strip() or strength <= 0:
            st.error("Enter a Mix ID and a positive measured strength.")
        else:
            new = pd.DataFrame([{
                "Mix ID": rid.strip(), "Test Date": test_date.isoformat(),
                "Curing Age (days)": int(age),
                "Compressive Strength (MPa)": float(strength), "Notes": notes
            }])
            current = pd.concat([current, new], ignore_index=True)
            current.to_csv(RESULTS_FILE, index=False)
            st.success("Laboratory result saved to data/experimental_results.csv.")
    uploaded = st.file_uploader("Or import experimental results (CSV)", type=["csv"])
    if uploaded is not None:
        try:
            imported = pd.read_csv(uploaded)
            st.write("Preview of imported file")
            st.dataframe(imported, use_container_width=True)
            st.caption("Import preview only: the uploaded file is not automatically merged into your saved records.")
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
    current = load_results()
    if not current.empty:
        st.markdown("### Saved results")
        st.dataframe(current, use_container_width=True, hide_index=True)
        st.download_button("Download laboratory results (CSV)", current.to_csv(index=False), "geo_ai_experimental_results.csv", "text/csv")
        if "Compressive Strength (MPa)" in current.columns:
            valid = current.dropna(subset=["Compressive Strength (MPa)"])
            if not valid.empty:
                fig = px.scatter(valid, x="Curing Age (days)", y="Compressive Strength (MPa)",
                                 color="Mix ID", title="Measured compressive strength vs curing age")
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.caption("No laboratory results have been recorded yet.")

st.sidebar.markdown("---")
st.sidebar.caption("GEO-AI BRICK • Starter project • Local data is stored in the project folder.")
