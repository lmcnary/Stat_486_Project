import streamlit as st


def show_home() -> None:
    st.title("Can we predict mileage for gas and hybrid cars?")
    st.caption("Stats 486 · Jane Gustafson and Lindsay McNary")

    st.markdown(
        """
        This project uses vehicle characteristics to predict EPA combined
        mileage and compares decision-tree models for gas-powered and hybrid
        vehicles. The analysis pipeline cleans and combines vehicle data,
        extracts features from trim descriptions, and prepares the dataset
        used by the models.
        """
    )

    st.subheader("Model findings")
    gas, hybrid = st.columns(2)
    with gas:
        st.markdown("#### Gas vehicles")
        st.metric("Test Accuracy", "0.927")
        st.metric("Test MAE", "0.895 MPG")
        st.caption("Training Accuracy: 0.94 · Maximum tree depth: 50")
    with hybrid:
        st.markdown("#### Hybrid vehicles")
        st.metric("Test Accuracy", "0.905")
        st.metric("Test MAE", "2.436 MPG")
        st.caption("Training Accuracy: 0.885 · Maximum tree depth: 10")

    st.subheader("What the project uses")
    st.markdown(
        """
        The analysis dataset contains one row per vehicle. Mileage is the
        outcome; the model uses number of doors, body type, engine size,
        cylinders, turbo, and transmission as predictors. The source
        CSVs and cleaning pipeline are documented in the project README.
        """
    )
    st.info(
        "Choose **Interactive mileage predictor** in the top menu to enter "
        "vehicle details and estimate gas and hybrid mileage."
    )


show_home()
