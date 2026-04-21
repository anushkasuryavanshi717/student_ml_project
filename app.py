import matplotlib
matplotlib.use('Agg')   # non-GUI backend
import matplotlib.pyplot as plt
from flask import Flask, render_template, request
from model import predict_result
from email_utils import send_email
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    hours = float(request.form['hours'])
    attendance = float(request.form['attendance'])
    previous_marks = float(request.form['previous_marks'])
    assignments = float(request.form['assignments'])
    sleep_hours = float(request.form['sleep_hours'])
    email = request.form['email']

    result = predict_result(hours, attendance, previous_marks, assignments, sleep_hours)

    # Graph
    plt.bar(['Result'], [result])
    plt.savefig("static/graph.png")
    plt.close()

    # Send Email
    send_email(email, result)

    return render_template('result.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
    