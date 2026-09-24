from weather_service import get_forecast
from preprocess import prepare_model_inputs

# Fetch forecast
forecast = get_forecast("Ranchi")

# Prepare model inputs
X_num, X_summary, X_precip = prepare_model_inputs(forecast)

print("=" * 50)
print("Preprocessing Test")
print("=" * 50)

print("Numerical Shape :", X_num.shape)
print("Summary Shape   :", X_summary.shape)
print("Precip Shape    :", X_precip.shape)

print("\nFirst Scaled Numerical Feature Vector:")
print(X_num[0][0])

print("\nFirst 10 Summary Encodings:")
print(X_summary[0][:10])

print("\nFirst 10 Precipitation Encodings:")
print(X_precip[0][:10])

print("\nMin Numerical Value :", X_num.min())
print("Max Numerical Value :", X_num.max())