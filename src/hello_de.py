import pandas as pd
import numpy as np

print("Welcome to Data Engineering!")

data = {
    "trip_id": [101, 102, 103, 104],
    "fare": [25.5, 30.0, 18.5, 42.0],
    "distance": [5.2, 7.1, 3.5, 9.0]
}

df = pd.DataFrame(data)

print("\nTrip Data:")
print(df)

print("\nTotal trips:", len(df))
print("Average fare:", df["fare"].mean())
print("Total revenue:", df["fare"].sum())
print("Maximum fare:", df["fare"].max())
print("Minimum fare:", df["fare"].min())
print("Average distance:", df["distance"].mean())
print("Total distance:", df["distance"].sum())
df["fare_per_mile"]= df["fare"]/df["distance"]
print(df)