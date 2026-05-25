# Titanic Survival Prediction Project

## Project Overview
This project predicts whether a Titanic passenger survived or not using Machine Learning.

## Technologies Used
- Python
- Scikit-learn
- Streamlit
- Docker
- Jenkins

## Algorithm Used
- Random Forest Classifier

## Features Used
- Passenger Class
- Gender
- Age
- Fare

## Steps Performed
1. Data Cleaning
2. Feature Encoding
3. Model Training
4. Model Evaluation
5. Docker Containerization
6. Jenkins CI/CD

## How to Run

### Install Requirements
pip install -r requirements.txt

### Train Model
python train_model.py

### Run App
streamlit run app.py

### Docker Build
docker build -t titanic-project .

### Docker Run
docker run -p 8501:8501 titanic-project
