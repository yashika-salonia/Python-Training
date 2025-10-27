from flask import Flask, request, jsonify, render_template
app = Flask(__name__)
@app.route('/')
def home():
    # Render the frontend page
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """
    Expected JSON payload:
    {
        "operation": "add" | "subtract" | "multiply" | "divide",
        "num1": <number>,
        "num2": <number>
    }
    """
    data = request.get_json()
    # Validate request
    if not data or 'operation' not in data or 'num1' not in data or 'num2' not in data:
        return jsonify({"error": "Invalid input. Must include 'operation', 'num1', and 'num2'."}), 400
    operation = str(data['operation']).lower()
    # Convert inputs to float and handle conversion errors
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
    except (ValueError, TypeError):
        return jsonify({"error": "num1 and num2 must be numbers."}), 400
    # Perform operation
    if operation == 'add':
        result = num1 + num2
    elif operation == 'subtract':
        result = num1 - num2
    elif operation == 'multiply':
        result = num1 * num2
    elif operation == 'divide':
        if num2 == 0:
            return jsonify({"error": "Division by zero is not allowed."}), 400
        result = num1 / num2
    else:
        return jsonify({"error": "Invalid operation. Use add, subtract, multiply, or divide."}), 400
    return jsonify({
        "operation": operation,
        "num1": num1,
        "num2": num2,
        "result": result
    })

if __name__ == '__main__':
    # Enable debug for development
    app.run(debug=True)