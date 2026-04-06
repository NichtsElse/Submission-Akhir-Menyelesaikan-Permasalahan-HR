import joblib
import pandas as pd

# 1. Muat kembali model
model = joblib.load('e:/dicoding/projek data science mahir/model_hr_attrition.pkl')

# 2. Siapkan sample data 
sample_data = pd.DataFrame([{
    'Age': 30,
    'BusinessTravel': 'Travel_Rarely',
    'DailyRate': 1100,
    'Department': 'Research & Development',
    'DistanceFromHome': 5,
    'Education': 3,
    'EducationField': 'Medical',
    'EnvironmentSatisfaction': 4,
    'Gender': 'Male',
    'HourlyRate': 80,
    'JobInvolvement': 3,
    'JobLevel': 2,
    'JobRole': 'Research Scientist',
    'JobSatisfaction': 3,
    'MaritalStatus': 'Single',
    'MonthlyIncome': 6000,
    'MonthlyRate': 12000,
    'NumCompaniesWorked': 2,
    'OverTime': 'Yes',
    'PercentSalaryHike': 15,
    'PerformanceRating': 3,
    'RelationshipSatisfaction': 3,
    'StockOptionLevel': 1,
    'TotalWorkingYears': 8,
    'TrainingTimesLastYear': 3,
    'WorkLifeBalance': 2,
    'YearsAtCompany': 5,
    'YearsInCurrentRole': 2,
    'YearsSinceLastPromotion': 1,
    'YearsWithCurrManager': 2
}])

# Pastikan melakukan one-hot encoding yang konsisten dengan training
sample_encoded = pd.get_dummies(sample_data)

# Dapatkan fitur dari model yang sudah dilatih
model_features = model.get_booster().feature_names

# Cocokkan urutan dan nama kolom input dummies dengan fitur model
sample_encoded = sample_encoded.reindex(columns=model_features, fill_value=0)

# Prediksi
prediksi_attrition = model.predict(sample_encoded)[0]
prediksi_proba = model.predict_proba(sample_encoded)[0, 1]

hasil = "YA" if int(prediksi_attrition) == 1 else "TIDAK"
print("="*40)
print("HASIL PREDIKSI ATTRITION KARYAWAN".center(40))
print("="*40)
print(f"Apakah karyawan berpotensi resign? : {hasil}")
print(f"Probabilitas karyawan resign     : {prediksi_proba:.2%}")
print("-"*40)
if int(prediksi_attrition) == 1:
    print("Karyawan memiliki kemungkinan untuk resign dari perusahaan.")
else:
    print("Karyawan kemungkinan besar akan tetap bertahan di perusahaan.")
print("="*40)