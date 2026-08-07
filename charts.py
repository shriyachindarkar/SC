import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


# ==========================================
# FEATURE IMPORTANCE
# ==========================================

def feature_chart(model, columns):

    importance = model.feature_importances_

    df = pd.DataFrame({
        "Feature": columns,
        "Importance": importance
    })

    df = df.sort_values(
        by="Importance",
        ascending=True
    )

    fig = px.bar(

        df,

        x="Importance",

        y="Feature",

        orientation="h",

        text="Importance",

        color="Importance",

        color_continuous_scale="Blues"

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#0B1220",

        plot_bgcolor="#0B1220",

        font_color="white",

        height=500,

        title="🔥 Feature Importance",

        title_x=.5,

        coloraxis_showscale=False

    )

    st.plotly_chart(fig, use_container_width=True)


# ==========================================
# FEATURE IMPORTANCE (MODEL-AGNOSTIC)
# ==========================================

def feature_importance_or_coefficients(model, columns):
    """
    Renders feature importances for tree-based models, coefficient
    magnitudes for linear models, or an info message if neither is
    available for the selected algorithm.
    """

    if hasattr(model, "feature_importances_"):
        feature_chart(model, columns)
        return

    if hasattr(model, "coef_"):
        import numpy as np

        coefs = np.ravel(model.coef_)

        df = pd.DataFrame({
            "Feature": columns,
            "Importance": abs(coefs)
        }).sort_values(by="Importance", ascending=True)

        fig = px.bar(
            df,
            x="Importance",
            y="Feature",
            orientation="h",
            text="Importance",
            color="Importance",
            color_continuous_scale="Blues",
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B1220",
            plot_bgcolor="#0B1220",
            font_color="white",
            height=500,
            title="🔥 Coefficient Magnitude",
            title_x=.5,
            coloraxis_showscale=False,
        )

        st.plotly_chart(fig, use_container_width=True)
        return

    st.info("Feature importance isn't available for this model.")


# ==========================================
# DEMAND GAUGE
# ==========================================

def gauge(prediction):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=prediction,

            title={"text":"Demand Score"},

            number={"prefix":"₹"},

            gauge={

                "axis":{"range":[0,5000]},

                "bar":{"color":"#4F46E5"},

                "steps":[

                    {"range":[0,1500],"color":"#EF4444"},

                    {"range":[1500,3000],"color":"#FACC15"},

                    {"range":[3000,5000],"color":"#22C55E"}

                ]

            }

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#0B1220",

        font_color="white",

        height=450

    )

    st.plotly_chart(fig,use_container_width=True)


# ==========================================
# SALES COMPARISON
# ==========================================

def comparison_chart(prediction):

    avg = 2181

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=["Average","Prediction"],

            y=[avg,prediction],

            marker_color=["#3B82F6","#8B5CF6"]

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#0B1220",

        plot_bgcolor="#0B1220",

        font_color="white",

        height=400,

        title="Sales Comparison",

        title_x=.5

    )

    st.plotly_chart(fig,use_container_width=True)


# ==========================================
# DONUT CHART
# ==========================================

def demand_pie(level):

    values=[1,1,1]

    colors=["#EF4444","#FACC15","#22C55E"]

    labels=["Low","Medium","High"]

    explode=[0,0,0]

    if level=="Low":
        explode=[0.15,0,0]

    elif level=="Medium":
        explode=[0,0.15,0]

    else:
        explode=[0,0,0.15]

    fig=go.Figure(

        go.Pie(

            labels=labels,

            values=values,

            hole=.65,

            pull=explode,

            marker=dict(colors=colors)

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#0B1220",

        font_color="white",

        title="Demand Category",

        title_x=.5,

        height=420

    )

    st.plotly_chart(fig,use_container_width=True)


# ==========================================
# MODEL COMPARISON BAR CHART
# ==========================================

def model_metric_chart(df, metric_col, title, lower_is_better=True, value_format=None):
    """
    Horizontal bar chart comparing one metric across all trained models.
    The best-performing model's bar is highlighted in green.
    """

    ordered = df.sort_values(
        by=metric_col,
        ascending=lower_is_better
    )

    best_value = ordered[metric_col].iloc[0]

    colors = [
        "#22C55E" if v == best_value else "#4F46E5"
        for v in ordered[metric_col]
    ]

    text_values = ordered[metric_col]
    if value_format:
        text_values = text_values.map(lambda v: value_format.format(v))

    fig = px.bar(
        ordered,
        x=metric_col,
        y="Model",
        orientation="h",
        text=text_values,
    )

    fig.update_traces(marker_color=colors)

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1220",
        plot_bgcolor="#0B1220",
        font_color="white",
        height=380,
        title=title,
        title_x=.5,
        showlegend=False,
        yaxis={"categoryorder": "total ascending"},
    )

    st.plotly_chart(fig, use_container_width=True)