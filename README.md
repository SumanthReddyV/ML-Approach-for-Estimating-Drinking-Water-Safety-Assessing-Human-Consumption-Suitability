# ML-Approach-for-Estimating-Drinking-Water-Safety-Assessing-Human-Consumption-Suitability

## Overview
This project leverages Machine Learning (ML) techniques to estimate the safety of drinking water and assess its suitability for human consumption. By analyzing key water quality metrics, the application predicts whether water is suitable or not for drinking.

## Key Features
- **User-Friendly Interface**: A web-based application built using Dash for easy interaction.
- **Input Parameters**: Users can input water quality metrics such as pH, Hardness, Total Dissolved Solids (TDS), Chloramines, Sulfate, Conductivity, Organic Carbon, Trihalomethanes, and Turbidity.
- **Real-Time Predictions**: The app provides instant predictions on water safety based on the input parameters.
- **Machine Learning Model**: A pre-trained Support Vector Classifier (SVC) model is used for predictions, with data preprocessing handled by a Standard Scaler.

## Water Quality Metrics
The following metrics are used to assess water safety:
- **pH**: Measure of acidity or alkalinity (6.5-8.5 is considered potable).
- **Hardness**: Indicates the concentration of calcium and magnesium ions (60-120 mg/L as CaCO3 is ideal).
- **Total Dissolved Solids (TDS)**: Should be below 500 mg/L.
- **Chloramines**: Disinfectant levels, typically <4 mg/L.
- **Sulfate**: Should not exceed 250 mg/L to avoid laxative effects.
- **Conductivity**: Should be below 800 μS/cm.
- **Organic Carbon**: Should be minimal, below 2.0 mg/L.
- **Trihalomethanes**: Should be within regulatory limits, usually <80 μg/L.
- **Turbidity**: Should be low, below 1 NTU.

## How It Works
1. **Input**: Users provide the values for the above metrics through the web interface.
2. **Preprocessing**: The input data is scaled using a Standard Scaler.
3. **Prediction**: The pre-trained SVC model predicts whether the water is suitable for drinking.
4. **Output**: The app displays the prediction as either "Suitable" or "Not Suitable."

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/SumanthReddyV/ML-Approach-for-Estimating-Drinking-Water-Safety-Assessing-Human-Consumption-Suitability.git
   ```
2. Navigate to the project directory:
   ```bash
   cd ML-Approach-for-Estimating-Drinking-Water-Safety-Assessing-Human-Consumption-Suitability
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python app.py
   ```

## Files in the Repository
- **app.py**: The main application file for the Dash web app.
- **scaler.sav**: Pre-trained Standard Scaler for data preprocessing.
- **SVCwq.pkl**: Pre-trained Support Vector Classifier model for predictions.
- **POTABLE WATER RANGE.txt**: Reference file containing the acceptable ranges for water quality metrics.
- **README.md**: Documentation for the project.

## Usage
1. Open the application in your browser (default: `http://127.0.0.1:8050`).
2. Enter the values for the water quality metrics in the input fields.
3. Click the "Predict" button to get the prediction.
4. The result will indicate whether the water is "Suitable" or "Not Suitable" for drinking.

## Future Enhancements
- Add support for additional water quality metrics.
- Integrate a database for storing historical predictions.
- Deploy the application to a cloud platform for wider accessibility.

