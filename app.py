import streamlit as st

# 🌞 Page setup
st.set_page_config(page_title="SIRAJ – Energy Scorecard", page_icon="☀️", layout="centered")

# 🎨 Custom CSS Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@500&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
        direction: ltr;
        text-align: left;
    }

    /* Background gradient */
    body {
        background: radial-gradient(circle at top, #FFFBE6, #FFFFFF 60%);
    }

    /* Title */
    h1 {
        color: #004225;
        text-align: center;
        font-weight: 700;
        font-size: 2.2em;
        margin-bottom: 0.5em;
    }

    /* Buttons */
    .stButton>button {
        background-color: #EBBC00;
        color: #004225;
        border: none;
        font-weight: 600;
        border-radius: 8px;
        height: 45px;
        width: 100%;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #d4a900;
        color: white;
        transform: scale(1.03);
    }

    /* Result boxes */
    .stSuccess {
        background-color: #e8f5e9 !important;
        border: 1px solid #004225 !important;
        border-radius: 10px !important;
        color: #004225 !important;
        font-weight: bold;
    }
    .stInfo {
        background-color: #fef9e7 !important;
        border: 1px solid #EBBC00 !important;
        border-radius: 10px !important;
        color: #555 !important;
        font-weight: bold;
    }

    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# 🌞 Main title
st.markdown("<h1>⚡ SIRAJ – Energy Scorecard</h1>", unsafe_allow_html=True)

# 🏙️ User inputs
city = st.selectbox("🌍 Select your city", ["Jeddah", "Riyadh", "Makkah", "Dammam", "Madinah"])
area = st.number_input("☀️ Roof Area (m²)", min_value=1, max_value=500, step=5)

# 🧮 Calculate button
if st.button("Calculate Energy Scorecard ⚡"):
    # Simple estimation model
    irradiance = 1800  # Average solar irradiance (kWh/m²/year)
    efficiency = 0.2   # 20% panel efficiency
    system_loss = 0.15 # 15% losses

    # Energy production calculation
    energy = area * efficiency * irradiance * (1 - system_loss) / 1000
    co2 = energy * 0.45  # CO₂ offset (tons)

    # 🧾 Display results
    st.success(f"🔋 Estimated Annual Energy Output: {energy:.2f} MWh")
    st.info(f"🌿 Equivalent Carbon Offset: {co2:.2f} tons CO₂")
    
    st.caption("☀️ Powered by Aseel Al-Amri – From Sunlight to Intelligence")
