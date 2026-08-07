
import streamlit as st
import joblib
import os
from streamlit_option_menu import option_menu

# ============================================
# Internal Modules
# ============================================

from styles import load_css

from utils import (
    predict,
    demand_level
)

from insights import generate_insights

from charts import (
    gauge,
    demand_pie,
    feature_chart,
    comparison_chart,
    feature_importance_or_coefficients
)

import model_loader
from predictor import predict_with

# Components
from components.hero import hero, page_header, top_accent_bar, NAV_PAGES
from components.cards import cards
from components.prediction import prediction_dashboard
from components.footer import footer
from components.comparison import (
    model_comparison_page,
    comparison_unavailable_notice
)
from components.analytics import analytics_page


# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="DemandIQ AI",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(load_css(), unsafe_allow_html=True)
top_accent_bar()


# ============================================
# LOAD MODEL
# ============================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "product_demand_model.pkl"
)

ENCODER_PATH = os.path.join(
    BASE_DIR,
    "models",
    "encoders.pkl"
)

model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)


# ============================================
# LOAD ALL TRAINED MODELS (for comparison + selection)
# ============================================

available_models = model_loader.load_all_models()

if not available_models:
    # Guarantees the app still works even if model_loader can't find
    # anything -- falls back to the original Random Forest model.
    available_models = {"Random Forest": model}

comparison_results = model_loader.load_comparison_results()

best_model_label = model_loader.get_best_model_label(available_models)


# ============================================
# SESSION STATE
# ============================================

if "prediction_done" not in st.session_state:
    st.session_state.prediction_done = False

if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "level" not in st.session_state:
    st.session_state.level = None

if "selected_model_label" not in st.session_state:
    st.session_state.selected_model_label = best_model_label or "Random Forest"

if "predict_time_ms" not in st.session_state:
    st.session_state.predict_time_ms = None

if "nav" not in st.session_state:
    st.session_state.nav = "Prediction"


# ============================================
# SIDEBAR
# ============================================

with st.sidebar:

    st.markdown(
        """
<div class="sidebar-brand">
<div class="sidebar-brand-mark">📦</div>
<div>
<div class="sidebar-brand-name">DemandIQ AI</div>
<div class="sidebar-brand-tag">Retail Demand Forecasting</div>
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()

    selected = option_menu(

        menu_title=None,

        options=NAV_PAGES,

        icons=[
            "graph-up-arrow",
            "bar-chart-line",
            "trophy",
            "info-circle"
        ],

        # Driven by session_state so buttons elsewhere in the app
        # (e.g. the hero's "Compare Models" CTA) can switch tabs too.
        manual_select=NAV_PAGES.index(st.session_state.nav),

        styles={
            "container": {
                "padding": "0",
                "background-color": "transparent",
            },
            "icon": {"color": "#9CA3AF", "font-size": "16px"},
            "nav-link": {
                "font-size": "15px",
                "font-weight": "500",
                "color": "#D1D5DB",
                "border-radius": "14px",
                "margin": "2px 0",
                "padding": "10px 14px",
                "--hover-color": "rgba(255,255,255,.06)",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #3B82F6, #6366F1)",
                "color": "white",
                "font-weight": "600",
                "box-shadow": "0 6px 18px rgba(59,130,246,.35)",
            },
        },
    )

    st.session_state.nav = selected

    st.divider()

    model_labels = list(available_models.keys())

    if st.session_state.selected_model_label not in model_labels:
        st.session_state.selected_model_label = model_labels[0]

    st.selectbox(
        "Prediction Model",
        options=model_labels,
        key="selected_model_label",
        help="Choose which trained algorithm generates the prediction.",
    )

    if best_model_label and st.session_state.selected_model_label == best_model_label:
        st.caption(f"🏆 {best_model_label} is the best performing model")

    active_model = available_models[st.session_state.selected_model_label]

    st.metric(
        "Model",
        st.session_state.selected_model_label
    )

    st.metric(
        "Dataset",
        "8,523"
    )

    st.metric(
        "Features",
        "10"
    )

    st.metric(
        "Task",
        "Regression"
    )


# ============================================
# HERO / PAGE HEADER
# ============================================

PAGE_HEADERS = {
    "Analytics": (
        "📊", "Analytics",
        "Explore the BigMart retail dataset behind every prediction."
    ),
    "Model Comparison": (
        "🏆", "Model Comparison",
        "See how every trained algorithm stacks up on the same test split."
    ),
    "About": (
        "ℹ️", "About",
        "How DemandIQ AI works, and what powers it under the hood."
    ),
}

if selected == "Prediction":
    hero()
else:
    icon, title, subtitle = PAGE_HEADERS[selected]
    page_header(title, subtitle, icon=icon)

active_model_r2 = None

if comparison_results is not None and not comparison_results.empty:
    match = comparison_results[
        comparison_results["Model"] == st.session_state.selected_model_label
    ]
    if not match.empty:
        active_model_r2 = float(match.iloc[0]["R2_Score"])

# Only show the generic model KPI cards on pages where they add
# context (Prediction / Model Comparison). Analytics and About have
# their own, more relevant content directly below.
if selected in ("Prediction", "Model Comparison"):
    cards(
        model_label=st.session_state.selected_model_label,
        accuracy=active_model_r2
    )

    st.write("")


# ============================================
# ABOUT PAGE
# ============================================

if selected == "About":

    st.markdown("""
<div style="text-align:center;max-width:720px;margin:0 auto 10px auto;">
<h2 style="font-size:32px;font-weight:800;margin-bottom:10px;">
AI-Powered Retail Demand Forecasting
</h2>
<p style="color:#9CA3AF;font-size:16px;line-height:1.7;">
DemandIQ AI predicts future product sales using Machine Learning,
helping retailers reduce stockouts, cut excess inventory, and plan
with confidence.
</p>
</div>
""", unsafe_allow_html=True)

    st.write("")

    # ========================================
    # TECH STACK
    # ========================================

    with st.container(border=True):

        st.markdown('<div class="section-label">🛠️&nbsp; Technology Stack</div>', unsafe_allow_html=True)

        st.markdown("""
<div class="pill-row">
<span class="pill">Python</span>
<span class="pill">Streamlit</span>
<span class="pill">Scikit-Learn</span>
<span class="pill">XGBoost</span>
<span class="pill">LightGBM</span>
<span class="pill">CatBoost</span>
<span class="pill">Plotly</span>
<span class="pill">Pandas</span>
<span class="pill">Joblib</span>
</div>
""", unsafe_allow_html=True)

    st.write("")

    # ========================================
    # MODELS + DATASET
    # ========================================

    model_col, data_col = st.columns(2)

    with model_col:
        with st.container(border=True):
            st.markdown('<div class="section-label">🧠&nbsp; Machine Learning Models</div>', unsafe_allow_html=True)
            st.markdown("""
<div class="pill-row">
<span class="pill">Random Forest</span>
<span class="pill">XGBoost</span>
<span class="pill">LightGBM</span>
<span class="pill">CatBoost</span>
<span class="pill">Gradient Boosting</span>
<span class="pill">Extra Trees</span>
<span class="pill">Decision Tree</span>
<span class="pill">Linear Regression</span>
</div>
<p style="color:#9CA3AF;font-size:14px;margin-top:16px;">
Selectable from the sidebar, with a dedicated Model Comparison page
to evaluate every algorithm side by side.
</p>
""", unsafe_allow_html=True)

    with data_col:
        with st.container(border=True):
            st.markdown('<div class="section-label">📁&nbsp; Dataset</div>', unsafe_allow_html=True)
            st.markdown("""
<p style="font-size:15px;color:#E5E7EB;margin-bottom:14px;">
<b>BigMart Sales Dataset</b> &middot; 8,523 product-outlet records
</p>
<div class="pill-row">
<span class="pill">Item Weight</span>
<span class="pill">Fat Content</span>
<span class="pill">Item Visibility</span>
<span class="pill">Item Type</span>
<span class="pill">Item MRP</span>
<span class="pill">Outlet ID</span>
<span class="pill">Outlet Year</span>
<span class="pill">Outlet Size</span>
<span class="pill">Outlet Location</span>
<span class="pill">Outlet Type</span>
</div>
""", unsafe_allow_html=True)

    st.write("")

    # ========================================
    # DEVELOPERS
    # ========================================

    with st.container(border=True):

        st.markdown('<div class="section-label">👨‍💻&nbsp; Developed By</div>', unsafe_allow_html=True)

        dev1, dev2 = st.columns(2)

        with dev1:
            st.markdown("""
<div class="dev-card">
<div class="dev-avatar">SC</div>
<div class="dev-name">Shriya Chindarkar</div>
<div class="dev-role">Developer</div>
</div>
""", unsafe_allow_html=True)

        with dev2:
            st.markdown("""
<div class="dev-card">
<div class="dev-avatar">MJ</div>
<div class="dev-name">Manas Javiya</div>
<div class="dev-role">Developer</div>
</div>
""", unsafe_allow_html=True)

    footer()

    st.stop()


# ============================================
# ANALYTICS PAGE
# ============================================

if selected == "Analytics":

    analytics_page()

    footer()

    st.stop()


# ============================================
# MODEL COMPARISON PAGE
# ============================================

if selected == "Model Comparison":

    if comparison_results is not None and not comparison_results.empty:
        model_comparison_page(comparison_results)
    else:
        comparison_unavailable_notice()

    footer()

    st.stop()
    # ============================================
# PREDICTION PAGE
# ============================================

if selected == "Prediction":

    st.markdown('<div id="prediction-form"></div>', unsafe_allow_html=True)

    st.title("Product Demand Prediction")

    st.caption(
        "Enter product and store details to estimate future sales."
    )

    st.write("")

    # ========================================
    # PRODUCT INFORMATION
    # ========================================

    product_col, store_col = st.columns(2)

    with product_col:

        with st.container(border=True):

            st.subheader("Product Information")

            item_weight = st.number_input(
                "Item Weight (kg)",
                min_value=0.0,
                value=10.0,
                step=0.1,
                help="Weight of the product."
            )

            item_visibility = st.number_input(
                "Item Visibility",
                min_value=0.0,
                max_value=1.0,
                value=0.05,
                step=0.01,
                help="Shelf visibility of the product."
            )

            item_fat = st.selectbox(
                "Fat Content",
                encoders["Item_Fat_Content"].classes_
            )

            item_type = st.selectbox(
                "Product Category",
                encoders["Item_Type"].classes_
            )

            item_mrp = st.number_input(
                "Maximum Retail Price (₹)",
                min_value=0.0,
                value=150.0,
                step=10.0
            )

    # ========================================
    # STORE INFORMATION
    # ========================================

    with store_col:

        with st.container(border=True):

            st.subheader("Store Information")

            outlet_identifier = st.selectbox(
                "Outlet Identifier",
                encoders["Outlet_Identifier"].classes_
            )

            outlet_year = st.number_input(
                "Establishment Year",
                min_value=1980,
                max_value=2035,
                value=2000
            )

            outlet_size = st.selectbox(
                "Outlet Size",
                encoders["Outlet_Size"].classes_
            )

            outlet_location = st.selectbox(
                "Outlet Location Type",
                encoders["Outlet_Location_Type"].classes_
            )

            outlet_type = st.selectbox(
                "Store Type",
                encoders["Outlet_Type"].classes_
            )

    st.write("")

    predict_button = st.button(
        "🔍 Analyze Product",
        use_container_width=True,
        type="primary"
    )
        # ========================================
    # PREDICTION
    # ========================================

    if predict_button:

        with st.spinner("Analyzing product using AI..."):

            features = {

                "Item_Weight": item_weight,

                "Item_Fat_Content":
                encoders["Item_Fat_Content"].transform(
                    [item_fat]
                )[0],

                "Item_Visibility": item_visibility,

                "Item_Type":
                encoders["Item_Type"].transform(
                    [item_type]
                )[0],

                "Item_MRP": item_mrp,

                "Outlet_Identifier":
                encoders["Outlet_Identifier"].transform(
                    [outlet_identifier]
                )[0],

                "Outlet_Establishment_Year": outlet_year,

                "Outlet_Size":
                encoders["Outlet_Size"].transform(
                    [outlet_size]
                )[0],

                "Outlet_Location_Type":
                encoders["Outlet_Location_Type"].transform(
                    [outlet_location]
                )[0],

                "Outlet_Type":
                encoders["Outlet_Type"].transform(
                    [outlet_type]
                )[0]

            }

            prediction, predict_time_ms = predict_with(active_model, features)

            level = demand_level(prediction)

            st.session_state.prediction = prediction
            st.session_state.level = level
            st.session_state.prediction_done = True
            st.session_state.predict_time_ms = predict_time_ms

        st.success(
            f"Prediction completed successfully using "
            f"{st.session_state.selected_model_label} "
            f"({predict_time_ms:.2f} ms)."
        )

        st.write("")
            # ============================================
    # EMPTY STATE (before first prediction)
    # ============================================

    if not st.session_state.prediction_done:

        st.write("")

        st.markdown(
            """
<div class="empty-state">
<div class="empty-state-icon">📦</div>
<div class="empty-state-title">No forecast yet</div>
<div class="empty-state-subtitle">
Fill in the product and store details above, then click
<b>Analyze Product</b> to generate an AI-powered sales forecast,
demand level, and inventory recommendation.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    # ============================================
    # RESULTS DASHBOARD
    # ============================================

    if st.session_state.prediction_done:

        prediction = st.session_state.prediction
        level = st.session_state.level

        st.divider()

        st.header("Prediction Dashboard")

        prediction_dashboard(
            prediction,
            level,
            model_label=st.session_state.selected_model_label
        )

        st.write("")

        # ========================================
        # VISUAL ANALYTICS
        # ========================================

        left_chart, right_chart = st.columns(2)

        with left_chart:

            with st.container(border=True):

                st.subheader("Predicted Sales")

                gauge(prediction)

        with right_chart:

            with st.container(border=True):

                st.subheader("Demand Distribution")

                demand_pie(level)

        st.write("")

        # ========================================
        # FEATURE IMPORTANCE
        # ========================================

        feature_col, compare_col = st.columns(2)

        with feature_col:

            with st.container(border=True):

                st.subheader("Feature Importance")

                feature_importance_or_coefficients(

                    active_model,

                    [

                        "Weight",

                        "Fat",

                        "Visibility",

                        "Type",

                        "MRP",

                        "Outlet",

                        "Year",

                        "Size",

                        "Location",

                        "Store Type"

                    ]

                )

        with compare_col:

            with st.container(border=True):

                st.subheader("Sales Comparison")

                comparison_chart(prediction)

        st.write("")
            # ============================================
    # AI COPILOT
    # ============================================

        st.header("DemandIQ Copilot")

        confidence = 92

        if level == "Medium":
            confidence = 84

        elif level == "Low":
            confidence = 71

        risk = "Low"

        if prediction < 1500:
            risk = "High"

        elif prediction < 3000:
            risk = "Medium"

        inventory = (
            "120 Units"
            if prediction >= 3000
            else "80 Units"
            if prediction >= 1500
            else "40 Units"
        )

        with st.container(border=True):

            st.subheader("AI Analysis")

            st.write(
                f"""
**Predicted Sales**

₹ {prediction:,.0f}

---

**Demand Level**

{level}

---

**Model Confidence**

{confidence}%

---

**Business Risk**

{risk}

---

**Recommended Inventory**

{inventory}

---

**Recommendation**

Maintain inventory according to the predicted demand.
Avoid overstocking while ensuring product availability.
                """
            )

        st.write("")

    # ============================================
    # AI INSIGHTS
    # ============================================

        st.header("AI Insights")

        insights = generate_insights(prediction)

        for insight in insights:

            st.success(insight)

        st.write("")

    # ============================================
    # SALES COMPARISON
    # ============================================

        st.header("Business Summary")

        avg_sales = 2181

        difference = prediction - avg_sales

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "Predicted Sales",
                f"₹ {prediction:,.0f}"
            )

        with c2:

            st.metric(
                "Average Sales",
                f"₹ {avg_sales:,.0f}"
            )

        with c3:

            st.metric(
                "Difference",
                f"₹ {difference:,.0f}"
            )

        st.write("")

        progress = min(prediction / 5000, 1.0)

        st.progress(progress)

        if prediction >= 3000:

            st.success(
                "Excellent demand expected. Increase inventory."
            )

        elif prediction >= 1500:

            st.warning(
                "Moderate demand expected. Maintain current inventory."
            )

        else:

            st.error(
                "Low demand expected. Avoid overstocking."
            )

        st.write("")
        