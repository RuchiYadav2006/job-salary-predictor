# Job Salary Predictor (India)

> 🚧 Placeholder README — to be written properly on Day 5, once the project
> is actually built and we know real metrics, screenshots, and accurate
> claims to put here. A README written before the code exists tends to
> overpromise. For now this just documents intent.

## What this will be

An ML pipeline that predicts expected salary (in Lakhs Per Annum) for Indian
tech job postings, based on job title, location, years of experience,
company size, and required skills (free text via TF-IDF).

## Planned structure

```
job-salary-predictor/
├── data/
│   ├── generate_sample_data.py
│   └── jobs.csv
├── scraper/
│   └── naukri_scraper.py
├── src/
│   ├── cleaning.py
│   └── train_model.py
├── app.py
├── model.pkl
├── model_comparison.csv
└── requirements.txt
```

## Day 5 TODO for this README

- [ ] Replace this placeholder with a real project description
- [ ] Add actual model comparison results table (from model_comparison.csv)
- [ ] Add a screenshot of the running Streamlit app
- [ ] Add setup instructions (clone, venv, pip install, streamlit run)
- [ ] Note the synthetic-data caveat honestly (don't oversell it as real Naukri data)
- [ ] Link to this repo from resume / portfolio
