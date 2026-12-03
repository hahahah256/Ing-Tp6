import pandas as pd  # load the pandas library to work with tables

df = pd.DataFrame({  # build a table (DataFrame) from the given data
    "model": ["Clio","Clio","Clio","Picanto","Picanto","Symbol","Symbol","Symbol","Tucson","Tucson"],  # car model
    "year":  [2017,2019,2021,2018,2021,2016,2020,2022,2015,2019],  # model year
    "km":    [95000,60000,25000,70000,30000,120000,50000,20000,150000,80000],  # kilometres driven
    "fuel":  ["diesel","petrol","petrol","petrol","petrol","diesel","petrol","diesel","diesel","diesel"],  # fuel type
    "price": [1650000,1950000,2350000,1550000,1900000,1300000,1700000,2100000,2900000,3800000]  # price in DA
})  # end of the table

q1 = df.groupby("model")["price"].mean().sort_values()  # average price per model, cheapest first
print("Q1:", ", ".join(f"{m} {round(p)}" for m, p in q1.items()))  # print "model price" pairs as whole numbers

q2 = df.groupby("model")["km"].mean().idxmax()  # model whose average km is the highest
print("Q2:", q2)  # print that model

df["age"] = 2026 - df["year"]  # new column: age of each car
q3 = df[df["fuel"] == "diesel"]["age"].mean()  # keep diesel cars only, then average their age
print(f"Q3: {q3:.1f}")  # print with one decimal

new = df[df["year"] >= 2020]  # keep cars from 2020 or later
c = new.loc[new["price"].idxmin()]  # row of the cheapest one
print("Q4:", c["model"], c["year"], c["price"])  # print model, year, price
q5 = (df["km"] < 70000).sum()  # True for each car under 70000 km; sum counts the Trues
print("Q5:", q5)  # print the count

f = df.groupby("fuel")["price"].mean()  # average price for each fuel type
print(f"Q6: diesel {round(f['diesel'])}, petrol {round(f['petrol'])}")  # print both as whole numbers

gap = df.groupby("model")["price"].max() - df.groupby("model")["price"].min()  # gap = most expensive minus cheapest, per model
print("Q7:", gap.idxmax(), gap.max())  # model with the biggest gap, then the gap itself

df["ppk"] = df["price"] / df["km"]  # new column: price per km
c = df.loc[df["ppk"].idxmin()]  # row with the lowest price per km
print("Q8:", c["model"], c["year"])  # print model and year