from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = ""

    if request.method == 'POST':
        first = request.form['first']
        second = request.form['second']
        operator = request.form['operator']

        try:
            first = float(first)
            second = float(second)

            if operator == '+':
                result = first + second
            elif operator == '-':
                result = first - second
            elif operator == '*':
                result = first * second
            elif operator == '/':
                result = first / second
            else:
                result = "Invalid Operator"

        except:
            result = "Error"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)