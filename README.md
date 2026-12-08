# Gas and Hybrid Mileage
### Stats 486 -- Jane Gustafson and Lindsay McNary
###
---

## Introduction

**Question:** Can we predict mileage for gas and hybrid cars?

## Findings
For gas powered cars our model has a training R^2 score of 0.94 and a test of 0.927. The MAE is 0.895 and max depth is 50. For the hybrid vehicles the model has a training R^2 score of 0.885 and a test of 0.905. The MAE is 2.436 and max depth is 10.

## Repository Mapping
- `data/collect_gas.py` downloads gasoline price data from the EIA.
- `data/collect_kwh.py` downloads electricity price data from the EIA.
- `src/clean.py` cleans the vehicle and energy-price source data.
- `src/pipeline.py` combines the data, creates vehicle features, and writes the final dataset.
- `data/source/` contains source data used by the pipeline.
- `data/clean/` contains cleaned datasets.
- `data/car_pricing_final.csv` is the final dataset used for the mileage analysis.
- `src/ml-efficiency.py` contains the decision-tree analysis for gas and hybrid vehicles.
- `one-clean-observation.ipynb` checks the structure and quality of the cleaned data.
- `report.md` contains the written project report.
- `checkpoints/` contains project checkpoint notes.
- `pyproject.toml` and `uv.lock` define the Python environment and dependencies.

## Data Access and Sources
The source CSVs are already included in the repository. If you later need to download updated EIA price data, the collect scripts require an `API_KEY` in a local `.env` file which you can register for at this [link](https://www.eia.gov/opendata/). Access to the API is free and available on the website. Make sure you do not commit the `.env` file with the key.

mileage-sample.csv and trims-sample.csv were both downloaded from this [website](https://carapi.app/features/vehicle-csv-download/)
## Data Schema
The unit of observation is one vehicle record. The analysis dataset is
`data/car_pricing_final.csv`. `mileage` is the outcome; the current model uses
`doors`, `body type`, `engine liters`, `cylinders`, `turbo`, and `transmission`
as predictors.

| Column | Type | Meaning |
|---|---|---|
| `Model Year` | Integer | Vehicle model year |
| `Make Name` | Text | Vehicle manufacturer |
| `Model Name` | Text | Vehicle model |
| `Submodel Name` | Text | Vehicle submodel |
| `type` | Category | Vehicle fuel classification (`gas` or `hybrid`) |
| `mileage` | Numeric (MPG) | EPA combined miles per gallon |
| `doors` | Integer | Number of doors |
| `body type` | Category | Body type extracted from the trim description |
| `engine liters` | Numeric (liters) | Engine displacement |
| `cylinders` | Integer | Number of engine cylinders |
| `turbo` | Boolean | Whether the trim description identifies a turbo engine |
| `transmission` | Category | Transmission type or code extracted from the trim description |

## Setup and Run Instructions
Ensure that `uv`is installed, then run the following from the repository root in the terminal to install the locked project dependencies:

```bash
uv sync
```
To rebuild the `car_pricing_final.csv` dataset run this code below:

```bash
uv run python src/pipeline.py
```
This reads the source data csv files and cleans up the data, creating final clean dataset for analysis. 

To run the ML analysis:
```bash
uv run python src/ml-efficiency.py
```
this script trains and evaluates gas and hybrid models and prints the model with tha best settings and accuracy.

## Streamlit App

Start the project app from the repository root:

```bash
uv run streamlit run app.py
```

Use the top menu to read the project overview, see setup and run instructions, or explore mileage interactively. The interactive page uses the existing `data/car_pricing_final.csv` dataset.

## Project Development 

| Date | Checkpoint | README entry |
| --- | --- | --- |
| **Oct 20** | Team and directions | Jane Gustafson and Lindsay McNary. Are electric cars overall less expensive than gas powered cars?  |
| **Oct 27** | Project plan | Are electric cars worth it? , [data](https://www.fueleconomy.gov/feg/ws/), the baseline would be a gas-powered car of similar model years and vehicle class to the electric car, We will use a matched pairs design with data-quality diagnostics measuring the Mean difference at a 95% confidence interval. |
| **Nov 5** | Data and reference result | Our initial dataset consists of vehicle information from the downloaded CSV files, historical electricity pricing information from the EIA, and an average annual mileage estimate. The dataset will allow us to calculate estimated energy costs for both types of vehicles and begin comparing the cost of operating them. We plan to calculate the average annual energy cost associated with each vehicle over the span of a five year period using average annual mileage, vehicle efficiency, and the corresponding electricity or gasoline price. We will then compare the estimated costs between electric and gas-powered vehicles to determine how much a driver could potentially save in the long run by choosing an electric vehicle. We will compare vehicles with similar characteristics, such as model year and vehicle size, to make the comparison more meaningful and avoid comparing vehicles that serve very different purposes. We want to know at what point (if ever) does it become more financially beneficial to buy a more expensive electric car. We ran our initial data transformation and cleaning process in Python using Pandas and Numpy. We combined the vehicle specifications, fuel pricing, and mileage information into a dataset that can be used for our cost comparisons |
| **Nov 12** | Working investigation |  Our original question focused on comparing the long-term costs of electric and gas-powered vehicles, however, due to difficulty finding enough relevant electric vehicle data, we decided to change our research question to focus instead on predicting vehicle mileage using vehicle characteristics and comparing gas and hybrid vehicles. We developed a data cleaning and integration pipeline in Python using Pandas and NumPy to combine vehicle specifications with historical gasoline and electricity pricing data (found in [clean.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/clean.py) and [pipeline.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/pipeline.py)). Our pipeline classifies vehicles by fuel type, removes diesel vehicles, extracts characteristics such as number of doors, body type, engine size, cylinders, turbo status, and transmission, and handles missing mileage values and duplicate observations. We then created a cleaned dataset (car_pricing_final.csv) to use for our machine learning analysis. We have started building a Decision Tree regression model to predict mileage for gas vehicles using an 80/20 training and testing split [ml-efficiency.ipynb](https://github.com/lmcnary/Stat_486_Project/blob/main/ml-efficiency.ipynb). We tested different tree depths and minimum samples per leaf and evaluated performance using Mean Absolute Error (MAE) and R². Our next step is to complete the same process for hybrid vehicles and compare how accurately mileage can be predicted for each vehicle type. We evaluated our clean data using duplicate checks, missingness checks, fuel type counts, and descriptive statistics. You can look at ([one-clean-observation.ipynb](https://github.com/lmcnary/Stat_486_Project/blob/e3898d1fdc3c8475fecb806a72d01907a573497f/one-clean-observation.ipynb)) to see the dataset's structure and consistency for every one clean observation and the data quality.There are no duplicates or missing values for mileage |
| **Nov 19** | Evidence and interpretation | The cleaned dataset contains 11,839 gas vehicles and 777 hybrids. After removing all incomplete rows, the one-clean-observation notebook show no missing values or duplicate rows. Mean EPA combined mileage is about 22.75 MPG for gas vehicle and 34.31 MPG for hybrids. The summaries shown in the notebook just describe the dataset. See [one-clean-observation](https://github.com/lmcnary/Stat_486_Project/blob/main/one-clean-observation.ipynb) and [the cleaning pipeline](https://github.com/lmcnary/Stat_486_Project/tree/main/src) for more details. Our Decision tree Model shows the gas cars have an MAE of about 2.25 MPG and R^2 of about 0.619. The Decision tree model for the hybrids the MAE was about 2.82MPG and the R^2 score was about 0.843 as shown in [ml-efficiency](https://github.com/lmcnary/Stat_486_Project/blob/main/ml-efficiency.ipynb).after dropping the missing values instead of using the simple imputer our accuracy decreased a lot it went from around 0.9 to 0.69. I have been testing different decision tree models and random forest models to see if the validation score increases, but I may need to try a different model. |
| **Dec 3** | Reproduction draft | [Draft report](https://github.com/lmcnary/Stat_486_Project/blob/main/report.md). for gas powered cars our model has a training R^2 score of 0.94 and a test of 0.927. The MAE is 0.895 and max depth is 50. For the hybrid vehicles the model has a training R^2 score of 0.885 and a test of 0.905. The MAE is 2.436 and max depth is 10. Run with `uv sync`, `uv run python src/pipeline.py`, then `uv run python src/ml-efficiency.py`. Known gaps: rows with missing values are dropped, and some vehicle features are extracted from trim-description text. |
| **Dec 8 or 10** | Presentation | Link the presentation materials and state the main findings before your assigned class meeting. Present during that meeting. |
| **Dec 10** | Final submission | Identify the final commit or tag and link the completed `report.md`, main results, and presentation materials. Submit the repository URL and commit or tag in Canvas by 11:59 PM Mountain Time. |
