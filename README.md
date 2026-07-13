# Nassau Candy Factory Reallocation & Shipping Optimization

## Project Overview

This project develops a data-driven recommendation system for identifying factory reallocation opportunities and improving shipping efficiency for Nassau Candy Distributor.

The system analyses product, factory, shipping, lead-time, distance, and gross profit information to generate factory reassignment recommendations.

## Project Objectives

- Analyse factory and shipping performance
- Identify factory reallocation opportunities
- Estimate lead-time reduction
- Evaluate logistics impact
- Assess recommendation risk
- Support management decision-making

## Key Results

- Average Lead Time Reduction: 5.15%
- Profit Stability Score: 99.35
- Scenario Confidence Score: 88.93%
- Recommendation Coverage: 80%

## Recommendation Categories

- RELOCATE
- REVIEW
- KEEP CURRENT

## Dashboard Features

- Executive Summary
- Operational Performance Overview
- Product Selection
- Region and Ship Mode Filters
- Factory Reallocation Recommendations
- Risk and Impact Analysis
- Factory Performance Charts
- Recommendation Distribution
- Risk Level Distribution
- Top 10 Factory Reallocation Opportunities
- Executive Decision Summary

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Joblib

## Project Files

- `app.py` - Streamlit dashboard
- `nassau_processed_data.csv` - Processed dataset
- `factory_reallocation_recommendations.csv` - Recommendation results
- `requirements.txt` - Python dependencies

## How to Run the Project

1. Clone the repository.

2. Install required libraries:

pip install -r requirements.txt

3. Run the Streamlit application:

streamlit run app.py

4. Open the local Streamlit URL in your browser.

## Deployment

The interactive dashboard is deployed using Streamlit Community Cloud.

## Conclusion

The project provides a decision-support framework for factory reallocation and shipping optimization. It identifies potential reassignment opportunities while considering shipping efficiency, logistics impact, profit stability, and recommendation risk.

Recommendations should be validated against real-world factory capacity, production costs, inventory availability, and transportation constraints before implementation.
