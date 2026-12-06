# packages
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeRegressor
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from sklearn.compose import ColumnTransformer

from sklearn.metrics import mean_absolute_error, r2_score


# importing data
df = pd.read_csv("data/car_pricing_final.csv")
gas_df = df[df["type"] == "gas"]
gas_df.head()

#selecting features and target variables
X_gas = gas_df[["doors", "body type", "engine liters", "cylinders", "turbo", "transmission"]]
y_gas = gas_df["mileage"]

#Preprocessing

numeric_features = ["doors", "engine liters", "cylinders",]
categorical_features = ["body type", "transmission", "turbo"]

categorical_pre = Pipeline([
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

numeric_pre = Pipeline([
    ("scaler", StandardScaler())
])
preprocessor = ColumnTransformer([
    ("numeric", numeric_pre, numeric_features),
    ("categorical", categorical_pre, categorical_features)
])

# gas pipeline
X_train_gas, X_test_gas, y_train_gas, y_test_gas = train_test_split(X_gas, y_gas, test_size=0.2, random_state=42)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", DecisionTreeRegressor(random_state=42)),
])

search = GridSearchCV(
    pipeline,
    {
        "model__max_depth": [2, 5, 10, 20, 50],
        "model__min_samples_leaf": [10, 20, 50, 100],
    },
    scoring="r2",
    cv=5,
    n_jobs=-1,
)

search.fit(X_train_gas, y_train_gas)
best_model = search.best_estimator_
y_pred = best_model.predict(X_test_gas)

print("Gas Vehicles")
print("Best settings:", search.best_params_)
print("Training score:", search.score(X_train_gas, y_train_gas))
print("Test score:", best_model.score(X_test_gas, y_test_gas))
print("Test MAE:", mean_absolute_error(y_test_gas, y_pred))
print()

# importing hybrid data
hybrid_df = df[df["type"] == "hybrid"]
hybrid_df.head()
X_hybrid = hybrid_df[["doors", "body type", "engine liters", "cylinders", "turbo", "transmission"]]
y_hybrid = hybrid_df["mileage"]

#hybrid pipeline
X_train_hybrid, X_test_hybrid, y_train_hybrid, y_test_hybrid = train_test_split(X_hybrid, y_hybrid, test_size=0.2, random_state=42)

search = GridSearchCV(
    pipeline,
    {
        "model__max_depth": [2, 5, 10, 20, 50],
        "model__min_samples_leaf": [10, 20, 50, 100],
    },
    scoring="r2",
    cv=5,
    n_jobs=-1,
)

search.fit(X_train_hybrid, y_train_hybrid)
best_model = search.best_estimator_
y_pred = best_model.predict(X_test_hybrid)

print("Hybrid Vehicles")
print("Best settings:", search.best_params_)
print("Training score:", search.score(X_train_hybrid, y_train_hybrid))
print("Test score:", best_model.score(X_test_hybrid, y_test_hybrid))
print("Test MAE:", mean_absolute_error(y_test_hybrid, y_pred))