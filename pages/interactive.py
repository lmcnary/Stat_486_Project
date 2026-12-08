from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
import streamlit as st
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeRegressor

FEATURE_COLUMNS = ["doors", "body type", "engine liters", "cylinders", "turbo", "transmission"]
NUMERIC_FEATURES = ["doors", "engine liters", "cylinders"]
CATEGORICAL_FEATURES = ["body type", "transmission", "turbo"]
ANNUAL_MILEAGE = 13476


@st.cache_data
def load_data() -> pd.DataFrame:
    data = pd.read_csv("data/car_pricing_final.csv")
    price = pd.read_csv("data/clean/gas_prices_clean.csv")
    return data, price


def train_model(data: pd.DataFrame, type: str) -> Pipeline:
    data = data[data["type"] == type]
    X = data[FEATURE_COLUMNS]
    y = data["mileage"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    categorical_pre = Pipeline([
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ("missing", SimpleImputer(strategy="most_frequent"))
    ])

    numeric_pre = Pipeline([
        ("scaler", StandardScaler()),
        ("missing", SimpleImputer(strategy="mean"))
    ])
    preprocessor = ColumnTransformer([
        ("numeric", numeric_pre, NUMERIC_FEATURES),
        ("categorical", categorical_pre, CATEGORICAL_FEATURES)
    ])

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
    search.fit(X_train, y_train)
    return search.best_estimator_


@st.cache_resource
def train_vehicle_models(data: pd.DataFrame) -> tuple[Pipeline, Pipeline]:
    return (
        train_model(data, "gas"),
        train_model(data, "hybrid"),
    )


def show_interactive() -> None:
    st.title("Interactive mileage predictor")
    st.write(
        "Enter vehicle details to get estimated combined mileage for both "
        "gas and hybrid models."
    )

    data, price = load_data()
    with st.form("mileage_prediction"):
        st.subheader("Vehicle details")
        left, right = st.columns(2)
        with left:
            doors = st.selectbox(
                "Number of doors",
                options=sorted(data["doors"].unique().tolist()),
            )
            body_type = st.selectbox(
                "Body type",
                options=sorted(data["body type"].unique().tolist()),
            )
            engine_liters = st.selectbox(
                "Engine size (liters)",
                options=sorted(data["engine liters"].unique().tolist()),
            )
            state = st.selectbox(
                "State",
                options=sorted(price["stateid"].tolist()),
            )
        with right:
            cylinders = st.selectbox(
                "Cylinders",
                options=sorted(data["cylinders"].unique().tolist()),
            )
            turbo = st.selectbox(
                "Turbo",
                options=[False, True],
                format_func=lambda value: "Yes" if value else "No",
            )
            transmission = st.selectbox(
                "Transmission",
                options=sorted(data["transmission"].unique().tolist()),
            )

        submitted = st.form_submit_button("Predict mileage")

    if not submitted:
        st.caption(
            "Predictions use decision-tree models trained on the project's "
            "vehicle dataset."
        )
        return

    input_features = pd.DataFrame(
        {
            "doors": [doors],
            "body type": [body_type],
            "engine liters": [engine_liters],
            "cylinders": [cylinders],
            "turbo": [turbo],
            "transmission": [transmission],
        }
    )
    with st.spinner("Training the gas and hybrid models..."):
        gas_model, hybrid_model = train_vehicle_models(data)

    gas_mileage = gas_model.predict(input_features)[0]
    hybrid_mileage = hybrid_model.predict(input_features)[0]
    st.subheader("Estimated combined mileage")
    gas_column, hybrid_column = st.columns(2)
    gas_column.metric("Gas vehicle", f"{gas_mileage:.1f} MPG")
    hybrid_column.metric("Hybrid vehicle", f"{hybrid_mileage:.1f} MPG")

    gas_price = price[price["stateid"] == state]["value"].values[0]
    st.subheader("Estimated gas costs")
    gas_column, hybrid_column = st.columns(2)
    with gas_column:
        gas_cost = (ANNUAL_MILEAGE / gas_mileage) * gas_price
        st.metric("Gas vehicle", f"${gas_cost:.2f} per year")
    with hybrid_column:
        hybrid_cost = (ANNUAL_MILEAGE / hybrid_mileage) * gas_price
        st.metric("Hybrid vehicle", f"${hybrid_cost:.2f} per year")




show_interactive()
