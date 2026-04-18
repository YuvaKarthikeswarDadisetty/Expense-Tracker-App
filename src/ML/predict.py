import joblib
import pandas as pd

model = joblib.load("models/expense_model.pkl")

# Example prediction
future = pd.DataFrame({
    "Day": [15],
    "Month": [7]
})

prediction = model.predict(future)

print(f"💰 Predicted Expense: ₹{prediction[0]:.2f}")