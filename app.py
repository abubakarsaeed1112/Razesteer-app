from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)

# Dashboard route
@app.route('/')
def dashboard():
    return render_template('dashboard.html')

# Products route
@app.route('/products')
def view_products():
    products = Product.query.all()
    return render_template('products.html', products=products)

# Add product
@app.route('/add', methods=['POST'])
def add_product():
    name = request.form['name']
    quantity = request.form['quantity']
    db.session.add(Product(name=name, quantity=int(quantity)))
    db.session.commit()
    return redirect(url_for('view_products'))

# Delete product
@app.route('/delete/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for('view_products'))

if __name__ == '__main__':
    app.run(debug=True)
