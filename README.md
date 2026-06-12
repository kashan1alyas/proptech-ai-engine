PropTech AI: Predictive Analytics Engine

An end-to-end machine learning system designed to forecast real estate rental yields and estimate annual maintenance costs. This project demonstrates a decoupled, full-stack AI architecture using a RESTful API and an interactive, data-driven web dashboard.

Business Value & Domain Integration

This predictive engine bridges the gap between machine learning and practical property management accounting. By forecasting maintenance reserves and predicting rental yields based on asset attributes, it provides actionable financial data that complements standard bookkeeping workflows in platforms like Buildium or Appfolio. 

This allows asset managers and financial teams to transition from reactive expense tracking to proactive financial planning, ensuring accurate ledger forecasting and optimized operational budgets.

System Architecture

This application is divided into three distinct layers:
1. Machine Learning Layer: Synthetic data generation and predictive modeling using `Scikit-learn` (Random Forest Regressors) to map asset age, size, and location to financial metrics.
2. Backend API Layer: High-performance REST API built with `FastAPI` and strict data validation using `Pydantic`.
3. Frontend UI Layer: Interactive user dashboard built with `Streamlit` and `Plotly`, communicating with the backend via HTTP requests to render dynamic financial charts.

Tech Stack
Language: Python 3.x
Machine Learning: Scikit-learn, Pandas, NumPy, Joblib
Backend: FastAPI, Uvicorn, Pydantic
Frontend: Streamlit, Requests, Plotly (for interactive visualizations)

How to Run Locally

To run this application, you must start both the backend server and the frontend dashboard simultaneously.

 Clone the Repository & Set Up
```bash
git clone [https://github.com/yourusername/proptech-ai-engine.git](https://github.com/yourusername/proptech-ai-engine.git)
cd proptech-ai-engine

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate  # On Mac/Linux use: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt