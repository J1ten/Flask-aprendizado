from flask import *
app = Flask(__name__)

@app.route('/')
def cliente():
    return render_template('cliente.html')

@app.route('/success',methods = ['POST','GET'])
def mostrarData():
    if request.method == 'POST':
        result = request.form
        return render_template("resultadoData.html",result = result)

if __name__ == '__main__':
    app.run(debug = True)