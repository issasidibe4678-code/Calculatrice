from flask import Flask, render_template, request, jsonify
import numpy as np
from scipy import integrate, optimize
from sympy import symbols, diff, integrate as sym_integrate, sympify, Matrix, sin, cos, tan, log, exp, sqrt
import json

app = Flask(__name__)

class CalculatriceScientifique:
    def __init__(self):
        self.x = symbols('x')
    
    # Fonctions trigonométriques
    @staticmethod
    def sin(value):
        return float(np.sin(np.radians(value)))
    
    @staticmethod
    def cos(value):
        return float(np.cos(np.radians(value)))
    
    @staticmethod
    def tan(value):
        return float(np.tan(np.radians(value)))
    
    # Fonctions logarithmiques et exponentielles
    @staticmethod
    def log(value, base=10):
        return float(np.log(value) / np.log(base))
    
    @staticmethod
    def ln(value):
        return float(np.log(value))
    
    @staticmethod
    def exp(value):
        return float(np.exp(value))
    
    # Fonction racine carrée
    @staticmethod
    def sqrt(value):
        return float(np.sqrt(value))
    
    # Factorielle
    @staticmethod
    def factorial(n):
        if n < 0:
            return "Erreur: factorielle d'un nombre négatif"
        return int(np.math.factorial(int(n)))
    
    # Opérations sur les matrices
    @staticmethod
    def matrix_add(matrix1, matrix2):
        try:
            m1 = np.array(matrix1)
            m2 = np.array(matrix2)
            result = np.add(m1, m2)
            return result.tolist()
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    @staticmethod
    def matrix_multiply(matrix1, matrix2):
        try:
            m1 = np.array(matrix1)
            m2 = np.array(matrix2)
            result = np.matmul(m1, m2)
            return result.tolist()
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    @staticmethod
    def matrix_transpose(matrix):
        try:
            m = np.array(matrix)
            result = np.transpose(m)
            return result.tolist()
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    @staticmethod
    def matrix_determinant(matrix):
        try:
            m = np.array(matrix)
            result = float(np.linalg.det(m))
            return result
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    @staticmethod
    def matrix_inverse(matrix):
        try:
            m = np.array(matrix)
            result = np.linalg.inv(m)
            return result.tolist()
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    # Dérivée
    def derivative(self, expression, variable='x'):
        try:
            expr = sympify(expression)
            result = diff(expr, self.x)
            return str(result)
        except Exception as e:
            return f"Erreur: {str(e)}"
    
    # Intégrale
    def integral(self, expression, variable='x', limit_inf=None, limit_sup=None):
        try:
            expr = sympify(expression)
            if limit_inf is not None and limit_sup is not None:
                # Intégrale définie
                result = sym_integrate(expr, (self.x, limit_inf, limit_sup))
                return str(result)
            else:
                # Intégrale indéfinie
                result = sym_integrate(expr, self.x)
                return str(result)
        except Exception as e:
            return f"Erreur: {str(e)}"

calc = CalculatriceScientifique()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/trigonometrique', methods=['POST'])
def trigonometrique():
    data = request.json
    operation = data.get('operation')
    value = float(data.get('value'))
    
    if operation == 'sin':
        result = calc.sin(value)
    elif operation == 'cos':
        result = calc.cos(value)
    elif operation == 'tan':
        result = calc.tan(value)
    else:
        result = "Opération inconnue"
    
    return jsonify({'result': result})

@app.route('/api/logarithm', methods=['POST'])
def logarithm():
    data = request.json
    operation = data.get('operation')
    value = float(data.get('value'))
    base = data.get('base', 10)
    
    if operation == 'log':
        result = calc.log(value, float(base))
    elif operation == 'ln':
        result = calc.ln(value)
    elif operation == 'exp':
        result = calc.exp(value)
    else:
        result = "Opération inconnue"
    
    return jsonify({'result': result})

@app.route('/api/sqrt', methods=['POST'])
def sqrt_calc():
    data = request.json
    value = float(data.get('value'))
    result = calc.sqrt(value)
    return jsonify({'result': result})

@app.route('/api/factorial', methods=['POST'])
def factorial():
    data = request.json
    value = int(data.get('value'))
    result = calc.factorial(value)
    return jsonify({'result': result})

@app.route('/api/matrix/add', methods=['POST'])
def matrix_add():
    data = request.json
    result = calc.matrix_add(data.get('matrix1'), data.get('matrix2'))
    return jsonify({'result': result})

@app.route('/api/matrix/multiply', methods=['POST'])
def matrix_mult():
    data = request.json
    result = calc.matrix_multiply(data.get('matrix1'), data.get('matrix2'))
    return jsonify({'result': result})

@app.route('/api/matrix/transpose', methods=['POST'])
def matrix_trans():
    data = request.json
    result = calc.matrix_transpose(data.get('matrix'))
    return jsonify({'result': result})

@app.route('/api/matrix/determinant', methods=['POST'])
def matrix_det():
    data = request.json
    result = calc.matrix_determinant(data.get('matrix'))
    return jsonify({'result': result})

@app.route('/api/matrix/inverse', methods=['POST'])
def matrix_inv():
    data = request.json
    result = calc.matrix_inverse(data.get('matrix'))
    return jsonify({'result': result})

@app.route('/api/derivative', methods=['POST'])
def derivative():
    data = request.json
    expression = data.get('expression')
    result = calc.derivative(expression)
    return jsonify({'result': result})

@app.route('/api/integral', methods=['POST'])
def integral():
    data = request.json
    expression = data.get('expression')
    limit_inf = data.get('limit_inf')
    limit_sup = data.get('limit_sup')
    result = calc.integral(expression, limit_inf=limit_inf, limit_sup=limit_sup)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)