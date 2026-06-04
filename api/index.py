from flask import Flask, render_template

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def index():
    return render_template('index.html', title='Home')

@app.route('/COCA')
def coca():
    return render_template('index.html', title='COCA')

@app.route('/COCA-ONE')
def coca_one():
    return render_template('index.html', title='COCA-ONE')

@app.route('/COCA-TWO')
def coca_two():
    return render_template('index.html', title='COCA-TWO')

@app.route('/COCA-THREE')
def coca_three():
    return render_template('index.html', title='COCA-THREE')

@app.route('/COCA-FOUR')
def coca_four():
    return render_template('index.html', title='COCA-FOUR')

@app.route('/COCA-FIVE')
def coca_five():
    return render_template('index.html', title='COCA-FIVE')

@app.route('/COCA-SIX')
def coca_six():
    return render_template('index.html', title='COCA-SIX')

@app.route('/COCA-SEVEN')
def coca_seven():
    return render_template('index.html', title='COCA-SEVEN')

if __name__ == '__main__':
    app.run(debug=True)
