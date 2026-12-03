
# Import Plotly Express to access the Gapminder dataset
import plotly.express as px

# Load the Gapminder dataset into a variable called world
world = px.data.gapminder()

# Display the first five rows of the dataset
print(world.head())

# Q1: Count the total number of rows in the dataset
rows = len(world)

# Count how many different countries are in the dataset
countries = world["country"].nunique()

# Find the first and last years in the dataset
first_year = world["year"].min()
last_year = world["year"].max()

# Print the answers for Q1
print("Q1 rows:", rows, "countries:", countries, "years:", first_year, "to", last_year)

# Q2: Select only the rows belonging to Algeria
algeria = world[world["country"] == "Algeria"]

# Select Algeria's life expectancy in 1952
life_1952 = algeria[algeria["year"] == 1952]["lifeExp"].iloc[0]

# Select Algeria's life expectancy in 2007
life_2007 = algeria[algeria["year"] == 2007]["lifeExp"].iloc[0]

# Calculate how many years life expectancy increased
years_gained = life_2007 - life_1952

# Print the answers for Q2
print("Q2 Algeria:", life_1952, "years in 1952,", life_2007, "in 2007, +", round(years_gained, 2))

# Q3: Select all countries from the year 2007
data_2007 = world[world["year"] == 2007]

# Sort countries by GDP per person from highest to lowest and select five
richest = data_2007.sort_values("gdpPercap", ascending=False).head(5)

# Get the names of the five richest countries
richest_countries = richest["country"].tolist()

# Print the answers for Q3
print("Q3 richest in 2007:", richest_countries)

# Q4: Group the 2007 data by continent and calculate average life expectancy
continent_means = data_2007.groupby("continent")["lifeExp"].mean()

# Sort the continents from highest to lowest life expectancy
continent_means = continent_means.sort_values(ascending=False)

# Print the answers for Q4
print("Q4 life expectancy 2007:", continent_means.to_dict())

# Q5: Select only African countries in 2007
africa_2007 = data_2007[data_2007["continent"] == "Africa"]

# Find African countries with life expectancy higher than Algeria
above_algeria = africa_2007[africa_2007["lifeExp"] > life_2007]

# Count how many African countries have higher life expectancy
count_above = above_algeria["country"].nunique()

# Count the total number of African countries
total_africa = africa_2007["country"].nunique()

# Print the answers for Q5
print("Q5 African countries above Algeria:", count_above, "of", total_africa)
