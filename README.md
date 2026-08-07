# Forest Fire Prediction System Using Random Forest

## Project Overview

Forest Fire Prediction System Using Random Forest is a Machine Learning project that predicts the likelihood and severity of forest fires based on environmental conditions such as temperature, humidity, wind speed, rainfall, and drought index. This project helps environmental agencies and forest departments take preventive measures and reduce the damage caused by wildfires.

## Features

- Predicts forest fire occurrence
- Data preprocessing and cleaning
- Training and testing of Machine Learning model
- Environmental risk analysis
- Fast and accurate predictions
- Easy-to-understand Python implementation

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn

## Algorithm Used

### Random Forest Classifier

Random Forest Classifier is a supervised Machine Learning algorithm that combines multiple decision trees to improve prediction accuracy and reduce overfitting. It is highly effective for environmental prediction and classification tasks.

#### Why Random Forest?

- High prediction accuracy
- Handles large datasets efficiently
- Reduces overfitting
- Works well with environmental data
- Suitable for fire risk classification

#### Working Steps

1. Collect environmental and weather data.
2. Preprocess and clean the dataset.
3. Split data into training and testing sets.
4. Train multiple decision trees.
5. Combine predictions from all trees.
6. Predict whether a forest fire is likely to occur.
7. Evaluate model accuracy.

#### Input Features Used

- Temperature
- Humidity
- Wind Speed
- Rainfall
- Drought Index

#### Target Variable

- Fire_Status
  - Fire
  - No Fire

## Dataset Features

| Feature | Description |
|----------|-------------|
| Temperature | Temperature in °C |
| Humidity | Relative humidity (%) |
| Wind_Speed | Wind speed in km/h |
| Rainfall | Rainfall in mm |
| Drought_Index | Drought severity index |
| Fire_Status | Fire or No Fire |

## How to Run

### Step 1: Install Required Libraries

```bash
pip install pandas numpy matplotlib scikit-learn
```

### Step 2: Run the Project

```bash
python forest_fire_prediction.py
```

### Step 3: View Results

The program will:

- Train the model
- Predict forest fire occurrence
- Display model accuracy

## Output

The model predicts whether environmental conditions indicate a risk of forest fire or not.

## Conclusion

This project demonstrates how Machine Learning can help environmental agencies and forest departments predict forest fires in advance. Using Random Forest Classification improves prediction accuracy and supports early warning systems for wildfire prevention.

## Future Improvements

- Real-time weather data integration
- Satellite imagery analysis
- IoT-based forest monitoring
- Web dashboard for fire risk alerts

## Author

**MOHD ATIQ AHMED ANSARI**

Electronics & Telecommunication Engineering Student  
Machine Learning & Python Enthusiast
