# Health Insurance Cost Predictor | Applied Machine Learning

Educational Streamlit application that demonstrates inference using age-segmented regression models and feature preprocessing.

## Architecture

User inputs → categorical encoding and risk-score preprocessing → feature scaling → model selection → predicted cost.

- Age 25 and below: linear regression model.
- Above 25: XGBoost model.

## Local setup

Install the pinned dependencies using `pip install -r requirements.txt`, then start the app with `streamlit run main.py`. The existing model/scaler artifacts are in `artifacts/`.

## Model limitations

This is an educational demonstration, not a real insurance quote or eligibility tool. Training data provenance, evaluation metrics and fairness have not been independently verified. Use synthetic inputs and never submit sensitive personal data to a demo. Test preprocessing and model selection before deployment.

## Original project walkthrough

# Health Insurance Cost Predictor

[https://healthcarepremium.streamlit.app](https://healthcarepremium.streamlit.app/)

## Overview
The Health Insurance Cost Predictor is a web-based application designed to predict health insurance premiums based on a variety of user input factors. The application is built using a public dataset and developed with a combination of Streamlit, Python, and machine learning models. This project focuses on predicting the health insurance cost based on several factors like age, gender, smoking status, region, and more.

The project utilizes two different machine learning models to provide the best prediction results based on the user's age category:
- **Linear Regression** for users **under 25 years of age**.
- **XGBoost** for users **above 25 years of age**.

The models were selected based on accuracy and performance, where Linear Regression performed well for younger individuals while XGBoost provided better accuracy for the older age group.

## Table of Contents
- [Overview](#overview)
- [Application Screenshot](#application-screenshot)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [How to Run](#how-to-run)
- [License](#license)

## Application Screenshot
![Screenshot 2024-11-25 205556](https://github.com/user-attachments/assets/c9cf6931-3f2b-4878-9d79-ba1de2efce47)

## Technologies Used
- **Python**: Backend programming language used to create the models and application logic.
- **Streamlit**: Python-based framework used to create the web interface for the application.
- **Scikit-Learn**: Utilized for the Linear Regression model and data preprocessing.
- **XGBoost**: Model chosen for users above 25 years for improved accuracy.

## Project Structure
```
HEALTHCARE_PREMIUM/
├── artifacts/
│   ├── model_rest.joblib          # Model for individuals above 25 years
│   ├── model_young.joblib         # Model for individuals under 25 years
│   ├── scaler_rest.joblib         # Scaler for individuals above 25 years
│   ├── scaler_young.joblib        # Scaler for individuals under 25 years
├── LICENSE
├── main.py                 # Main file for running the application
├── prediction_helper.py     # Helper functions for predictions
├── README.md
├── requirements.txt       # Python dependencies for the project
```

## How to Run
1. **Clone the Repository**:
   ```
   git clone https://github.com/yourusername/healthcare_premium.git
   cd healthcare_premium
   ```

2. **Install Dependencies**:
   Ensure you have Python installed, then use pip to install the dependencies.
   ```
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   Launch the Streamlit application with the following command:
   ```
   streamlit run main.py
   ```

4. **Access the Web Application**:
   Open your browser and navigate to `http://localhost:8501` to interact with the application.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.


