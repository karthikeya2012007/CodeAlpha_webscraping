import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://quotes.toscrape.com/"

# Send GET request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Store data
quotes = []
authors = []

# Extract quotes and authors
for quote in soup.find_all("div", class_="quote"):
    quotes.append(quote.find("span", class_="text").text)
    authors.append(quote.find("small", class_="author").text)

# Create DataFrame
df = pd.DataFrame({
    "Quote": quotes,
    "Author": authors
})

# Save to CSV
df.to_csv("quotes.csv", index=False)

# Display data
print(df)