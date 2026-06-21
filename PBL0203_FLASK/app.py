from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/pbl0203')
def pbl0203():
    df = pd.read_csv('dataset/data.csv')
    data = df.head(10).values.tolist()
    columns = df.columns.tolist()

    return render_template('index.html', data=data, columns=columns)

if __name__ == '__main__':
    app.run(debug=True)