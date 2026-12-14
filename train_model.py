import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error
import joblib


# load dataset
df = pd.read_csv("data/concrete_data.csv")

# clean spaces in column names and values cuz the csv has spaces
df.columns = df.columns.str.strip()

for c in df.columns:
    df[c]=df[c].astype(str).str.strip()
    df[c] = df[c].astype(float)

# print(df.head())


cols = ['cement', 'blast_furnace_slag', 'fly_ash', 'water', 'superplasticizer', 'coarse_aggregate', 'fine_aggregate', 'age']

X = df[cols].values
y=df['concrete_compressive_strength'].values



x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)





# tried linear regression before, random forest was way better
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(x_train, y_train)


preds = rf_model.predict(x_test)

score = r2_score(y_test, preds)
err = mean_absolute_error(y_test, preds)

print("R2 score:", round(score, 3))
print("MAE:", round(err, 2))






joblib.dump(rf_model, "my_model.pkl")
print("model saved!!")