from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stockflow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Import models
from models.product import Product
from models.inventory import Inventory
from models.warehouse import Warehouse
from models.supplier import Supplier

# Import routes
from routes.product_routes import *
from routes.alert_routes import *

if __name__ == "__main__":
    app.run(debug=True)