from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

db = pymysql.connect(
    host="localhost",
    user="root",
    password="sql221025",
    database="restaurantdb"
)

cursor = db.cursor()

menu = {
    "Pizza":200,
    "Burger":120,
    "French Fries":110,
    "Pasta":150,
    "Sandwich":80,
    "Cold Drink":50,
    "Ice Cream":90
}

@app.route('/')
def home():
    return render_template("menu.html")


# ADD ORDER
@app.route('/order', methods=['POST'])
def order():

    data = request.get_json()
    name = data['name']
    payment = data['payment']
    orders = data['orders']

    for item in orders:
        cursor.execute(
        "INSERT INTO orders (customer_name,item,price,quantity,total,payment_status) VALUES (%s,%s,%s,%s,%s,%s)",
        (name,item['item'],item['price'],item['qty'],item['total'],payment)
        )

    db.commit()
    return "Order Saved"


# VIEW ORDERS
@app.route('/orders')
def orders():
    cursor.execute("SELECT * FROM orders")
    data = cursor.fetchall()
    return render_template("orders.html", orders=data)


# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM orders WHERE id=%s",(id,))
    db.commit()
    return redirect('/orders')


# MARK PAID
@app.route('/pay/<int:id>')
def pay(id):
    cursor.execute("UPDATE orders SET payment_status='Paid' WHERE id=%s",(id,))
    db.commit()
    return redirect('/orders')


# EDIT PAGE
@app.route('/edit/<int:id>')
def edit(id):
    cursor.execute("SELECT * FROM orders WHERE id=%s",(id,))
    data = cursor.fetchone()
    return render_template("edit.html", order=data)


# UPDATE ORDER
@app.route('/update', methods=['POST'])
def update():

    id = request.form['id']
    qty = int(request.form['quantity'])

    item = request.form['item']
    price = menu[item]
    total = price * qty

    cursor.execute(
    "UPDATE orders SET quantity=%s, total=%s WHERE id=%s",
    (qty,total,id)
    )

    db.commit()

    return redirect('/orders')


if __name__ == "__main__":
    app.run(debug=True)