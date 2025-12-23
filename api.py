from fastapi import FastAPI
import pickle
import numpy as np

app = FastAPI()

model = pickle.load(open("gld_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

@app.post("/predict")
def predict(data: dict):

    features = np.array([[
        data["SPX"],
        data["USO"],
        data["SLV"],
        data["EUR_USD"],
        data["Year"],
        data["Month"],
        data["Day"]
    ]])

    features = scaler.transform(features)
    prediction = model.predict(features)

    return {
        "Predicted_Gold_Price": float(prediction[0])
    }
