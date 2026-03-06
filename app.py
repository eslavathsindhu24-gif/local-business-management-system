from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Login Page
@app.route("/")
def login():
    return render_template("login.html")

# Dashboard
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# Inventory Page
@app.route("/inventory", methods=["GET","POST"])
def inventory():

    if request.method == "POST":

        name = request.form["name"]
        quantity = request.form["quantity"]
        price = request.form["price"]

        conn = sqlite3.connect("business.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO products (name, quantity, price) VALUES (?,?,?)",
            (name, quantity, price)
        )

        conn.commit()
        conn.close()

    conn = sqlite3.connect("business.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    return render_template("inventory.html", products=products)


# GST Billing Page
@app.route("/gst_bill")
def gst_bill():
    return render_template("gst_bill.html")


# AI Prediction Page
@app.route("/ai_prediction")
def ai_prediction():
    return render_template("ai_prediction.html")


# WhatsApp Orders Page
@app.route("/whatsapp")
def whatsapp():
    return render_template("whatsapp.html")


if __name__ == "__main__":
    app.run(debug=True)