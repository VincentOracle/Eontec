
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

class AnalysisDataAndFitLinearRegression:
    def __init__(self):
        self.version = 1

    def analyse_and_fit_lrm(self, path):
        # Load dataset
        data = pd.read_csv(path)
        # PART 1: SUMMARY DICTIONARY
        # 1. Statistics for Tax (Bathroom=2, Bedroom=4)
        filtered_data = data[(data['Bathroom'] == 2) & (data['Bedroom'] == 4)]['Tax']
        statistics = [
            filtered_data.mean(),
            filtered_data.std(),
            filtered_data.median(),
            filtered_data.min(),
            filtered_data.max()
        ]
        # 2. DataFrame: Space > 800, sorted by decreasing Price
        data_frame = data[data['Space'] > 800].sort_values(by='Price', ascending=False)

        # 3. Number of observations where Lot >= 4th 5-quantile (80th percentile)
        fourth_quintile = data['Lot'].quantile(0.8)
        number_of_observations = data[data['Lot'] >= fourth_quintile].shape[0]
        summary_dict = {
            'statistics': statistics,
            'data_frame': data_frame,
            'number_of_observations': number_of_observations
        }
      
        # PART 2: REGRESSION
        # Handle missing values using listwise deletion
        clean_data = self.__listwise_deletion(data)

        # Features and target
        X = clean_data.drop(columns=['Price'])
        y = clean_data['Price']
        # Fit model
        model = LinearRegression()
        model.fit(X, y)
        # Model parameters
        model_parameters = {'Intercept': model.intercept_}
        for col, coef in zip(X.columns, model.coef_):
            model_parameters[col] = coef

        # Prediction for given house
        new_house = pd.DataFrame({
            'Bedroom': [3],
            'Space': [1500],
            'Room': [8],
            'Lot': [40],
            'Tax': [1000],
            'Bathroom': [2],
            'Garage': [1],
            'Condition': [0]
        })
        # Ensure correct column order
        new_house = new_house[X.columns]
        price_prediction = model.predict(new_house)[0]
        regression_dict = {
            'model parameters': model_parameters,
            'price_prediction': price_prediction
        }
        # Final return
        return {
            'summary_dict': summary_dict,
            'regression_dict': regression_dict
        }
    def __listwise_deletion(self, data: pd.DataFrame):
        return data.dropna()
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


class AnalysisDataAndFitLinearRegression:

    def __init__(self):
        self.version = 1

    def analyse_and_fit_lrm(self, path):
        # Load the dataset
        data = pd.read_csv(path)
        
        # Part 1: summary_dict
        # Statistics for Tax variable for houses with 2 bathrooms and 4 bedrooms
        filtered_data = data[(data['Bathroom'] == 2) & (data['Bedroom'] == 4)]['Tax']
        statistics = [
            filtered_data.mean(),
            filtered_data.std(),
            filtered_data.median(),
            filtered_data.min(),
            filtered_data.max()
        ]
        
        # Data frame with Space > 800, ordered by decreasing Price
        data_frame = data[data['Space'] > 800].sort_values('Price', ascending=False)
        
        # Number of observations where Lot >= 4th 5-quantile (60th percentile)
        lot_quantiles = data['Lot'].quantile(q=[0.2, 0.4, 0.6, 0.8])
        fourth_quantile = lot_quantiles.iloc[2]  # 4th 5-quantile (60th percentile)
        number_of_observations = len(data[data['Lot'] >= fourth_quantile])
        
        summary_dict = {
            'statistics': statistics,
            'data_frame': data_frame,
            'number_of_observations': number_of_observations
        }
        
        # Part 2: regression_dict
        # Handle missing data using listwise deletion
        clean_data = self.__listwise_deletion(data)
        
        # Prepare features and target
        X = clean_data.drop('Price', axis=1)
        y = clean_data['Price']
        
        # Fit linear regression model
        model = LinearRegression()
        model.fit(X, y)
        
        # Create model parameters dictionary
        model_params = {'Intercept': model.intercept_}
        for i, col in enumerate(X.columns):
            model_params[col] = model.coef_[i]
        
        # Make prediction for the specified house
        new_house = pd.DataFrame({
            'Bedroom': [3],
            'Space': [1500],
            'Room': [8],
            'Lot': [40],
            'Tax': [1000],
            'Bathroom': [2],
            'Garage': [1],
            'Condition': [0]
        })
        
        price_prediction = model.predict(new_house)[0]
        
        regression_dict = {
            'model parameters': model_params,
            'price_prediction': price_prediction
        }
        
        return {
            'summary_dict': summary_dict,
            'regression_dict': regression_dict
        }

    def __listwise_deletion(self, data: pd.DataFrame):
        return data.dropna()

# SQL QUERY:

WITH country_exports AS (
    SELECT 
        c.country,
        COALESCE(SUM(t.value), 0) as export
    FROM companies c
    LEFT JOIN trades t ON c.name = t.seller
    GROUP BY c.country
),
country_imports AS (
    SELECT 
        c.country,
        COALESCE(SUM(t.value), 0) as import
    FROM companies c
    LEFT JOIN trades t ON c.name = t.buyer
    GROUP BY c.country
)
SELECT 
    e.country,
    e.export,
    i.import
FROM country_exports e
JOIN country_imports i ON e.country = i.country
ORDER BY e.country;

# SECONDARY SQL QUERY (without CTEs):
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


class AnalysisDataAndFitLinearRegression:

    def __init__(self):
        self.version = 1

    def analyse_and_fit_lrm(self, path):
        # Load the dataset
        data = pd.read_csv(path)
        
        # Part 1: summary_dict
        # Statistics for Tax variable for houses with 2 bathrooms and 4 bedrooms
        filtered_data = data[(data['Bathroom'] == 2) & (data['Bedroom'] == 4)]['Tax']
        statistics = [
            filtered_data.mean(),
            filtered_data.std(),
            filtered_data.median(),
            filtered_data.min(),
            filtered_data.max()
        ]
        
        # Data frame with Space > 800, ordered by decreasing Price
        data_frame = data[data['Space'] > 800].sort_values('Price', ascending=False)
        
        # Number of observations where Lot >= 4th 5-quantile (60th percentile)
        lot_quantiles = data['Lot'].quantile(q=[0.2, 0.4, 0.6, 0.8])
        fourth_quantile = lot_quantiles.iloc[2]  # 4th 5-quantile (60th percentile)
        number_of_observations = len(data[data['Lot'] >= fourth_quantile])
        
        summary_dict = {
            'statistics': statistics,
            'data_frame': data_frame,
            'number_of_observations': number_of_observations
        }
        
        # Part 2: regression_dict
        # Handle missing data using listwise deletion
        clean_data = self.__listwise_deletion(data)
        
        # Prepare features and target
        X = clean_data.drop('Price', axis=1)
        y = clean_data['Price']
        
        # Fit linear regression model
        model = LinearRegression()
        model.fit(X, y)
        
        # Create model parameters dictionary
        model_params = {'Intercept': model.intercept_}
        for i, col in enumerate(X.columns):
            model_params[col] = model.coef_[i]
        
        # Make prediction for the specified house
        new_house = pd.DataFrame({
            'Bedroom': [3],
            'Space': [1500],
            'Room': [8],
            'Lot': [40],
            'Tax': [1000],
            'Bathroom': [2],
            'Garage': [1],
            'Condition': [0]
        })
        
        price_prediction = model.predict(new_house)[0]
        
        regression_dict = {
            'model parameters': model_params,
            'price_prediction': price_prediction
        }
        
        return {
            'summary_dict': summary_dict,
            'regression_dict': regression_dict
        }

    def __listwise_deletion(self, data: pd.DataFrame):
        return data.dropna()
SELECT 
    c.country,
    COALESCE(SUM(CASE WHEN t.seller = c.name THEN t.value END), 0) AS export,
    COALESCE(SUM(CASE WHEN t.buyer = c.name THEN t.value END), 0) AS import
FROM companies c
LEFT JOIN trades t
    ON c.name = t.selle
    r OR c.name = t.buyer
GROUP BY c.country
ORDER BY c.country;