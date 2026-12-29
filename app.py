import streamlit as st
import requests
import pandas as pd


# --------------------------------------------------------------------------
# Page configuration
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------------------------------
# Custom styling
# --------------------------------------------------------------------------
def inject_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Sora:wght@600;700&family=Inter:wght@400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        h1, h2, h3, h4, .brand-mark, [data-testid="stMetricValue"] {
            font-family: 'Sora', sans-serif;
        }

        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header[data-testid="stHeader"] { background: transparent; }

        .block-container {
            padding-top: 2.5rem;
            padding-bottom: 3rem;
            max-width: 1080px;
        }

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {
            background-color: #0E1826;
            border-right: 1px solid rgba(255,255,255,0.06);
        }
        .brand-mark {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 1.15rem;
            font-weight: 700;
            color: #F4F7F9;
            margin-bottom: 6px;
        }
        .brand-mark span.dot {
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 3px;
            background: linear-gradient(135deg, #14B8A6, #0891B2);
        }
        .sidebar-sub {
            color: #8B98A9;
            font-size: 0.85rem;
            line-height: 1.5;
            margin-bottom: 1.1rem;
        }

        /* ---------- Header ---------- */
        .app-title {
            font-size: 2.15rem;
            font-weight: 700;
            color: #F4F7F9;
            margin-bottom: 0.2rem;
        }
        .app-subtitle {
            color: #93A1B4;
            font-size: 1.02rem;
            margin-bottom: 1.6rem;
        }

        /* ---------- Tabs ---------- */
        [data-baseweb="tab-list"] {
            gap: 28px;
            border-bottom: 1px solid rgba(255,255,255,0.08);
        }
        [data-baseweb="tab"] {
            background: transparent;
            padding: 8px 2px;
            font-weight: 500;
            color: #8B98A9;
        }
        [aria-selected="true"][data-baseweb="tab"] {
            color: #F4F7F9 !important;
            border-bottom: 2px solid #14B8A6 !important;
        }

        /* ---------- Expander ---------- */
        details {
            background-color: #121C2B;
            border: 1px solid rgba(255,255,255,0.06);
            border-left: 3px solid rgba(20,184,166,0.55);
            border-radius: 10px;
            margin-bottom: 14px;
        }
        summary {
            font-weight: 600;
            font-size: 0.98rem;
            color: #E7ECF1;
            padding: 4px 2px;
        }

        /* ---------- Inputs ---------- */
        .stNumberInput label {
            color: #AEB9C7;
            font-size: 0.86rem;
            font-weight: 500;
        }
        .stNumberInput input {
            background-color: #0E1826;
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 8px;
            color: #F4F7F9;
        }
        .stNumberInput input:focus {
            border-color: #14B8A6;
            box-shadow: 0 0 0 1px #14B8A6;
        }

        /* ---------- Buttons ---------- */
        .stButton > button, .stFormSubmitButton > button {
            width: 100%;
            border: none;
            border-radius: 10px;
            padding: 0.65rem 1rem;
            font-weight: 600;
            font-size: 0.98rem;
            color: #051318;
            background: linear-gradient(135deg, #2DD4BF, #0891B2);
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }
        .stButton > button:hover, .stFormSubmitButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 20px rgba(20,184,166,0.28);
            color: #051318;
        }
        .stButton > button:active, .stFormSubmitButton > button:active {
            transform: translateY(0px);
        }

        /* ---------- Result panel ---------- */
        .result-panel {
            border-radius: 10px;
            padding: 1.3rem 1.5rem;
            margin-top: 0.4rem;
            animation: rise 0.35s ease;
        }
        .result-panel.high {
            background: rgba(248,113,113,0.08);
            border-left: 4px solid #F87171;
        }
        .result-panel.low {
            background: rgba(52,211,153,0.08);
            border-left: 4px solid #34D399;
        }
        .result-panel h3 {
            margin: 0 0 4px 0;
            font-size: 1.25rem;
            color: #F4F7F9;
        }
        .result-panel p {
            margin: 0;
            color: #AEB9C7;
            font-size: 0.92rem;
        }
        @keyframes rise {
            from { opacity: 0; transform: translateY(6px); }
            to { opacity: 1; transform: translateY(0); }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css()


# --------------------------------------------------------------------------
# Sidebar
# --------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="brand-mark"><span class="dot"></span>GlucoSense</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="sidebar-sub">Estimates diabetes risk from routine clinical '
        "measurements using a trained ANN model.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.markdown("**Backend connection**")
    base_url = st.text_input(
        "Prediction endpoint",
        value="https://diabetes-prediction-ann-api.onrender.com",
        label_visibility="collapsed",
    ).strip().rstrip("/")
    st.caption("Should point at your running FastAPI app (no trailing slash).")

    if st.button("Test connection"):
        try:
            ping_resp = requests.get(f"{base_url}/ping", timeout=90)
            content_type = ping_resp.headers.get("content-type", "")
            if "text/html" in content_type or "Just a moment" in ping_resp.text:
                st.warning("Backend hit a Cloudflare/Render security check instead of FastAPI.")
            elif ping_resp.status_code == 200:
                st.success("Backend is reachable.")
            else:
                st.warning(f"Backend responded with status {ping_resp.status_code}.")
        except requests.exceptions.Timeout:
            st.error("Connection timed out (Render free tier may still be waking up).")
        except requests.exceptions.RequestException:
            st.error("Backend is not reachable.")

    st.markdown("---")
    st.caption("For educational use only — not a medical diagnosis.")

predict_url = f"{base_url}/predict"


# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------
st.markdown('<div class="app-title">Diabetes Risk Predictor</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">Enter a patient\'s vitals to estimate diabetes risk in seconds.</div>',
    unsafe_allow_html=True,
)

tab_predict, tab_about = st.tabs(["Prediction", "About the model"])


# --------------------------------------------------------------------------
# Tab 1 — Prediction
# --------------------------------------------------------------------------
with tab_predict:
    with st.form("prediction_form"):
        with st.expander("Patient profile", expanded=True):
            c1, c2 = st.columns(2)
            with c1:
                pregnancies = st.number_input(
                    "Pregnancies", min_value=0, max_value=20, value=1, step=1,
                    help="Number of times pregnant",
                )
            with c2:
                age = st.number_input(
                    "Age", min_value=20, max_value=120, value=25, step=1,
                    help="Age in years",
                )

        with st.expander("Vital signs", expanded=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                glucose = st.number_input(
                    "Glucose (mg/dL)", min_value=40, max_value=500, value=100, step=1,
                    help="Plasma glucose concentration",
                )
            with c2:
                blood_pressure = st.number_input(
                    "Diastolic blood pressure (mm Hg)", min_value=40, max_value=250, value=72, step=1,
                    help="Diastolic (lower) blood pressure reading",
                )
            with c3:
                skin_thickness = st.number_input(
                    "Skin thickness (mm)", min_value=5, max_value=100, value=20, step=1,
                    help="Triceps skin fold thickness",
                )

        with st.expander("Lab results", expanded=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                insulin = st.number_input(
                    "Insulin (mu U/ml)", min_value=2, max_value=850, value=80, step=1,
                    help="2-hour serum insulin",
                )
            with c2:
                bmi = st.number_input(
                    "BMI", min_value=10.0, max_value=80.0, value=24.0, step=0.1, format="%.1f",
                )
            with c3:
                dpf = st.number_input(
                    "Diabetes pedigree function", min_value=0.05, max_value=3.0,
                    value=0.5, step=0.01, format="%.2f",
                    help="Likelihood of diabetes based on family history",
                )

        st.caption("Tip: after typing a value, press Enter or Tab before clicking Predict risk — otherwise the last edited field may not register.")
        submitted = st.form_submit_button("Predict risk")

    if submitted:
        payload = {
            "Pregnancies": int(pregnancies),
            "Glucose": int(glucose),
            "BloodPressure": int(blood_pressure),
            "SkinThickness": int(skin_thickness),
            "Insulin": int(insulin),
            "BMI": float(bmi),
            "DiabetesPedigreeFunction": float(dpf),
            "Age": int(age),
        }

        with st.expander("Request payload sent to the API", expanded=False):
            st.json(payload)

        response = None
        with st.spinner("Sending data to the model..."):
            try:
                response = requests.post(predict_url, json=payload, timeout=90)
                content_type = response.headers.get("content-type", "")

                if "text/html" in content_type or "Just a moment" in response.text:
                    st.error(
                        "Render/Cloudflare ne is request par security challenge laga diya hai "
                        "(yeh app code ka error nahi hai). Thodi der baad try karein ya `/docs` par check karein."
                    )
                else:
                    response.raise_for_status()
                    result = response.json()

                    prediction_text = str(result.get("prediction", "Unknown"))
                    probability = float(result.get("probability", 0.0))
                    risk_level = result.get("risk_level", "Unknown")
                    threshold_used = float(result.get("threshold_used", 0.3))
                    message = result.get("message", "No additional message provided.")

                    # Read API 'confidence' directly; fallback handles older backend responses
                    raw_confidence = result.get("confidence")
                    if raw_confidence is not None:
                        confidence = float(raw_confidence)
                    else:
                        confidence = probability if risk_level == "High" else (1.0 - probability)

                    # 2. Displaying Results beautifully
                    st.subheader("Diagnostic Report")
                    st.markdown("<br>", unsafe_allow_html=True)

                    # columns for layout
                    res_col1, res_col2 = st.columns([1.4, 1])

                    with res_col1:
                        if risk_level == "High":
                            st.markdown(
                                f"""
                                <div class="result-panel high">
                                    <h3>Elevated risk</h3>
                                    <p>The model flags this profile as higher risk for diabetes.
                                    Recommend clinical follow-up.</p>
                                    <p><strong>Prediction:</strong> {prediction_text.capitalize()}</p>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                            st.warning(
                                f"**Diabetes Risk Probability:** {probability * 100:.2f}% "
                                f"({probability:.4f} — Threshold > {threshold_used} used for safety)"
                            )
                        else:
                            st.markdown(
                                f"""
                                <div class="result-panel low">
                                    <h3>Low risk</h3>
                                    <p>The model does not flag this profile as high risk
                                    based on the values entered.</p>
                                    <p><strong>Prediction:</strong> {prediction_text.capitalize()}</p>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                            st.info(
                                f"**Diabetes Risk Probability:** {probability * 100:.2f}% "
                                f"({probability:.4f} — Threshold > {threshold_used})"
                            )
                        st.caption(f"📝 *{message}*")

                    with res_col2:
                        conf_val = confidence / 100 if confidence > 1 else confidence
                        st.metric("Model confidence", f"{conf_val * 100:.1f}%")
                        st.progress(min(max(conf_val, 0.0), 1.0))

            except requests.exceptions.Timeout:
                st.error(
                    "The backend took too long to respond (timeout after 90s). "
                    "If Render free tier was sleeping, click **Predict risk** again."
                )
            except requests.exceptions.ConnectionError:
                st.error(
                    f"Couldn't reach the backend at `{predict_url}`. "
                    "Make sure your FastAPI server is running."
                )
            except requests.exceptions.HTTPError:
                detail = response.text[:300] if response is not None else "no response"
                st.error(f"The server responded with status {response.status_code}: {detail}")
            except Exception as e:
                st.error(f"Something went wrong while getting a prediction: {e}")


# --------------------------------------------------------------------------
# Tab 2 — About the model
# --------------------------------------------------------------------------
with tab_about:
    st.markdown("#### What this app does")
    st.write(
        "This tool sends eight routine clinical measurements to a ANN "
        "model and returns an estimate of diabetes risk. Ann trained on "
        "Pima Indians Diabetes dataset."
    )

    st.markdown("#### Input features")
    feature_info = pd.DataFrame(
        [
            ("Pregnancies", "Number of times pregnant", "0 – 20"),
            ("Glucose", "Plasma glucose concentration (mg/dL)", "40 – 500"),
            ("BloodPressure", "Diastolic blood pressure (mm Hg)", "40 – 250"),
            ("SkinThickness", "Triceps skin fold thickness (mm)", "5 – 100"),
            ("Insulin", "2-hour serum insulin (mu U/ml)", "2 – 850"),
            ("BMI", "Body mass index", "10.0 – 80.0"),
            ("DiabetesPedigreeFunction", "Family-history-based likelihood score", "0.05 – 3.0"),
            ("Age", "Age in years", "20 – 120"),
        ],
        columns=["Field", "Description", "Accepted range"],
    )
    st.dataframe(feature_info, hide_index=True, width='stretch')

    st.markdown("#### A note on use")
    st.caption(
        "This app is for educational purposes only and does not provide medical advice. "
        "Always consult a qualified healthcare professional for diagnosis or treatment decisions."
    )


# --------------------------------------------------------------------------
# Footer
# --------------------------------------------------------------------------
st.markdown(
    """
    <div class="app-footer">
        <span class="footer-brand">GlucoSense</span>
        <span>Educational project — not a medical diagnosis</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="app-footer">
        <span>Developed by Rafay</span>
    </div>
    """,
    unsafe_allow_html=True,
)
