from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from keras.models import load_model
import joblib
import numpy as np

# initialize API
app = FastAPI(
    title='Diabetes Prediction API',
    description='Deep Learning model to classify diabetes',
    version='1.0'
)

# Load model and scaler
try:
    model = load_model('final_production_diabetes_model.keras')
    scaler = joblib.load('diabetes_scaler.joblib')

    print('Model and scaler load successfully')

except Exception as e:
    raise RuntimeError(f'Failed to load model and scaler : {str(e)}')

# pydantic schemas
class DiabetesPrediction(BaseModel):
    Pregnancies: int = Field(
        default=1,
        ge=0,
        le=20,
        description='Number of Times Pregnant',
        examples=[2]
    )
    Glucose: int = Field(
        default=100,
        ge=40,
        le=500,
        description="Plasma glucose concentration (mg/dL)",
        examples=[120],
    )
    BloodPressure: int = Field(
        default=120,
        ge=40,
        le=250,
        description='blood pressure (mm Hg)',
        examples=[110]
    )
    SkinThickness: int = Field(
        default=20,
        ge=5,
        le=100,
        description='Triceps skin fold thickness (mm)',
        examples=[25]
    )
    Insulin: int = Field(
        default=80,
        ge=2,
        le=850,
        description='2-Hour serum insulin (mu U/ml)',
        examples=[10]
    )
    BMI: float = Field(
        default=24.0,
        ge=10.0,
        le=80.0,
        description='Body Mass Index',
        examples=[25.0]
    )
    DiabetesPedigreeFunction:float = Field(
        default=0.5,
        ge=0.05,
        le=3.0,
        description='Diabetes pedigree function',
        examples=[1.0]
    )
    Age : int = Field(
        default=25,
        ge=20,
        le=120,
        description='Age (years)',
        examples=[30]
    )

# prediction endpoint
@app.post('/predict')
def predict_diabetes(data:DiabetesPrediction):
    try:
        input_features = np.array([[
            data.Pregnancies,
            data.Glucose,
            data.BloodPressure,
            data.SkinThickness,
            data.Insulin,
            data.BMI,
            data.DiabetesPedigreeFunction,
            data.Age
        ]])

        # scaling
        scaled_features = scaler.transform(input_features)

        # getting probability
        prediction_prob = model.predict(scaled_features)[0][0]

        # apply custom threshold for getting high recall
        if prediction_prob > 0.3:
            result = 'Diabetic'
            risk_level = 'High'

        else:
            result = 'healthy'
            risk_level='Low'

        # send json response to frontend
        return JSONResponse(
            status_code=200,
            content={
                "prediction": result,
                "risk_level": risk_level,
                "probability": round(float(prediction_prob),4),
                "threshold_used": 0.3,
                "message": "This Prediction made from AI, Please consult from doctor"
                        
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=200, detail=str(e))


# Root endpoint check karne ke liye API zinda hai ya nahi
@app.get("/ping")
def read_root():
    return {"message": "Ok"}