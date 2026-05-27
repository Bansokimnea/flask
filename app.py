from flask import Flask, render_template, request,redirect
from config import get_db


app= Flask(__name__)
@app.route("/")
def index():
    return render_template("homepage.html")

    

@app.route("/products")
def products():
    conn= get_db()
    cursor=conn.cursor() 
    query="Select * from products"
    cursor.execute(query)
    product=cursor.fetchall()
    return render_template("products.html" , products=product)
@app.route("/show")
def show():
    return render_template("addproduct.html")
@app.route("/create", methods=['POST'])
def create():
    conn=get_db()
    cursor=conn.cursor() 
    name=request.form['name']
    price=request.form['price']
    stock=request.form['stock']
    query = "insert into products (name, price,stock) value (%s,%s, %s)"
    cursor.execute(query,(name,price,stock))
    conn.commit()
    return redirect("products")

@app.route("/delete/<int:id>")
def delete(id):
    conn= get_db()
    cursor = conn.cursor()
    query="Delete from products where id = %s"
    cursor.execute(query, (id, ))
    conn.commit()
    return redirect("/products")
    
if __name__=="__main__":
    app.run(debug=True)