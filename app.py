# from flask import Flask, render_template, request, redirect, url_for, session
# from datetime import datetime

# app = Flask(__name__)
# app.secret_key = 'supersecretkey'

# ADMIN_USERNAME = "admin"
# ADMIN_PASSWORD = "password123"

# @app.route('/')
# def index():
#     return redirect(url_for('login'))

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
#             session['logged_in'] = True
#             return redirect(url_for('home'))
#         else:
#             return render_template('login.html', error="Invalid username or password")
#     return render_template('login.html')

# @app.route('/signup')
# def signup():
#     return render_template('signup.html')

# @app.route('/home')
# def home():
#     if not session.get('logged_in'):
#         return redirect(url_for('login'))
#     return render_template('home.html')

# # Financial Calculators
# @app.route('/calculator/loan_emi', methods=['GET', 'POST'])
# def loan_emi_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             principal = float(request.form['principal'])
#             rate = float(request.form['rate']) / 100 / 12
#             tenure = int(request.form['tenure']) * 12
#             if principal > 0 and rate > 0 and tenure > 0:
#                 emi = principal * rate * ((1 + rate) ** tenure) / (((1 + rate) ** tenure) - 1)
#                 result = f"Monthly EMI: ₹{emi:.2f}"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('loan_emi_calculator.html', result=result)

# @app.route('/calculator/interest', methods=['GET', 'POST'])
# def interest_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             principal = float(request.form['principal'])
#             rate = float(request.form['rate']) / 100
#             time = float(request.form['time'])
#             type_ = request.form['type']
#             if principal > 0 and rate > 0 and time > 0:
#                 if type_ == 'simple':
#                     interest = principal * rate * time
#                     result = f"Simple Interest: ₹{interest:.2f}"
#                 else:
#                     interest = principal * ((1 + rate) ** time - 1)
#                     result = f"Compound Interest: ₹{interest:.2f}"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('interest_calculator.html', result=result)

# @app.route('/calculator/sip', methods=['GET', 'POST'])
# def sip_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             monthly = float(request.form['monthly'])
#             rate = float(request.form['rate']) / 100 / 12
#             time = int(request.form['time']) * 12
#             if monthly > 0 and rate > 0 and time > 0:
#                 future = monthly * (((1 + rate) ** time - 1) / rate) * (1 + rate)
#                 result = f"Future Value: ₹{future:.2f}"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('sip_calculator.html', result=result)

# @app.route('/calculator/tax', methods=['GET', 'POST'])
# def tax_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             income = float(request.form['income'])
#             if income > 0:
#                 tax = 0
#                 if income > 1000000: tax += (income - 1000000) * 0.3
#                 if income > 500000: tax += (min(income, 1000000) - 500000) * 0.2
#                 if income > 250000: tax += (min(income, 500000) - 250000) * 0.1
#                 result = f"Tax Payable: ₹{tax:.2f}"
#             else:
#                 result = "Please enter positive income."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('tax_calculator.html', result=result)

# @app.route('/calculator/retirement', methods=['GET', 'POST'])
# def retirement_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             current = float(request.form['current'])
#             rate = float(request.form['rate']) / 100
#             years = float(request.form['years'])
#             if current > 0 and rate > 0 and years > 0:
#                 future = current * ((1 + rate) ** years)
#                 result = f"Retirement Corpus: ₹{future:.2f}"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('retirement_calculator.html', result=result)

# # Fitness and Health Calculators
# @app.route('/calculator/bmi', methods=['GET', 'POST'])
# def bmi_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             weight = float(request.form['weight'])
#             height = float(request.form['height']) / 100
#             if weight > 0 and height > 0:
#                 bmi = weight / (height ** 2)
#                 category = "Underweight" if bmi < 18.5 else "Normal" if bmi < 25 else "Overweight" if bmi < 30 else "Obese"
#                 result = f"BMI: {bmi:.2f} ({category})"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('bmi_calculator.html', result=result)

# @app.route('/calculator/bmr', methods=['GET', 'POST'])
# def bmr_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             weight = float(request.form['weight'])
#             height = float(request.form['height'])
#             age = float(request.form['age'])
#             gender = request.form['gender']
#             if weight > 0 and height > 0 and age > 0:
#                 if gender == 'male':
#                     bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
#                 else:
#                     bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
#                 result = f"BMR: {bmr:.2f} calories/day"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('bmr_calculator.html', result=result)

# @app.route('/calculator/calorie', methods=['GET', 'POST'])
# def calorie_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             bmr = float(request.form['bmr'])
#             activity = float(request.form['activity'])
#             if bmr > 0 and activity >= 1.2:
#                 calories = bmr * activity
#                 result = f"Daily Calories: {calories:.2f} calories"
#             else:
#                 result = "Please enter valid BMR and activity level (1.2+)."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('calorie_calculator.html', result=result)

# @app.route('/calculator/ideal_weight', methods=['GET', 'POST'])
# def ideal_weight_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             height = float(request.form['height']) / 100
#             gender = request.form['gender']
#             if height > 0:
#                 if gender == 'male':
#                     ideal = 50 + 2.3 * ((height * 100 - 152) / 2.54)
#                 else:
#                     ideal = 45.5 + 2.3 * ((height * 100 - 152) / 2.54)
#                 result = f"Ideal Weight: {ideal:.2f} kg"
#             else:
#                 result = "Please enter positive height."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('ideal_weight_calculator.html', result=result)

# @app.route('/calculator/heart_rate', methods=['GET', 'POST'])
# def heart_rate_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             age = float(request.form['age'])
#             if age > 0:
#                 max_hr = 220 - age
#                 target = (max_hr * 0.7, max_hr * 0.85)
#                 result = f"Target Heart Rate: {target[0]:.0f} - {target[1]:.0f} bpm"
#             else:
#                 result = "Please enter positive age."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('heart_rate_calculator.html', result=result)

# # Math Calculators
# @app.route('/calculator/percentage', methods=['GET', 'POST'])
# def percentage_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             value = float(request.form['value'])
#             percentage = float(request.form['percentage'])
#             operation = request.form['operation']
#             if value >= 0 and percentage >= 0:
#                 if operation == "increase":
#                     result_value = value + (value * percentage / 100)
#                     result = f"{value} increased by {percentage}% = {result_value:.2f}"
#                 else:
#                     result_value = value - (value * percentage / 100)
#                     result = f"{value} decreased by {percentage}% = {result_value:.2f}"
#             else:
#                 result = "Please enter non-negative values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('percentage_calculator.html', result=result)

# @app.route('/calculator/algebra', methods=['GET', 'POST'])
# def algebra_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             a = float(request.form['a'])
#             b = float(request.form['b'])
#             if a != 0:
#                 x = -b / a
#                 result = f"Solution: x = {x:.2f}"
#             else:
#                 result = "Invalid equation (a cannot be 0)."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('algebra_calculator.html', result=result)

# @app.route('/calculator/scientific', methods=['GET', 'POST'])
# def scientific_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             num = float(request.form['num'])
#             operation = request.form['operation']
#             if operation == 'sqrt':
#                 result = f"Square Root: {num ** 0.5:.2f}"
#             elif operation == 'log':
#                 result = f"Log (base 10): {pow(10, num):.2f}"
#             else:
#                 result = "Operation not supported."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('scientific_calculator.html', result=result)

# @app.route('/calculator/area_volume', methods=['GET', 'POST'])
# def area_volume_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             shape = request.form['shape']
#             if shape == 'circle':
#                 radius = float(request.form['radius'])
#                 if radius > 0:
#                     area = 3.1416 * radius ** 2
#                     result = f"Area of Circle: {area:.2f} sq units"
#             elif shape == 'cube':
#                 side = float(request.form['side'])
#                 if side > 0:
#                     volume = side ** 3
#                     result = f"Volume of Cube: {volume:.2f} cu units"
#             else:
#                 result = "Invalid shape."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('area_volume_calculator.html', result=result)

# @app.route('/calculator/unit', methods=['GET', 'POST'])
# def unit_converter():
#     result = None
#     if request.method == 'POST':
#         try:
#             value = float(request.form['value'])
#             from_unit = request.form['from_unit']
#             to_unit = request.form['to_unit']
#             if from_unit == 'cm' and to_unit == 'inch':
#                 result = f"{value} cm = {value / 2.54:.2f} inches"
#             elif from_unit == 'inch' and to_unit == 'cm':
#                 result = f"{value} inches = {value * 2.54:.2f} cm"
#             else:
#                 result = "Conversion not supported."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('unit_converter.html', result=result)

# # Other Calculators
# @app.route('/calculator/date', methods=['GET', 'POST'])
# def date_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             start = request.form['start'].split('-')
#             end = request.form['end'].split('-')
#             start_date = [int(x) for x in start]
#             end_date = [int(x) for x in end]
#             if all(x > 0 for x in start_date + end_date):
#                 days = (end_date[0] - start_date[0]) * 365 + (end_date[1] - start_date[1]) * 30 + (end_date[2] - start_date[2])
#                 result = f"Days between: {abs(days)} days"
#             else:
#                 result = "Please enter valid dates (YYYY-MM-DD)."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('date_calculator.html', result=result)

# @app.route('/calculator/age', methods=['GET', 'POST'])
# def age_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             dob = request.form['dob'].split('-')
#             dob_date = [int(x) for x in dob]
#             today = datetime.now()
#             if all(x > 0 for x in dob_date) and dob_date[0] <= today.year:
#                 age = today.year - dob_date[0] - ((today.month, today.day) < (dob_date[1], dob_date[2]))
#                 result = f"Age: {age} years"
#             else:
#                 result = "Please enter valid DOB (YYYY-MM-DD)."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('age_calculator.html', result=result)

# @app.route('/calculator/time_zone', methods=['GET', 'POST'])
# def time_zone_converter():
#     result = None
#     if request.method == 'POST':
#         try:
#             time = float(request.form['time'])
#             from_tz = float(request.form['from_tz'])
#             to_tz = float(request.form['to_tz'])
#             if -12 <= from_tz <= 14 and -12 <= to_tz <= 14:
#                 diff = to_tz - from_tz
#                 new_time = time + diff
#                 result = f"Converted Time: {new_time:.0f}:00 (24h format)"
#             else:
#                 result = "Please enter valid time zones (-12 to 14)."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('time_zone_converter.html', result=result)

# @app.route('/calculator/fuel_cost', methods=['GET', 'POST'])
# def fuel_cost_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             distance = float(request.form['distance'])
#             mpg = float(request.form['mpg'])
#             price = float(request.form['price'])
#             if distance > 0 and mpg > 0 and price > 0:
#                 cost = (distance / mpg) * price
#                 result = f"Fuel Cost: ₹{cost:.2f}"
#             else:
#                 result = "Please enter positive values."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('fuel_cost_calculator.html', result=result)

# @app.route('/calculator/speed_distance_time', methods=['GET', 'POST'])
# def speed_distance_time_calculator():
#     result = None
#     if request.method == 'POST':
#         try:
#             known = request.form['known']
#             if known == 'speed':
#                 distance = float(request.form['distance'])
#                 time = float(request.form['time'])
#                 if distance > 0 and time > 0:
#                     speed = distance / time
#                     result = f"Speed: {speed:.2f} units/hour"
#             elif known == 'distance':
#                 speed = float(request.form['speed'])
#                 time = float(request.form['time'])
#                 if speed > 0 and time > 0:
#                     distance = speed * time
#                     result = f"Distance: {distance:.2f} units"
#             elif known == 'time':
#                 speed = float(request.form['speed'])
#                 distance = float(request.form['distance'])
#                 if speed > 0 and distance > 0:
#                     time = distance / speed
#                     result = f"Time: {time:.2f} hours"
#             else:
#                 result = "Please select a valid option."
#         except ValueError:
#             result = "Invalid input."
#     return render_template('speed_distance_time_calculator.html', result=result)

# @app.route('/logout')
# def logout():
#     session.pop('logged_in', None)
#     return redirect(url_for('login'))

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'supersecretkey'

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "password123"

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid username or password")
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/home')
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('home.html')

# Financial Calculators
@app.route('/calculator/loan_emi', methods=['GET', 'POST'])
def loan_emi_calculator():
    result = None
    if request.method == 'POST':
        try:
            principal = float(request.form['principal'])
            rate = float(request.form['rate']) / 100 / 12
            tenure = int(request.form['tenure']) * 12
            if principal > 0 and rate > 0 and tenure > 0:
                emi = principal * rate * ((1 + rate) ** tenure) / (((1 + rate) ** tenure) - 1)
                result = f"Monthly EMI: ₹{emi:.2f}"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('loan_emi_calculator.html', result=result)

@app.route('/calculator/interest', methods=['GET', 'POST'])
def interest_calculator():
    result = None
    if request.method == 'POST':
        try:
            principal = float(request.form['principal'])
            rate = float(request.form['rate']) / 100
            time = float(request.form['time'])
            type_ = request.form['type']
            if principal > 0 and rate > 0 and time > 0:
                if type_ == 'simple':
                    interest = principal * rate * time
                    result = f"Simple Interest: ₹{interest:.2f}"
                else:
                    interest = principal * ((1 + rate) ** time - 1)
                    result = f"Compound Interest: ₹{interest:.2f}"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('interest_calculator.html', result=result)

@app.route('/calculator/sip', methods=['GET', 'POST'])
def sip_calculator():
    result = None
    if request.method == 'POST':
        try:
            monthly = float(request.form['monthly'])
            rate = float(request.form['rate']) / 100 / 12
            time = int(request.form['time']) * 12
            if monthly > 0 and rate > 0 and time > 0:
                future = monthly * (((1 + rate) ** time - 1) / rate) * (1 + rate)
                result = f"Future Value: ₹{future:.2f}"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('sip_calculator.html', result=result)

@app.route('/calculator/tax', methods=['GET', 'POST'])
def tax_calculator():
    result = None
    if request.method == 'POST':
        try:
            income = float(request.form['income'])
            if income > 0:
                tax = 0
                if income > 1000000: tax += (income - 1000000) * 0.3
                if income > 500000: tax += (min(income, 1000000) - 500000) * 0.2
                if income > 250000: tax += (min(income, 500000) - 250000) * 0.1
                result = f"Tax Payable: ₹{tax:.2f}"
            else:
                result = "Please enter positive income."
        except ValueError:
            result = "Invalid input."
    return render_template('tax_calculator.html', result=result)

@app.route('/calculator/retirement', methods=['GET', 'POST'])
def retirement_calculator():
    result = None
    if request.method == 'POST':
        try:
            current = float(request.form['current'])
            rate = float(request.form['rate']) / 100
            years = float(request.form['years'])
            if current > 0 and rate > 0 and years > 0:
                future = current * ((1 + rate) ** years)
                result = f"Retirement Corpus: ₹{future:.2f}"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('retirement_calculator.html', result=result)

# Fitness and Health Calculators
@app.route('/calculator/bmi', methods=['GET', 'POST'])
def bmi_calculator():
    result = None
    if request.method == 'POST':
        try:
            weight = float(request.form['weight'])
            height = float(request.form['height']) / 100
            if weight > 0 and height > 0:
                bmi = weight / (height ** 2)
                category = "Underweight" if bmi < 18.5 else "Normal" if bmi < 25 else "Overweight" if bmi < 30 else "Obese"
                result = f"BMI: {bmi:.2f} ({category})"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('bmi_calculator.html', result=result)

@app.route('/calculator/bmr', methods=['GET', 'POST'])
def bmr_calculator():
    result = None
    if request.method == 'POST':
        try:
            weight = float(request.form['weight'])
            height = float(request.form['height'])
            age = float(request.form['age'])
            gender = request.form['gender']
            if weight > 0 and height > 0 and age > 0:
                if gender == 'male':
                    bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
                else:
                    bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
                result = f"BMR: {bmr:.2f} calories/day"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('bmr_calculator.html', result=result)

@app.route('/calculator/calorie', methods=['GET', 'POST'])
def calorie_calculator():
    result = None
    if request.method == 'POST':
        try:
            bmr = float(request.form['bmr'])
            activity = float(request.form['activity'])
            if bmr > 0 and activity >= 1.2:
                calories = bmr * activity
                result = f"Daily Calories: {calories:.2f} calories"
            else:
                result = "Please enter valid BMR and activity level (1.2+)."
        except ValueError:
            result = "Invalid input."
    return render_template('calorie_calculator.html', result=result)

@app.route('/calculator/ideal_weight', methods=['GET', 'POST'])
def ideal_weight_calculator():
    result = None
    if request.method == 'POST':
        try:
            height = float(request.form['height']) / 100
            gender = request.form['gender']
            if height > 0:
                if gender == 'male':
                    ideal = 50 + 2.3 * ((height * 100 - 152) / 2.54)
                else:
                    ideal = 45.5 + 2.3 * ((height * 100 - 152) / 2.54)
                result = f"Ideal Weight: {ideal:.2f} kg"
            else:
                result = "Please enter positive height."
        except ValueError:
            result = "Invalid input."
    return render_template('ideal_weight_calculator.html', result=result)

@app.route('/calculator/heart_rate', methods=['GET', 'POST'])
def heart_rate_calculator():
    result = None
    if request.method == 'POST':
        try:
            age = float(request.form['age'])
            if age > 0:
                max_hr = 220 - age
                target = (max_hr * 0.7, max_hr * 0.85)
                result = f"Target Heart Rate: {target[0]:.0f} - {target[1]:.0f} bpm"
            else:
                result = "Please enter positive age."
        except ValueError:
            result = "Invalid input."
    return render_template('heart_rate_calculator.html', result=result)

# Math Calculators
@app.route('/calculator/percentage', methods=['GET', 'POST'])
def percentage_calculator():
    result = None
    if request.method == 'POST':
        try:
            value = float(request.form['value'])
            percentage = float(request.form['percentage'])
            operation = request.form['operation']
            if value >= 0 and percentage >= 0:
                if operation == "increase":
                    result_value = value + (value * percentage / 100)
                    result = f"{value} increased by {percentage}% = {result_value:.2f}"
                else:
                    result_value = value - (value * percentage / 100)
                    result = f"{value} decreased by {percentage}% = {result_value:.2f}"
            else:
                result = "Please enter non-negative values."
        except ValueError:
            result = "Invalid input."
    return render_template('percentage_calculator.html', result=result)

@app.route('/calculator/algebra', methods=['GET', 'POST'])
def algebra_calculator():
    result = None
    if request.method == 'POST':
        try:
            a = float(request.form['a'])
            b = float(request.form['b'])
            if a != 0:
                x = -b / a
                result = f"Solution: x = {x:.2f}"
            else:
                result = "Invalid equation (a cannot be 0)."
        except ValueError:
            result = "Invalid input."
    return render_template('algebra_calculator.html', result=result)

@app.route('/calculator/scientific', methods=['GET', 'POST'])
def scientific_calculator():
    result = None
    if request.method == 'POST':
        try:
            num = float(request.form['num'])
            operation = request.form['operation']
            if operation == 'sqrt':
                result = f"Square Root: {num ** 0.5:.2f}"
            elif operation == 'log':
                result = f"Log (base 10): {pow(10, num):.2f}"
            else:
                result = "Operation not supported."
        except ValueError:
            result = "Invalid input."
    return render_template('scientific_calculator.html', result=result)

@app.route('/calculator/area_volume', methods=['GET', 'POST'])
def area_volume_calculator():
    result = None
    shape = request.form.get('shape') if request.method == 'POST' else None
    if request.method == 'POST':
        try:
            if not shape:
                result = "Please select a shape first."
            elif shape == 'circle':
                radius = float(request.form.get('radius', 0))
                if radius > 0:
                    area = 3.1416 * radius ** 2
                    result = f"Area of Circle: {area:.2f} sq units"
                else:
                    result = "Please enter a positive radius."
            elif shape == 'cube':
                side = float(request.form.get('side', 0))
                if side > 0:
                    volume = side ** 3
                    result = f"Volume of Cube: {volume:.2f} cu units"
                else:
                    result = "Please enter a positive side length."
        except ValueError:
            result = "Invalid input. Please enter a valid number."
    return render_template('area_volume_calculator.html', result=result, shape=shape)

# Other Calculators
@app.route('/calculator/date', methods=['GET', 'POST'])
def date_calculator():
    result = None
    if request.method == 'POST':
        try:
            start = request.form['start'].split('-')
            end = request.form['end'].split('-')
            start_date = [int(x) for x in start]
            end_date = [int(x) for x in end]
            if all(x > 0 for x in start_date + end_date):
                days = (end_date[0] - start_date[0]) * 365 + (end_date[1] - start_date[1]) * 30 + (end_date[2] - start_date[2])
                result = f"Days between: {abs(days)} days"
            else:
                result = "Please enter valid dates (YYYY-MM-DD)."
        except ValueError:
            result = "Invalid input."
    return render_template('date_calculator.html', result=result)

@app.route('/calculator/age', methods=['GET', 'POST'])
def age_calculator():
    result = None
    if request.method == 'POST':
        try:
            dob = request.form['dob'].split('-')
            dob_date = [int(x) for x in dob]
            today = datetime.now()
            if all(x > 0 for x in dob_date) and dob_date[0] <= today.year:
                age = today.year - dob_date[0] - ((today.month, today.day) < (dob_date[1], dob_date[2]))
                result = f"Age: {age} years"
            else:
                result = "Please enter valid DOB (YYYY-MM-DD)."
        except ValueError:
            result = "Invalid input."
    return render_template('age_calculator.html', result=result)

@app.route('/calculator/time_zone', methods=['GET', 'POST'])
def time_zone_converter():
    result = None
    if request.method == 'POST':
        try:
            time = float(request.form['time'])
            from_tz = float(request.form['from_tz'])
            to_tz = float(request.form['to_tz'])
            if -12 <= from_tz <= 14 and -12 <= to_tz <= 14:
                diff = to_tz - from_tz
                new_time = time + diff
                result = f"Converted Time: {new_time:.0f}:00 (24h format)"
            else:
                result = "Please enter valid time zones (-12 to 14)."
        except ValueError:
            result = "Invalid input."
    return render_template('time_zone_converter.html', result=result)

@app.route('/calculator/fuel_cost', methods=['GET', 'POST'])
def fuel_cost_calculator():
    result = None
    if request.method == 'POST':
        try:
            distance = float(request.form['distance'])
            mpg = float(request.form['mpg'])
            price = float(request.form['price'])
            if distance > 0 and mpg > 0 and price > 0:
                cost = (distance / mpg) * price
                result = f"Fuel Cost: ₹{cost:.2f}"
            else:
                result = "Please enter positive values."
        except ValueError:
            result = "Invalid input."
    return render_template('fuel_cost_calculator.html', result=result)

@app.route('/calculator/speed_distance_time', methods=['GET', 'POST'])
def speed_distance_time_calculator():
    result = None
    if request.method == 'POST':
        try:
            known = request.form['known']
            if known == 'speed':
                distance = float(request.form['distance'])
                time = float(request.form['time'])
                if distance > 0 and time > 0:
                    speed = distance / time
                    result = f"Speed: {speed:.2f} units/hour"
            elif known == 'distance':
                speed = float(request.form['speed'])
                time = float(request.form['time'])
                if speed > 0 and time > 0:
                    distance = speed * time
                    result = f"Distance: {distance:.2f} units"
            elif known == 'time':
                speed = float(request.form['speed'])
                distance = float(request.form['distance'])
                if speed > 0 and distance > 0:
                    time = distance / speed
                    result = f"Time: {time:.2f} hours"
            else:
                result = "Please select a valid option."
        except ValueError:
            result = "Invalid input."
    return render_template('speed_distance_time_calculator.html', result=result)

@app.route('/calculator/unit', methods=['GET', 'POST'])
def unit_converter():
    result = None
    if request.method == 'POST':
        try:
            value = float(request.form.get('value', 0))
            from_unit = request.form.get('from_unit', 'cm')
            to_unit = request.form.get('to_unit', 'inch')
            if value >= 0:
                if from_unit == 'cm' and to_unit == 'inch':
                    result = f"{value} cm = {value / 2.54:.2f} inches"
                elif from_unit == 'inch' and to_unit == 'cm':
                    result = f"{value} inches = {value * 2.54:.2f} cm"
                else:
                    result = "Conversion not supported."
            else:
                result = "Please enter a non-negative value."
        except ValueError:
            result = "Invalid input."
    return render_template('unit_converter.html', result=result)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)

