import streamlit as st


# ===========================
# HERO
# ===========================

def hero():

    st.container()

    st.markdown("""
    <div class="hero">
        <h1>📦 DemandIQ AI</h1>
        <p>
        <b>AI Powered Retail Demand Forecasting Platform</b><br><br>
        Predict future product sales using Machine Learning,
        optimize inventory,
        reduce stock shortages,
        improve business decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ===========================
# KPI CARDS
# ===========================

def cards():

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            label="📦 Dataset",
            value="8,523",
            delta="Retail Products"
        )

    with c2:
        st.metric(
            label="🤖 Model",
            value="Random Forest",
            delta="100 Trees"
        )

    with c3:
        st.metric(
            label="📈 R² Score",
            value="0.57",
            delta="Model Accuracy"
        )

    with c4:
        st.metric(
            label="⚡ Features",
            value="10",
            delta="Input Variables"
        )


# ===========================
# SECTION TITLE
# ===========================

def section(title):

    st.markdown(f"""
    <h2 style="
        color:white;
        margin-top:30px;
        margin-bottom:20px;
        font-weight:700;
    ">
    {title}
    </h2>
    """, unsafe_allow_html=True)


# ===========================
# INPUT CARD
# ===========================

def input_card(title):

    st.markdown(f"""
    <div style="
        background:rgba(255,255,255,.05);
        padding:15px;
        border-radius:15px;
        border:1px solid rgba(255,255,255,.08);
        margin-bottom:15px;
    ">
        <h3>{title}</h3>
    </div>
    """, unsafe_allow_html=True)


# ===========================
# FOOTER
# ===========================

def footer():

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.write("### 📦 DemandIQ AI")
        st.caption("Retail Demand Forecasting Platform")

    with c2:
        st.write("### 🤖 Model")
        st.caption("Random Forest Regressor")

    with c3:
        st.write("### 👨‍💻 Developer")
        st.caption("Manas J")

    st.markdown(
        "<center style='color:gray;'>© 2026 DemandIQ AI • Built with Streamlit</center>",
        unsafe_allow_html=True
    )