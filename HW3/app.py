import streamlit as st

st.set_page_config(
    page_title="Sleep Quality Demo",
    page_icon="😴",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
    .main {
        padding-top: 1.2rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    .hero-card {
        background: linear-gradient(135deg, #eef4ff 0%, #f8f5ff 100%);
        border: 1px solid #d9e2f2;
        border-radius: 22px;
        padding: 28px 32px 20px 32px;
        margin-bottom: 18px;
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        color: #1f2a44;
        margin-bottom: 0.25rem;
        text-align: center;
    }

    .hero-subtitle {
        font-size: 1.15rem;
        color: #4b5563;
        text-align: center;
        margin-bottom: 0;
    }

    .section-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 18px;
        padding: 20px 20px 14px 20px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.04);
        min-height: 100%;
    }

    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1f2a44;
        margin-bottom: 1rem;
    }

    .profile-line {
        font-size: 1rem;
        color: #1f2937;
        margin-bottom: 0.5rem;
    }

    .prediction-card {
        border-radius: 22px;
        padding: 24px 28px;
        margin-top: 10px;
        margin-bottom: 14px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.06);
    }

    .pred-good {
        background: linear-gradient(135deg, #ecfdf3 0%, #d1fae5 100%);
        border: 1px solid #86efac;
    }

    .pred-average {
        background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 100%);
        border: 1px solid #fdba74;
    }

    .pred-poor {
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
        border: 1px solid #fca5a5;
    }

    .pred-label {
        font-size: 1rem;
        font-weight: 600;
        color: #374151;
        margin-bottom: 0.35rem;
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }

    .pred-value {
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.25rem;
    }

    .pred-message {
        font-size: 1.05rem;
        color: #374151;
        margin-bottom: 0;
    }

    .mini-note {
        font-size: 0.95rem;
        color: #6b7280;
    }

    .footer-note {
        color: #6b7280;
        font-size: 0.9rem;
        text-align: center;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Helper functions ----------
def get_prediction(sleep_hours: int, stress_level: int, device_use: str):
    score = 0

    if sleep_hours >= 8:
        score += 2
    elif sleep_hours >= 6:
        score += 1
    else:
        score -= 2

    if stress_level <= 3:
        score += 2
    elif stress_level <= 6:
        score += 0
    else:
        score -= 2

    if device_use == "Low":
        score += 1
    elif device_use == "Medium":
        score += 0
    else:
        score -= 1

    if score >= 3:
        prediction = "Good"
        message = "This combination suggests healthier sleep-related behavior."
        color = "#15803d"
        card_class = "pred-good"
    elif score >= 0:
        prediction = "Average"
        message = "This combination suggests moderate sleep quality."
        color = "#ea580c"
        card_class = "pred-average"
    else:
        prediction = "Poor"
        message = "This combination suggests poorer sleep-related behavior."
        color = "#dc2626"
        card_class = "pred-poor"

    return score, prediction, message, color, card_class


def get_model_tendency(prediction: str):
    if prediction == "Good":
        return (
            "The model is more confident in predicting good sleep, "
            "which matches our poster's main finding."
        )
    return (
        "This is a less clear case. In our poster, we found that models "
        "struggle more with poor vs average sleep."
    )


def get_factor_explanation(sleep_hours: int, stress_level: int, device_use: str):
    parts = []

    if sleep_hours >= 8:
        parts.append("longer sleep duration improves the prediction")
    elif sleep_hours >= 6:
        parts.append("moderate sleep duration provides limited support")
    else:
        parts.append("short sleep duration lowers the prediction")

    if stress_level <= 3:
        parts.append("low stress level improves the prediction")
    elif stress_level <= 6:
        parts.append("moderate stress has little effect")
    else:
        parts.append("high stress level lowers the prediction")

    if device_use == "Low":
        parts.append("low device use slightly improves the prediction")
    elif device_use == "Medium":
        parts.append("medium device use has little effect")
    else:
        parts.append("high device use slightly lowers the prediction")

    return "; ".join(parts).capitalize() + "."


# ---------- Header ----------
st.markdown("""
<div class="hero-card">
    <div class="hero-title">😴 Student Sleep Quality Demo</div>
    <p class="hero-subtitle">
        Adjust the inputs below to explore how sleep-related factors affect predicted sleep quality.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- Main top area ----------
col1, col2, col3 = st.columns([1.15, 1.15, 0.9], gap="large")

# LEFT: inputs
with col1:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Inputs</div>', unsafe_allow_html=True)

    sleep_hours = st.slider("Sleep Duration (hours)", 0, 12, 7)
    stress_level = st.slider("Stress Level (1 = low, 10 = high)", 1, 10, 5)
    device_use = st.selectbox("Device Use Before Bed", ["Low", "Medium", "High"])

    st.markdown(
        '<p class="mini-note">Try changing the values to see how the prediction and image update.</p>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

# prediction logic
score, prediction, message, color, card_class = get_prediction(
    sleep_hours, stress_level, device_use
)

# MIDDLE: profile + image
with col2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Current Profile</div>', unsafe_allow_html=True)

    st.markdown(f'<div class="profile-line"><b>Sleep Duration:</b> {sleep_hours} hours</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="profile-line"><b>Stress Level:</b> {stress_level}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="profile-line"><b>Device Use Before Bed:</b> {device_use}</div>', unsafe_allow_html=True)

    if prediction == "Good":
        image_path = "img/img4.jpg"
    elif prediction == "Average":
        image_path = "img/img1.jpg"
    else:
        image_path = "img/img3.jpg"

    st.image(image_path, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# RIGHT: quick insight
with col3:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Quick Insight</div>', unsafe_allow_html=True)

    st.info(
        "Models tend to predict good sleep more easily, "
        "but struggle to distinguish poor vs average."
    )

    st.metric("Current Prediction", prediction)
    st.metric("Sleep Hours", f"{sleep_hours}h")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------- Prediction section ----------
st.markdown("## Prediction")

st.markdown(
    f"""
    <div class="prediction-card {card_class}">
        <div class="pred-label">Predicted Sleep Quality</div>
        <div class="pred-value" style="color:{color};">{prediction}</div>
        <p class="pred-message">{message}</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.progress(min(max((score + 5) / 10, 0.0), 1.0))

# ---------- Explanation section ----------
info_col1, info_col2 = st.columns([1, 1], gap="large")

with info_col1:
    st.markdown("### Why this prediction?")
    st.write(get_factor_explanation(sleep_hours, stress_level, device_use))

    st.markdown("### Model tendency")
    st.info(get_model_tendency(prediction))

with info_col2:
    st.markdown("### Why this matters")
    st.write(
        "This demo reflects the main pattern from our poster: models tend to predict "
        "**good sleep** more easily, while **poor** and **average** cases are harder to distinguish."
    )

    with st.expander("Interpretation notes"):
        st.write(
            "This is a simplified interactive demonstration based on the main patterns "
            "observed in our analysis. It is designed to improve interpretability and "
            "help the audience understand our findings more intuitively."
        )

st.markdown("---")
st.markdown(
    '<div class="footer-note">Simplified demo for presentation purposes; not a direct deployment of the original trained models.</div>',
    unsafe_allow_html=True
)
