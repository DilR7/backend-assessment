from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Load customers data from JSON file
def load_customers():
    with open(os.path.join(os.path.dirname(__file__), 'data', 'customers.json')) as f:
        return json.load(f)
    
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok"}), 200
    
@app.route('/api/customers', methods=['GET'])
def get_customers():
    customers = load_customers()

    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))

    start = (page - 1) * per_page
    end = start + per_page
    paginated_customers = customers[start:end]

    return jsonify({
        "page": page,
        "per_page": per_page,
        "total": len(customers),
        "data": paginated_customers
    }), 200

@app.route('/api/customers/<customer_id>', methods=['GET'])
def get_customer(customer_id):
    customers = load_customers()
    customer = next((c for c in customers if c['customer_id'] == customer_id), None)
    
    if customer:
        return jsonify(customer), 200
    else:
        return jsonify({"error": "Customer not found"}), 404
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)