from flask import jsonify
from app import app, db
from models.product import Product
from models.inventory import Inventory
from models.warehouse import Warehouse
from models.supplier import Supplier

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    try:
        alerts = []

        results = db.session.query(Product, Inventory, Warehouse)\
            .join(Inventory, Product.id == Inventory.product_id)\
            .join(Warehouse, Inventory.warehouse_id == Warehouse.id)\
            .filter(Product.company_id == company_id)\
            .all()

        for product, inventory, warehouse in results:
            if inventory.quantity < product.low_stock_threshold:

                alerts.append({
                    "product_id": product.id,
                    "product_name": product.name,
                    "sku": product.sku,
                    "warehouse_id": warehouse.id,
                    "warehouse_name": warehouse.name,
                    "current_stock": inventory.quantity,
                    "threshold": product.low_stock_threshold,
                    "days_until_stockout": 10,  # assumed
                    "supplier": {
                        "id": 1,
                        "name": "Default Supplier",
                        "contact_email": "supplier@example.com"
                    }
                })

        return {
            "alerts": alerts,
            "total_alerts": len(alerts)
        }

    except Exception as e:
        return {"error": str(e)}, 500