from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from config import Config
from models import db, Producto, Cliente, Venta, Mantenimiento


# ==========================================
# CONFIGURACIÓN DE LA APLICACIÓN
# ==========================================

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


# Crear las tablas en PostgreSQL
with app.app_context():
    db.create_all()


# ==========================================
# PÁGINA PRINCIPAL
# ==========================================
@app.route("/")
def inicio():

    return redirect(url_for("panel"))

# ==========================================
# PRODUCTOS
# ==========================================

@app.route("/productos", methods=["GET", "POST"])
def productos():

    if request.method == "POST":

        nombre = request.form.get("nombre")
        categoria = request.form.get("categoria")
        precio = request.form.get("precio")
        stock = request.form.get("stock")

        nuevo_producto = Producto(
            nombre=nombre,
            categoria=categoria,
            precio=precio,
            stock=stock
        )

        nuevo_producto.guardar()

        flash(
            "Producto registrado correctamente.",
            "success"
        )

        return redirect(url_for("productos"))

    lista_productos = Producto.query.order_by(
        Producto.id.desc()
    ).all()

    return render_template(
        "productos.html",
        productos=lista_productos
    )


@app.route(
    "/productos/editar/<int:id>",
    methods=["GET", "POST"]
)
def editar_producto(id):

    producto = Producto.query.get_or_404(id)

    if request.method == "POST":

        producto.nombre = request.form.get("nombre")
        producto.categoria = request.form.get("categoria")
        producto.precio = request.form.get("precio")
        producto.stock = request.form.get("stock")

        db.session.commit()

        flash(
            "Producto actualizado correctamente.",
            "success"
        )

        return redirect(url_for("productos"))

    return render_template(
        "editar_producto.html",
        producto=producto
    )


@app.route(
    "/productos/eliminar/<int:id>",
    methods=["POST"]
)
def eliminar_producto(id):

    producto = Producto.query.get_or_404(id)

    producto.eliminar()

    flash(
        "Producto eliminado correctamente.",
        "success"
    )

    return redirect(url_for("productos"))


# ==========================================
# CLIENTES
# ==========================================

@app.route("/clientes", methods=["GET", "POST"])
def clientes():

    if request.method == "POST":

        nombre = request.form.get("nombre")
        telefono = request.form.get("telefono")
        correo = request.form.get("correo")

        correo_existente = Cliente.query.filter_by(
            correo=correo
        ).first()

        if correo_existente:

            flash(
                "Ya existe un cliente con ese correo.",
                "error"
            )

            return redirect(url_for("clientes"))

        nuevo_cliente = Cliente(
            nombre=nombre,
            telefono=telefono,
            correo=correo
        )

        nuevo_cliente.guardar()

        flash(
            "Cliente registrado correctamente.",
            "success"
        )

        return redirect(url_for("clientes"))

    lista_clientes = Cliente.query.order_by(
        Cliente.id.desc()
    ).all()

    return render_template(
        "clientes.html",
        clientes=lista_clientes
    )


@app.route(
    "/clientes/editar/<int:id>",
    methods=["GET", "POST"]
)
def editar_cliente(id):

    cliente = Cliente.query.get_or_404(id)

    if request.method == "POST":

        nombre = request.form.get("nombre")
        telefono = request.form.get("telefono")
        correo = request.form.get("correo")

        correo_existente = Cliente.query.filter(
            Cliente.correo == correo,
            Cliente.id != id
        ).first()

        if correo_existente:

            flash(
                "El correo ya pertenece a otro cliente.",
                "error"
            )

            return redirect(
                url_for(
                    "editar_cliente",
                    id=id
                )
            )

        cliente.nombre = nombre
        cliente.telefono = telefono
        cliente.correo = correo

        db.session.commit()

        flash(
            "Cliente actualizado correctamente.",
            "success"
        )

        return redirect(url_for("clientes"))

    return render_template(
        "editar_cliente.html",
        cliente=cliente
    )


@app.route(
    "/clientes/eliminar/<int:id>",
    methods=["POST"]
)
def eliminar_cliente(id):

    cliente = Cliente.query.get_or_404(id)

    cliente.eliminar()

    flash(
        "Cliente eliminado correctamente.",
        "success"
    )

    return redirect(url_for("clientes"))
# ==========================================
# VENTAS
# ==========================================

@app.route("/ventas", methods=["GET", "POST"])
def ventas():

    if request.method == "POST":

        cliente_id = request.form.get("cliente_id")
        producto_id = request.form.get("producto_id")
        cantidad_texto = request.form.get("cantidad")

        cliente = Cliente.query.get_or_404(cliente_id)
        producto = Producto.query.get_or_404(producto_id)

        try:
            cantidad = int(cantidad_texto)

        except (TypeError, ValueError):

            flash(
                "La cantidad ingresada no es válida.",
                "error"
            )

            return redirect(url_for("ventas"))

        if cantidad <= 0:

            flash(
                "La cantidad debe ser mayor que cero.",
                "error"
            )

            return redirect(url_for("ventas"))

        if producto.stock < cantidad:

            flash(
                "No existe suficiente stock.",
                "error"
            )

            return redirect(url_for("ventas"))

        
        nueva_venta = Venta(
           cliente=cliente.nombre,
           producto=producto.nombre,
           cantidad=cantidad,
           total=producto.precio * cantidad,
           cliente_id=cliente.id,
           producto_id=producto.id
)
        

        producto.stock = producto.stock - cantidad

        db.session.add(nueva_venta)
        db.session.commit()

        flash(
            "Venta registrada correctamente.",
            "success"
        )

        return redirect(url_for("ventas"))

    lista_clientes = Cliente.query.order_by(
        Cliente.nombre.asc()
    ).all()

    lista_productos = Producto.query.filter(
        Producto.stock > 0
    ).order_by(
        Producto.nombre.asc()
    ).all()

    lista_ventas = Venta.query.order_by(
        Venta.id.desc()
    ).all()

    return render_template(
        "ventas.html",
        clientes=lista_clientes,
        productos=lista_productos,
        ventas=lista_ventas
    )

# ==========================================
# MANTENIMIENTOS
# ==========================================

@app.route("/mantenimientos", methods=["GET", "POST"])
def mantenimientos():

    if request.method == "POST":

        cliente = request.form.get("cliente")
        bicicleta = request.form.get("bicicleta")
        descripcion = request.form.get("descripcion")
        estado = request.form.get("estado")
        precio = request.form.get("precio")

        nuevo_mantenimiento = Mantenimiento(
            cliente=cliente,
            bicicleta=bicicleta,
            descripcion=descripcion,
            estado=estado,
            precio=precio
        )

        nuevo_mantenimiento.guardar()

        flash(
            "Mantenimiento registrado correctamente.",
            "success"
        )

        return redirect(url_for("mantenimientos"))

    lista_mantenimientos = Mantenimiento.query.order_by(
        Mantenimiento.id.desc()
    ).all()

    return render_template(
        "mantenimientos.html",
        mantenimientos=lista_mantenimientos
    )

# ==========================================
# PANEL ADMINISTRATIVO
# ==========================================

@app.route("/panel")
def panel():

    total_productos = Producto.query.count()

    total_clientes = Cliente.query.count()

    total_ventas = Venta.query.count()

    total_mantenimientos = Mantenimiento.query.count()

    stock_total = db.session.query(
        db.func.coalesce(
            db.func.sum(Producto.stock),
            0
        )
    ).scalar()

    ingresos_ventas = db.session.query(
        db.func.coalesce(
            db.func.sum(Venta.total),
            0
        )
    ).scalar()

    mantenimientos_activos = Mantenimiento.query.filter(
        Mantenimiento.estado != "Entregado"
    ).count()

    return render_template(
        "panel.html",
        total_productos=total_productos,
        total_clientes=total_clientes,
        total_ventas=total_ventas,
        total_mantenimientos=total_mantenimientos,
        stock_total=stock_total,
        ingresos_ventas=ingresos_ventas,
        mantenimientos_activos=mantenimientos_activos
    )
# ==========================================
# INICIAR EL SERVIDOR
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)