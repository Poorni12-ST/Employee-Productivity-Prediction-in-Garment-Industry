import pandas as pd
import numpy as np
from sklearn.model_selection import cross_val_score,train_test_split,GridSearchCV
from sklearn.ensemble import RandomForestRegressor

# Load the dataset
data = pd.read_csv('garments_worker_productivity.csv')
data.head()

# Impute missing values
data['wip'] = data['wip'].fillna(data['wip'].median())

# Creating the new column 'Productivity_Achievement_Ratio'
data['Productivity_Achievement_Ratio'] = data['actual_productivity']/data['targeted_productivity']
data.head()

# Split the dataset into x and y
x = data.drop(['date','Productivity_Achievement_Ratio','actual_productivity','idle_men','idle_time'],axis=1)
y = data['Productivity_Achievement_Ratio']

# Convert categorical variables in to numerical variables
x = pd.get_dummies(x,drop_first=False)

# Split the dataset into train and test sets
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=123)


#### Random Forest 

rf_model=RandomForestRegressor()
rf_model.fit(x_train,y_train)
print(x.columns)
# Saving the fitted model
import joblib
joblib.dump(rf_model,'final_model.pkl')
joblib.dump(x.columns.tolist(), 'training_columns.pkl')