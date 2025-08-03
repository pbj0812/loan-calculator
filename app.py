# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_months_to_repay(loan_amount, annual_interest_rate, monthly_payment):
    months = 0
    balance = loan_amount
    monthly_interest_rate = annual_interest_rate / 12 / 100

    if monthly_payment <= balance * monthly_interest_rate:
        return -1

    while balance > 0:
        interest = balance * monthly_interest_rate
        principal = monthly_payment - interest
        balance -= principal
        months += 1

        if months > 1000:
            return -1

    return months

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    loan_amount = float(request.form['loan_amount'])
    annual_interest_rate = float(request.form['annual_interest_rate'])
    monthly_payment = float(request.form['monthly_payment'])

    months = calculate_months_to_repay(loan_amount, annual_interest_rate, monthly_payment)

    if months == -1:
        message = "이자보다 적은 금액을 갚고 있어서 대출 상환이 불가능합니다."
    else:
        message = f"총 상환에 걸리는 기간은 {months // 12}년 {months % 12}개월입니다."

    return render_template('result.html', message=message)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=10000)

