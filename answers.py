import pandas as pd

data = pd.read_csv("final_food_delivery_dataset.csv")

gold_orders = data[data['membership'] == 'Gold'].shape[0]

print("Total Orders by Gold Members:", gold_orders)
