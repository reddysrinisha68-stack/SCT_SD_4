
import csv
import requests
from bs4 import BeautifulSoup


def scrape_ecommerce_products(url, output_filename="products.csv"):
    # Define headers
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    print(f"Fetching data from: {url}...")

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all product cards
    product_cards = soup.find_all("article", class_="product_pod")

    if not product_cards:
        print("No product cards found.")
        return

    extracted_products = []

    # Extract product details
    for card in product_cards:

        # Product Name
        name_element = card.find("h3").find("a")
        name = name_element["title"] if name_element else "N/A"

        # Product Price
        price_element = card.find("p", class_="price_color")
        price = price_element.text.strip() if price_element else "N/A"

        # Product Rating
        rating_element = card.find("p", class_="star-rating")
        rating = rating_element["class"][1] if rating_element else "N/A"

        extracted_products.append({
            "Product Name": name,
            "Price": price,
            "Rating": rating
        })

    # Save to CSV
    csv_columns = ["Product Name", "Price", "Rating"]

    try:
        with open(output_filename, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=csv_columns)
            writer.writeheader()
            writer.writerows(extracted_products)

        print(f"Success! {len(extracted_products)} products saved to '{output_filename}'.")

    except IOError:
        print("Error writing CSV file.")


if __name__ == "__main__":
    TARGET_URL = "https://books.toscrape.com/"
    scrape_ecommerce_products(TARGET_URL, "ecommerce_products.csv")

