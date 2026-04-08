from flask import request, jsonify
from app import app, db
from models.product import Product
from models.inventory import Inventory
from models.warehouse import Warehouse

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    try:
        if not data.get('name') or not data.get('sku'):
            return {"error": "Missing required fields"}, 400

        # Check SKU uniqueness
        existing = Product.query.filter_by(sku=data['sku']).first()
        if existing:
            return {"error": "SKU already exists"}, 400

        # Validate warehouse
        warehouse = Warehouse.query.get(data['warehouse_id'])
        if not warehouse:
            return {"error": "Invalid warehouse"}, 400

        # Create product
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=data['price'],
            company_id=1  # assumed
        )
        db.session.add(product)
        db.session.flush()

        # Create inventory
        inventory = Inventory(
            product_id=product.id,
            warehouse_id=data['warehouse_id'],
            quantity=data.get('initial_quantity', 0)
        )
        db.session.add(inventory)

        db.session.commit()

        return {"message": "Product created", "product_id": product.id}

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500