import streamlit as st


def show_run_instructions() -> None:
    st.title("Run instructions")
    st.markdown(
        "Run these commands from the repository root. "
    )

    st.subheader("1. Install dependencies")
    st.code("uv sync", language="bash")

    st.subheader("2. Start this app")
    st.code("uv run streamlit run app.py", language="bash")

    st.subheader("3. Rebuild the analysis dataset")
    st.code("uv run python src/pipeline.py", language="bash")
    st.caption(
        "This reads the source data and writes "
        "`data/car_pricing_final.csv`."
    )

    st.subheader("4. Run the model analysis")
    st.code("uv run python src/ml-efficiency.py", language="bash")
    st.caption(
        "This trains and evaluates the gas and hybrid decision-tree models. And allows you to" \
        "compare gas and hybrid mileage estimates for given vehicle characteristics."
    )

    st.warning(
        "The source CSVs are already included. Only the optional EIA data "
        "download scripts need an API key in a local `.env` file. Do not "
        "commit that file."
    )


show_run_instructions()
