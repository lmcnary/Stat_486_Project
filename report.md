# Project Report: Predicting Mileage

**Team:** Lindsay McNary, Jane Gustafson 
**Route:** C: build a dataset  
**Repository:** [Stat 486 Project README](https://github.com/lmcnary/Stat_486_Project/blob/main/README.md)

## Why we chose this project

We wanted to investigate how vehicle characteristics relate to fuel efficiency and whether those characteristics can be used to predict a vehicle's miles per gallon (MPG). Our original question asked whether electric vehicles could be less expensiveto operate than comparable gas vehicles over time, but we were not able to find enough available data to make a useful comparison. So we revised the projeto to predict mileage for gas and hybrid vehicles using vehicle specifications.

## What we planned and what we did

[Describe the main steps of the project in an order a reader can follow. What data did you obtain or create? What ML method or pipeline did you build and try? Explain the important choices and link to the relevant code, dataset documentation, or figures. For route A, describe the team-designed component; for B, describe both pipelines, the design change and its reason, and which submission each produced; for C, describe the dataset construction and quality checks.]
We got vehicle and mileage records from [CarAPI](https://carapi.app/features/vehicle-csv-download/). We also collected historical gasoline and electricity price data from the [U.S. Energy Information Administration (EIA)](https://www.eia.gov/opendata/).
The cleaning and transforming steps are in [src/clean.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/clean.py) and [src/pipeline.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/pipeline.py). The cleaning pipeline merges vehicle mileage and trim information, classifies vehicles as gas, hybrid, electric, or diesel, removes electric and diesel records from this analysis, extracts vehicle features from trim descriptions, removes incomplete and duplicate rows, and creates [data/car_pricing_final.csv](https://github.com/lmcnary/Stat_486_Project/blob/main/data/car_pricing_final.csv). The [data quality notebook](https://github.com/lmcnary/Stat_486_Project/blob/main/one-clean-observation.ipynb) shows 11,839 gas vehicles and 777 hybrids in the cleaned dataset and no missing values or duplicate rows after cleaning. 
For gas and hybrid vehicles,  in [src/ml-efficiency.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/ml-efficiency.py) we predict MPG using a decision-tree regression pipeline. The predictors are number of doors, body type, engine displacement, number of cylinders, turbo status, and transmission. Numeric features are standardized and categorical features are one-hot encoded. The script makes a seeded 80/20 train/test split and uses five-fold cross-validation on the training portion to select tree depth and minimum leaf size from a grid. It reports the selected settings, training and test R^2, and MAE.
## Challenges and decisions along the way

[Describe the most important difficulties, surprises, or tradeoffs. What did you try in response? Did the question, scope, data, or method change? Explain why and what you learned from attempts that did not work.]
we werenot able to find enough available data for electric vehicles to make a useful comparison between electric vehicles and gas powered vehicles. We also had to drop missing values, extract a couple of model features form text descriptions, and remove duplicated cars.
## Final outcomes

[What did you find or produce? Give the main results with links to supporting figures, tables, examples, or saved outputs. For route B, compare the local validation and Kaggle results for both submissions and discuss whether the design change improved or degraded performance. Explain what the evidence supports, what remains uncertain, and any important failures or limitations. A negative or mixed result is welcome when you explain it carefully.]
for gas powered cars our model has a training R^2 score of 0.94 and a test of 0.927. The MAE is 0.895 and max depth is 50. For the hybrid vehicles the model has a training R^2 score of 0.885 and a test of 0.905. The MAE is 2.436 and max depth is 10.

## What we learned and would do next

[What did this project teach your team about the topic, the data, or ML practice? If you had more time, what would you investigate or improve next?]
We learned the research question needs to match data that will be able to support it. We cant run an analysius on nothing.

## Reproduction, contributions, and sources

[Point readers to the repository README's setup and run instructions. Briefly describe each teammate's contributions. Credit datasets, code, papers, pretrained models, and material AI assistance that shaped the project.]
Ensure that `uv`is installed, then run this from the repository root to install the locked project dependencies:

```bash
uv sync
```
To rebuild the analysis dataset run this code below:

```bash
uv run python src/pipeline.py
```
This reads the sourcedata csv files and cleans up the data, creating final clean dataset for analysis. 

To run the ML analysis
```bash
uv run python src/ml-efficiency.py
```
this script train ans evaluates gas and hybrid models and prints the model with tha best settings and accuracy.
The source CSVs are already in the repository, so you shouldn't need to run the data-cleaning scripts shown on the steps above. If you later need to download new EIA price data, the collect scripts require an `API_KEY` in a local `.env` file at this (link){https://www.eia.gov/opendata/browser/electricity/retail-sales}. Access to the API is fre and available on the website. Make sure you do not commit that file or the key.

mileage-sample.csv an dtrims-sample.csv were both downloaded from this (website){https://carapi.app/features/vehicle-csv-download/}