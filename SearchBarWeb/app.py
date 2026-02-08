from flask import Flask, render_template, request
import shoe

app = Flask(__name__)

catlog = [
    shoe.Shoe("Air Max", "Red", "Nike", 10),
    shoe.Shoe("Gel-Kaynosh", "Blue", "Asics", 10),
    shoe.Shoe("Jordan 1", "Red and White", "Nike", 8)
]

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    if request.method == "POST":
        keyword = request.form["keyword"].lower()
        for product in catlog:
            if (
                keyword in product.name.lower()
                or keyword in product.color.lower()
                or keyword in product.brand.lower()
                or keyword == str(product.size)
            ):
                results.append(product)
    return render_template("index.html", results=results)

app.run(debug=True)
