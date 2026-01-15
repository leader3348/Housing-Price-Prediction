import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, r2_score

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, r2_score

dataset=pd.read_csv("../Data/Marrackech_house_prices.csv")
Area=dataset['Area']
Price=dataset['Price']
x = np. array(Area) .reshape(-1, 1)
y = np.array(Price)

#Splitting the data into Train and Test
from sklearn.model_selection import train_test_split
xtrain, xtest, ytrain, ytest = train_test_split(x,y,test_size=1/3, random_state=0)
# decision tree train
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(max_depth=5, random_state=42)
}

for name, model in models.items():
    model.fit(xtrain, ytrain)

    preds = model.predict(xtest)

    mae = mean_absolute_error(ytest, preds)
    r2 = r2_score(ytest, preds)

    print(f"{name}")
    print(f"MAE: {mae:.2f}")
    print(f"R2 Score: {r2:.2f}")
    print("-" * 30)

#Fitting simple linear regression to the Training Set from sklearn. linear_model import LinearRegression
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
regressor.fit(xtrain, ytrain)

# Decision Tree Regressor
dt = DecisionTreeRegressor(max_depth=5, random_state=0)
dt.fit(xtrain, ytrain)
dt_pred = dt.predict(xtest)
DecisionTreeRegressor(max_depth=5)
#Predicting the prices
pred = regressor.predict(xtest)
plt.figure()
plt.scatter(ytest, dt_pred)
plt.xlabel("Real Price (MAD)")
plt.ylabel("Predicted Price (MAD)")
plt.title("Decision Tree: Real vs Predicted Prices")
plt.show()

#Visualizing the training Test Results
plt.scatter(xtrain, ytrain, color= 'red')
plt.plot(xtrain, regressor.predict(xtrain), color = 'black')
plt.title ("Visuals for Training Dataset")
plt. xlabel("Area")
plt.ylabel("Price")
plt. show()

#Visualizing the Test Results plt. scatter (xtest, ytest, color= 'red")
plt. scatter (xtest, ytest, color= 'red')
plt.plot(xtrain, regressor.predict(xtrain), color = 'blue')
plt.title("Visuals for Test DataSet")
plt. xlabel("Area")
plt.ylabel("Price")
plt.show()
plt.show()


input("Press Enter to continue to prediction test...")

# ---- Try model manually ----
import numpy as np

area_input = float(input("Enter Area in m² to predict price: "))
pred_price = regressor.predict(np.array([[area_input]]))[0]
print(f"Predicted price for {area_input} m² is: {pred_price:.2f} MAD")

#tree evolution
print("Linear Regression MAE:", mean_absolute_error(ytest, pred))
print("Decision Tree MAE:", mean_absolute_error(ytest, dt_pred))

print("Linear Regression R2:", r2_score(ytest, pred))
print("Decision Tree R2:", r2_score(ytest, dt_pred))


