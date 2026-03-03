from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello World!</h1>'

@app.route('/<nome>')
def saudacao(nome):
    return f'Olá {nome}'

@app.route('/soma/<n1>/<n2>')
def somar(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1} + {n2} = {n1 + n2}'
    except ValueError:
        return f'Apenas números!'

@app.route('/subtracao/<n1>/<n2>')
def subtrair(n1, n2):
    n1 = int(n1)
    n2 = int(n2)
    return f'{n1} - {n2} = {n1 - n2}'

@app.route('/multiplicacao/<n1>/<n2>')
def multiplicar(n1, n2):
    n1 = int(n1)
    n2 = int(n2)
    return f'{n1} * {n2} = {n1 * n2}'

@app.route('/divisao/<n1>/<n2>')
def dividir(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1} / {n2} = {n1 / n2}'
    except ValueError:
        return f'Apenas números!'
    except ZeroDivisionError:
        return f'Apenas números!'

@app.route('/identificar/<n1>')
def impar_par(n1):
    try:
        n1 = int(n1)
        result = n1 % 2
        if result == 0:
            return f'{n1} É par!'
        else:
            return f'{n1} É impar!'
    except ValueError:
        return f'Apenas numeros!'

if __name__ == '__main__':
    app.run(debug=True, port=5004)