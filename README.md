# MedConnect

AI-Powered Health Prediction Application using Flask.

## Structure

- `app.py`: Main Flask application entry point.
- `ml_app/`: Contains machine learning models, templates, and static files.
  - `heartattack_model.pkl`: Model for heart disease prediction.
  - `obesity_model.pkl`: Model for obesity risk assessment.
  - `templates/`: HTML templates.
  - `statics/`: CSS, JS, and images.

## Setup & Run

1.  Ensure you have Python installed.
2.  Install dependencies:
    ```bash
    pip install flask pandas numpy joblib scikit-learn
    ```
3.  Run the application:
    ```bash
    python app.py
    ```
4.  Open your browser at `http://localhost:5000`.

## Features
- Heart Disease Risk Assessment
- Obesity Risk Assessment
