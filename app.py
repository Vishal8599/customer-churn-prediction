import pickle

from flask import Flask, render_template, request

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))


@app.route('/')
def index():

    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    gender = int(request.form['gender'])
    senior = int(request.form['senior'])
    tenure = int(request.form['tenure'])
    monthlycharges = float(request.form['monthlycharges'])
    totalcharges = float(request.form['totalcharges'])

    input_data = [[
        gender,
        senior,
        tenure,
        monthlycharges,
        totalcharges
    ]]

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "Customer Will Churn"
    else:
        result = "Customer Will Not Churn"

    return render_template(
        'index.html',
        prediction=result
    )


if __name__ == '__main__':
    app.run(debug=True)