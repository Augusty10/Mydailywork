import shoe

catlog = [
    shoe.Shoe("Air Max", "Red", "Nike", 10),
    shoe.Shoe("Classic Leather", "Off White", "Reebok", 9),
    shoe.Shoe("Chuck Taylor", "Black", "Converse", 8),
    shoe.Shoe("Air Force 1", "White", "Nike", 11),
    shoe.Shoe("Old Skool", "Black and White", "Vans", 9),
    shoe.Shoe("Gel-Kaynosh", "Blue", "Asics", 10),
    shoe.Shoe("Superstar", "White with Black Stripes", "Adidas", 9),
    shoe.Shoe("Superstar", "White with Black Stripes", "Adidas", 10),
    shoe.Shoe("Jordan 1", "Red and White", "Nike", 8)
]

keyword = input("Filter Shoes: ").lower()

for product in catlog:
    matches_name = keyword in product.name.lower()
    matches_color = keyword in product.color.lower()
    matches_brand = keyword in product.brand.lower()
    matches_size = keyword == str(product.size)

    if matches_name or matches_color or matches_brand or matches_size:
        print(f"{product.name} | Brand: {product.brand} | Color: {product.color} | Size: {product.size}")
