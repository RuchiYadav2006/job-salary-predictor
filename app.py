"""
app.py

Streamlit web app: loads model.pkl, takes job details as input,
predicts salary in LPA, shows the estimate with a ± MAE range.

Run with:
    streamlit run app.py
"""

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Job Salary Predictor (India)", page_icon="💼")

# TODO (Day 4): These lists must exactly match the categories the model was
# trained on (see data/generate_sample_data.py). If they drift out of sync,
# OneHotEncoder(handle_unknown="ignore") won't crash, but predictions for a
# typo'd or out-of-vocab option will be silently degraded. Consider importing
# these from a shared constants module instead of duplicating the lists here.
JOB_TITLES = [
    "QA Engineer", "Data Analyst", "ML Engineer", "Frontend Dev",
    "Data Engineer", "Full Stack Dev", "Data Scientist", "Software Engineer",
    "Business Analyst", "Backend Dev", "DevOps Engineer", "Product Manager",
]
LOCATIONS = [
    "Hyderabad", "Bangalore", "Lucknow", "Mumbai",
    "Delhi NCR", "Pune", "Chennai", "Remote",
]
COMPANY_SIZES = ["Startup (1-50)", "Mid-size (51-500)", "Large (500-5000)", "Enterprise (5000+)"]


@st.cache_resource
def load_model():
    """
    TODO (Day 4): joblib.load("model.pkl") and return the dict
    ({"pipeline": ..., "model_name": ..., "feature_columns": ..., "metrics": ...}).
    @st.cache_resource means this only runs once per server session, not on
    every interaction — important since model.pkl load isn't free.
    """
    raise NotImplementedError("Fill this in on Day 4")


def main():
    model_data = load_model()
    pipeline = model_data["pipeline"]
    model_name = model_data["model_name"]
    metrics = model_data["metrics"]

    st.title("💼 Job Salary Predictor")
    st.caption("Estimate expected salary (LPA) for Indian tech job postings.")

    # Sidebar: show which model is active and its test-set metrics
    with st.sidebar:
        st.subheader("Model Info")
        st.write(f"**Active model:** {model_name}")
        # TODO (Day 4): display metrics dict nicely, e.g.
        # st.write(f"MAE: {metrics['MAE']:.2f} LPA")
        # st.write(f"RMSE: {metrics['RMSE']:.2f} LPA")
        # st.write(f"R²: {metrics['R2']:.3f}")

    # TODO (Day 4): Build input widgets:
    #   job_title = st.selectbox("Job Title", JOB_TITLES)
    #   location = st.selectbox("Location", LOCATIONS)
    #   company_size = st.selectbox("Company Size", COMPANY_SIZES)
    #   experience_years = st.slider("Years of Experience", 0.0, 20.0, 2.0, step=0.5)
    #   required_skills = st.text_input("Required Skills (comma-separated)",
    #                                     placeholder="Python, SQL, AWS")

    # TODO (Day 4): On a button click (st.button("Predict Salary")):
    #   1. Build a single-row DataFrame matching feature_columns exactly:
    #      input_df = pd.DataFrame([{
    #          "experience_years": experience_years,
    #          "job_title": job_title,
    #          "location": location,
    #          "company_size": company_size,
    #          "required_skills": required_skills,
    #      }])
    #   2. prediction = pipeline.predict(input_df)[0]
    #   3. Clip at 0: prediction = max(prediction, 0) — tree models can
    #      predict slightly negative values for unusual junior-level combos.
    #   4. Display: st.metric or st.success showing
    #      f"Estimated salary: {prediction:.1f} LPA (± {metrics['MAE']:.1f} LPA)"

    pass


if __name__ == "__main__":
    main()
