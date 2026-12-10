# Project Report: Predicting Mileage

**Team:** Lindsay McNary, Jane Gustafson 
**Route:** C: build a dataset  
**Repository:** [Stat 486 Project README](https://github.com/lmcnary/Stat_486_Project/blob/main/README.md)

## Why we chose this project

We wanted to investigate how vehicle characteristics relate to fuel efficiency and whether those characteristics can be used to predict a vehicle's miles per gallon (MPG). Our original research question asked whether electric vehicles could be less expensive to operate than comparable gas-powered vehicles over time. We were interested in this question because operating costs are an important factor when making a major purchasing decision, and fuel efficiency is one of the main contributors to those costs.

As we began researching and collecting data, we realized we did not have enough consistent and comparable information about electric vehicles to make a reliable comparison. Rather than force an analysis that might produce misleading results, we decided to adjust our research question. We shifted our focus to predicting fuel efficiency for gas and hybrid vehicles using their specifications.

Our final research question became: How well can vehicle specifications predict a vehicle’s MPG and does performance differ between gas and hybrid vehicles?


## What we planned and what we did

To create a dataset that answers our final research question. We grabbed vehicle and mileage records from [CarAPI](https://carapi.app/features/vehicle-csv-download/). We also collected historical gasoline price data from the [U.S. Energy Information Administration (EIA)](https://www.eia.gov/opendata/). Before modeling, we had to merge and clean up the data, including removing incomplete or duplicate records, and extracting vehicle characteristics from a trim description, creating a new clean final [csv data/car_pricing_final.csv](https://github.com/lmcnary/Stat_486_Project/blob/main/data/car_pricing_final.csv). Our cleaning and transforming files can be located at the following  [src/clean.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/clean.py) and [src/pipeline.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/pipeline.py).The [one-clean-observation](https://github.com/lmcnary/Stat_486_Project/blob/main/one-clean-observation.ipynb) shows 11,839 gas vehicles and 777 hybrids in the cleaned dataset and no missing values or duplicate rows after cleaning.  

For our modeling approach, we decided to use decision tree regression models. We built two separate models: one for gas vehicles and one for hybrid vehicles. We chose this approach because decision trees can learn patterns from different vehicle characteristics and use those patterns to make predictions. We also liked that they are relatively easy to interpret compared with some more complicated machine learning methods. Once we had our models set up which can be found in [src/ml-efficiency.py](https://github.com/lmcnary/Stat_486_Project/blob/main/src/ml-efficiency.py), we split our data into training and testing groups. We used 80 percent of the data to train the models and held back the other 20 percent to evaluate how well they performed on vehicles they hadn't seen before. We also used cross-validation and grid search to test different settings for our decision trees. Basically, we tried different combinations of tree depth and minimum number of observations per leaf to find the settings that gave us the best results. Our model reports the selected settings, training and test R^2, and MAE. 


## Challenges and decisions along the way

One of our biggest challenges was finding enough comparable data to answer our original research question. We initially wanted to compare the long-term operating costs of electric and gas vehicles. We searched for datasets containing vehicle specifications, fuel efficiency, vehicle costs, and historical energy prices. While we were able to find detailed information for gas-powered vehicles, the information that we were able to find for electric vehicles was much less informative. We know that the data exists, so we tried really hard to find reliable and sufficient data. Even after combining multiple datasets, we knew we didn’t have enough consistent information to support a fair comparison. Eventually, due to time constraints and legal worries associated with web scraping, we decided to move away from our original question rather than make assumptions based on incomplete information. This led to our current research question that provided the basis for the rest of the project.

Another challenge we faced was preparing the vehicle data for analysis. Some of the characteristics we wanted to use were embedded in text descriptions rather than provided as separate columns. We had to extract information like body type, turbo status, and transmission type from these descriptions and organize it into usable variables. This was a slightly more tedious process than pulling data from a pre-made dataset with pre-set variables. We also removed duplicate vehicle records, dealt with observations with missing information, and separated the data into numerical and categorical variables in order to complete the preprocessing necessary to continue with the analysis.

Another limitation of the analysis that we recognize is that our objective was predicting EPA combined MPG which is the estimated number of miles a vehicle can travel per gallon of gas, combining both city and highway driving. This is an understandable metric to track, however it isn't necessarily representative of real-world driving on an individual basis. 


## Final outcomes

Both of our final models performed pretty well and indicated strong predictive performance. Our gas vehicle model achieved a test R-squared of about 0.927, while our hybrid model had a test R-squared of about 0.905. This means that our models explain approximately 92.7% of the variation in gas vehicle mileage and 90.5% of the variation in hybrid vehicle mileage on previously unseen data. 

We also evaluated the models using mean absolute error, which measures the average absolute difference between predicted and actual MPG values. For gas vehicles, the average MAE was about 0.90 MPG. For hybrids, it was about 2.44 MPG. While both models were able to predict fuel efficiency fairly well, the mean absolute errors indicate that the gas vehicle model’s predictions were closer to the actual MPG values than the hybrid model’s predictions.

An additional advantage of using decision trees was their interpretability. Unlike more complex machine learning models that can be difficult to understand, decision trees make predictions through a series of conditional decisions based on input features. Each path through the tree leads to a predicted MPG value based on the characteristics of vehicles that reached that final branch. Knowing this allowed us to follow the logic behind individual predictions and better understand how the model uses vehicle specifications to estimate fuel efficiency.

We examined feature importance to better understand which vehicle characteristics contributed most to the model predictions. In gas vehicles, the number of engine liters was by far the most influential feature, with an importance score of approximately 0.81. Engine displacement was also the most important feature in hybrid vehicles, with an importance score of 0.72. All other features had considerably lower importance scores. Despite the difference in their individual feature importance scores, we decided to keep all six predictors in both of our models. Since we had a relatively low number of features, we wanted to allow the decision trees to consider how all the vehicle characteristics interacted and contributed to MPG predictions. Certain features with lower individual importance can still provide useful information when considered alongside other vehicle specifications.

One interesting result was that the optimal decision tree settings differed between the two models. The gas model performed best with a maximum tree depth of 50 and a minimum leaf size of 10, while the hybrid model performed best with a maximum depth of 10 and a minimum leaf size of 10. This suggests that the two vehicle groups benefited from different levels of model complexity. Part of the reason for this could be due to the fact that included in the dataset were 11,839 gas vehicle records compared to only 777 hybrid vehicle records.

We compared training and testing performance. The scores were relatively close for both models and showed no obvious discrepancies suggesting severe overfitting or underfitting. This indicated to us that our models were able to accurately identify patterns that carried over to previously unseen vehicle data.

In addition to our predictive models, we created an interactive Streamlit application in order to demonstrate their results. This application allows users to select specific vehicle characteristics,  including number of doors, body type, and engine size, and receive predicted MPG values from the gas and hybrid models. It also provides an estimated fuel cost, helping demonstrate how vehicle characteristics and predicted efficiency relates to operating costs. 



## What we learned and would do next

One of the biggest things we learned from this project was how important it is to make sure a research question matches the data available to answer it. We originally had a different goal, but we had to be flexible and adjust our approach based on what information we could actually obtain. We learned that we cannot conduct a meaningful analysis without sufficient and appropriate data, regardless of how interesting the original question might be.

Throughout this project, we also gained experience with the machine learning process, including collecting and cleaning data, building predictive models, tuning parameters, and evaluating performance. We learned the importance of data preparation and model selection in order to produce reliable and useful results.

If we continued this project, we would want to find more complete and consistent electric vehicle data and potentially bring back our original goal of comparing the long-term costs of gas, hybrid, and electric vehicles. We would also want to investigate additional factors such as purchase prices, average maintenance costs, and changes in fuel and electricity prices over time. This would give us a much more complete understanding of which type of vehicle is the most cost-effective over a long period of time.


## Reproduction, contributions, and sources

To reproduce these results follow the instructions found in the [README.md](https://github.com/lmcnary/Stat_486_Project/blob/main/README.md) under Set Up and Run instructions. For our data, mileage-sample.csv and trims-sample.csv were both downloaded from [CarAPI](https://carapi.app/features/vehicle-csv-download/) and gas_pirces.csv was collected from [EIA.gov](https://www.eia.gov/opendata/). We used AI to help us host and run the streamlit app.
