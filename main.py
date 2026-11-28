import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/sample.csv")
print(df.groupby("region")["price"].mean())
# TODO: plot regional averages and discuss sample limitations.
