from flask import Flask, render_template, request, redirect, url_for, session, flash
from inventario_gabcell import Inventario
import hashlib
from functools import wraps

app = Flask(__name__)
app.secret_key = 'clave_secreta_123'  # Necesario para sesiones

inventario = Inventario()

# Usuario y contraseña (ejemplo)
USUARIO = 'gabriel92'
CONTRASENA = hashlib.sha256('Danna.18'.encode()).hexdigest()

# Decorador para proteger rutas
def login_requerido(f):
    @wraps(f)
    def decorador(*args, **kwargs):
        if 'usuario' not in session:
            flash('Debes iniciar sesión primero', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorador

# Rutas
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = hashlib.sha256(request.form['contrasena'].encode()).hexdigest()
        if usuario == USUARIO and contrasena == CONTRASENA:
            session['usuario'] = usuario
            flash('¡Ingreso exitoso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('usuario', None)
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('login'))

@app.route('/')
@login_requerido
def index():
    return render_template("index.html")

@app.route('/inventario', methods=['GET', 'POST'])
@login_requerido
def inventario_page():
    if request.method == 'POST':
        nombre = request.form['nombre']
        cantidad = int(request.form['cantidad'])
        precio = float(request.form['precio'])
        inventario.agregar_producto(nombre, cantidad, precio)
        return redirect(url_for('inventario_page'))

    query = request.args.get('buscar')
    if query:
        productos = [p for p in inventario.mostrar_productos() if query.lower() in p.nombre.lower()]
    else:
        productos = inventario.mostrar_productos()
    return render_template('inventario.html', productos=productos, query=query)

@app.route('/actualizar_producto', methods=['POST'])
@login_requerido
def actualizar_producto():
    id_producto = int(request.form['id'])
    nombre = request.form['nombre']
    cantidad = int(request.form['cantidad'])
    precio = float(request.form['precio'])
    inventario.actualizar_producto(id_producto, nombre, cantidad, precio)
    return redirect(url_for('inventario_page'))

@app.route('/eliminar_producto/<int:id_producto>')
@login_requerido
def eliminar_producto(id_producto):
    inventario.eliminar_producto(id_producto)
    return redirect(url_for('inventario_page'))

@app.route('/productos')
@login_requerido
def productos():
    return render_template('productos.html')

@app.route('/nosotros')
@login_requerido
def nosotros():
    return render_template('nosotros.html')

@app.route('/contacto')
@login_requerido
def contacto():
    return render_template('contacto.html')

if __name__ == '__main__':
    app.run(debug=True)