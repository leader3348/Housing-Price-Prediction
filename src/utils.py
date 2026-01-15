from src.train_model import model
def predict_price(Area,Bedrooms,Bathrooms,Distance_centre,Floor_number,Has_pool,Price):
    return model.predict([[Area,Bedrooms,Bathrooms,Distance_centre,Floor_number,Has_pool,Price]])[0]