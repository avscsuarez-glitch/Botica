from flask import Flask, render_template, request, redirect, url_for
from models import db, Producto
from datetime import datetime

app = Flask(__name__)

# -----------------------
# CONFIGURACIÓN BASE DE DATOS
# -----------------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///botica.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# -----------------------
# PÁGINA PRINCIPAL
# -----------------------
@app.route("/")
def inicio():
    return render_template("index.html")


# -----------------------
# LISTAR PRODUCTOS
# -----------------------
@app.route("/productos")
def listar_productos():
    productos = Producto.query.all()
    return render_template("productos_listar.html", productos=productos)


# -----------------------
# FORMULARIO NUEVO PRODUCTO
# -----------------------
@app.route("/productos/nuevo")
def nuevo_producto():
    return render_template("producto_nuevo.html")


# -----------------------
# GUARDAR NUEVO PRODUCTO
# -----------------------
@app.route("/productos/guardar", methods=["POST"])
def guardar_producto():
    nombre = request.form["nombre"]
    precio = float(request.form["precio"])
    stock = int(request.form["stock"])
    categoria = request.form["categoria"]

    fecha_str = request.form["fecha_vencimiento"]
    fecha_vencimiento = datetime.strptime(fecha_str, "%Y-%m-%d").date()

    nuevo = Producto(
        nombre=nombre,
        precio=precio,
        stock=stock,
        categoria=categoria,
        fecha_vencimiento=fecha_vencimiento
    )

    db.session.add(nuevo)
    db.session.commit()

    return redirect(url_for("listar_productos"))


# -----------------------
# FORMULARIO EDITAR PRODUCTO
# -----------------------
@app.route("/productos/editar/<int:id>")
def editar_producto(id):
    producto = Producto.query.get_or_404(id)
    return render_template("producto_editar.html", producto=producto)


# -----------------------
# ACTUALIZAR PRODUCTO
# -----------------------
@app.route("/productos/actualizar/<int:id>", methods=["POST"])
def actualizar_producto(id):
    producto = Producto.query.get_or_404(id)

    producto.nombre = request.form["nombre"]
    producto.precio = float(request.form["precio"])
    producto.stock = int(request.form["stock"])
    producto.categoria = request.form["categoria"]

    fecha_str = request.form["fecha_vencimiento"]
    producto.fecha_vencimiento = datetime.strptime(fecha_str, "%Y-%m-%d").date()

    db.session.commit()

    return redirect(url_for("listar_productos"))


# -----------------------
# ELIMINAR PRODUCTO
# -----------------------
@app.route("/productos/eliminar/<int:id>")
def eliminar_producto(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for("listar_productos"))


# -----------------------
# CREAR TABLAS SI NO EXISTEN
# -----------------------
with app.app_context():
    db.create_all()


# -----------------------
# EJECUTAR SERVIDOR
# -----------------------
if __name__ == "__main__":
    app.run(debug=True)
