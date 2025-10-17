from flask import Flask, render_template, request

app = Flask(__name__)

def get_bmi_category(bmi):
    """Calculates the category name and corresponding CSS class."""
    if bmi < 18.5:
        return "Underweight", "underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Normal", "normal"
    elif 25 <= bmi <= 29.9:
        return "Overweight", "overweight"
    else: 
        return "Obese", "obese"

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', bmi_value=None, category=None, category_class="result-placeholder")

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        height_cm = float(request.form.get('height'))
        weight_kg = float(request.form.get('weight'))

        if height_cm <= 0 or weight_kg <= 0:
            raise ValueError("Height and weight must be positive numbers.")

        height_m = height_cm / 100

        bmi = weight_kg / (height_m ** 2)
        
        bmi_value = round(bmi, 2)

        category_name, category_class = get_bmi_category(bmi)

        return render_template(
            'index.html', 
            bmi_value=bmi_value, 
            category=category_name, 
            category_class=category_class
        )

    except (ValueError, TypeError) as e:
        error_message = f"Error: {e}. Please enter valid, positive numbers."
        return render_template(
            'index.html', 
            bmi_value=None, 
            category=error_message, 
            category_class="obese" 
        )

if __name__ == '__main__':
    app.run(debug=True)