import streamlit as st
import joblib
import numpy as np
import pandas as pd


# ============================================================
# LOAD MODEL
# ============================================================

try:
    model = joblib.load("model.joblib")
except FileNotFoundError:
    st.error("❌ model.joblib file not found.")
    st.stop()
except Exception as e:
    st.error(f"❌ Error loading model: {e}")
    st.stop()


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Package Delivery Prediction",
    page_icon="📦",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    /* Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #eef2ff,
            #f8fafc
        );
    }

    /* Main container */
    .block-container {
        max-width: 1200px;
        padding-top: 30px;
    }

    /* Header */
    .hero {
        background: linear-gradient(
            135deg,
            #4f46e5,
            #7c3aed
        );
        padding: 40px;
        border-radius: 25px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 15px 35px rgba(79, 70, 229, 0.25);
    }

    .hero-title {
        font-size: 42px;
        font-weight: 800;
    }

    .hero-text {
        font-size: 18px;
        margin-top: 10px;
        opacity: 0.9;
    }

    /* Cards */
    .card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(15, 23, 42, 0.08);
        border: 1px solid #e5e7eb;
    }

    /* Prediction */
    .prediction {
        background: linear-gradient(
            135deg,
            #059669,
            #10b981
        );
        color: white;
        padding: 35px;
        border-radius: 22px;
        text-align: center;
        margin-top: 25px;
        box-shadow: 0 12px 30px rgba(16, 185, 129, 0.25);
    }

    .prediction-label {
        font-size: 18px;
    }

    .prediction-number {
        font-size: 55px;
        font-weight: 800;
        margin: 10px;
    }

    .prediction-text {
        font-size: 15px;
        opacity: 0.9;
    }

    /* Section */
    .section {
        font-size: 27px;
        font-weight: 750;
        color: #172554;
        margin-top: 30px;
        margin-bottom: 15px;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        padding: 35px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# HERO
# ============================================================

st.markdown("""
<div class="hero">

    <div class="hero-title">
        📦 Package Delivery Prediction
    </div>

    <div class="hero-text">
        Machine Learning Prediction Dashboard
    </div>

</div>
""", unsafe_allow_html=True)


# ============================================================
# DASHBOARD METRICS
# ============================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🤖 Model",
        "Ready",
        "✓"
    )

with col2:
    st.metric(
        "📥 Input",
        "CGPA",
        "0 - 10"
    )

with col3:
    st.metric(
        "⚡ Prediction",
        "Instant"
    )

with col4:
    st.metric(
        "🟢 Status",
        "Online"
    )


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown(
    '<div class="section">🎯 Enter Student Information</div>',
    unsafe_allow_html=True
)

input_col, info_col = st.columns([1, 1])


# ============================================================
# INPUT CARD
# ============================================================

with input_col:

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.subheader("🎓 CGPA Input")

    cgpa = st.number_input(
        "Enter CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.0,
        step=0.1
    )

    # Progress
    st.progress(
        int(cgpa * 10)
    )

    st.write(
        f"**Your CGPA:** {cgpa:.1f} / 10.0"
    )

    # Performance
    if cgpa >= 8.5:

        st.success(
            "🌟 Excellent Performance"
        )

    elif cgpa >= 7:

        st.info(
            "👍 Very Good Performance"
        )

    elif cgpa >= 5:

        st.warning(
            "🙂 Average Performance"
        )

    else:

        st.error(
            "⚠️ Needs Improvement"
        )

    st.write("")

    predict = st.button(
        "🚀 Predict Delivery Time",
        use_container_width=True
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# INFORMATION CARD
# ============================================================

with info_col:

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.subheader("📋 About the Application")

    st.write(
        "This application uses your trained "
        "`model.joblib` machine learning model."
    )

    st.write(
        "The CGPA value is converted into a NumPy "
        "array and passed to the model."
    )

    st.write(
        "Pandas is used to organize the prediction "
        "data and Streamlit creates the dashboard."
    )

    st.markdown("### 🛠️ Technologies")

    st.write("🔢 NumPy")
    st.write("🐼 Pandas")
    st.write("💾 Joblib")
    st.write("🎈 Streamlit")

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# PREDICTION
# ============================================================

if predict:

    try:

        # ----------------------------------------------------
        # CREATE INPUT ARRAY
        # ----------------------------------------------------

        input_data = np.array(
            [[cgpa]],
            dtype=float
        )


        # ----------------------------------------------------
        # MODEL PREDICTION
        # ----------------------------------------------------

        prediction = model.predict(
            input_data
        )


        # ----------------------------------------------------
        # SAFELY HANDLE NUMPY OUTPUT
        # ----------------------------------------------------

        prediction = np.asarray(
            prediction
        ).flatten()


        if prediction.size == 0:

            st.error(
                "❌ The model returned an empty prediction."
            )

            st.stop()


        result = float(
            prediction[0]
        )


        # ====================================================
        # RESULT
        # ====================================================

        st.markdown(
            '<div class="section">🎉 Prediction Result</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="prediction">

                <div class="prediction-label">
                    Predicted Delivery Time
                </div>

                <div class="prediction-number">
                    {result:.2f}
                </div>

                <div class="prediction-text">
                    Based on CGPA: {cgpa:.1f}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


        # ====================================================
        # RESULT METRICS
        # ====================================================

        st.write("")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "🎓 CGPA",
                f"{cgpa:.1f}"
            )

        with c2:
            st.metric(
                "📦 Prediction",
                f"{result:.2f}"
            )

        with c3:
            st.metric(
                "✅ Result",
                "Success"
            )


        # ====================================================
        # CREATE CHART
        # ====================================================

        st.markdown(
            '<div class="section">📈 Prediction Analysis</div>',
            unsafe_allow_html=True
        )


        # Generate CGPA values
        cgpa_values = np.linspace(
            0,
            10,
            50
        )


        # Reshape for model
        chart_input = cgpa_values.reshape(
            -1,
            1
        )


        # Get predictions
        chart_predictions = model.predict(
            chart_input
        )


        # Convert to 1D NumPy array
        chart_predictions = np.asarray(
            chart_predictions
        ).flatten()


        # Check result
        if len(chart_predictions) != len(cgpa_values):

            st.warning(
                "⚠️ The model returned an unexpected "
                "number of predictions."
            )

        else:

            # ------------------------------------------------
            # PANDAS DATAFRAME
            # ------------------------------------------------

            chart_data = pd.DataFrame({
                "CGPA": cgpa_values,
                "Predicted Delivery Time": chart_predictions
            })


            # ------------------------------------------------
            # LINE CHART
            # ------------------------------------------------

            st.line_chart(
                chart_data,
                x="CGPA",
                y="Predicted Delivery Time",
                height=450
            )


            # ------------------------------------------------
            # CURRENT VALUE
            # ------------------------------------------------

            st.info(
                f"""
                📍 **Your prediction:**  
                CGPA = **{cgpa:.1f}**  
                Predicted value = **{result:.2f}**
                """
            )


            # =================================================
            # DATA TABLE
            # =================================================

            st.markdown(
                '<div class="section">📊 Prediction Data</div>',
                unsafe_allow_html=True
            )

            with st.expander(
                "🔍 View Chart Data"
            ):

                st.dataframe(
                    chart_data.round(2),
                    use_container_width=True,
                    hide_index=True
                )


    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as e:

        st.error(
            f"❌ An error occurred during prediction: {e}"
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">

    📦 <b>Package Delivery Prediction</b>
    <br><br>

    Built with ❤️ using
    NumPy • Pandas • Joblib • Streamlit

</div>
""", unsafe_allow_html=True)