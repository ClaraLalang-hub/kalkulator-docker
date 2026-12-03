from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Kalkulator Sederhana - Docker</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f6f9; text-align: center; padding-top: 50px; }
        .calculator { background: white; width: 300px; margin: 0 auto; padding: 20px; border-radius: 8px; box-shadow: 0px 0px 10px rgba(0,0,0,0.1); }
        input, select, button { width: 100%; padding: 10px; margin: 8px 0; box-sizing: border-box; }
        button { background-color: #3498db; color: white; border: none; border-radius: 4px; font-weight: bold; cursor: pointer; }
        button:hover { background-color: #2980b9; }
        .result { margin-top: 15px; font-size: 18px; color: #2c3e50; font-weight: bold; }
    </style>
</head>
<body>
    <div class="calculator">
        <h2>Kalkulator Docker</h2>
        <form method="POST">
            <input type="number" step="any" name="num1" placeholder="Angka Pertama" required value="{{ num1 if num1 is not none else '' }}">
            <select name="operation">
                <option value="add" {% if op == 'add' %}selected{% endif %}>Tambah (+)</option>
                <option value="subtract" {% if op == 'subtract' %}selected{% endif %}>Kurang (-)</option>
                <option value="multiply" {% if op == 'multiply' %}selected{% endif %}>Kali (×)</option>
                <option value="divide" {% if op == 'divide' %}selected{% endif %}>Bagi (÷)</option>
            </select>
            <input type="number" step="any" name="num2" placeholder="Angka Kedua" required value="{{ num2 if num2 is not none else '' }}">
            <button type="submit">Hitung</button>
        </form>
        {% if result is not none %}
            <div class="result">Hasil: {{ result }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None
    num1 = None
    num2 = None
    op = "add"
    
    if request.method == "POST":
        try:
            num1 = float(request.form.get("num1"))
            num2 = float(request.form.get("num2"))
            op = request.form.get("operation")
            
            if op == "add":
                result = num1 + num2
            elif op == "subtract":
                result = num1 - num2
            elif op == "multiply":
                result = num1 * num2
            elif op == "divide":
                result = num1 / num2 if num2 != 0 else "Error: Pembagian dengan nol"
        except ValueError:
            result = "Error: Masukan angka tidak valid"
            
    return render_template_string(HTML_PAGE, result=result, num1=num1, num2=num2, op=op)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)