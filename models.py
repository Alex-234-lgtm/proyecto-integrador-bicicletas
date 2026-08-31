from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


# Clase padre
class ModeloBase:
    def guardar(self):
        db.session.add(self)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()


# Clase Producto
class Producto(db.Model, ModeloBase):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)

    def __repr__(self):
        return f"<Producto {self.nombre}>"


# Clase Cliente
class Cliente(db.Model, ModeloBase):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    correo = db.Column(db.String(100), unique=True, nullable=False)

    def __repr__(self):
        return f"<Cliente {self.nombre}>"


# Clase Venta
class Venta(db.Model, ModeloBase):
    __tablename__ = "ventas"

    id = db.Column(db.Integer, primary_key=True)
    cliente = db.Column(db.String(100), nullable=False)
    producto = db.Column(db.String(100), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    total = db.Column(db.Numeric(10, 2), nullable=False)
    fecha = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.now
    )

    def __repr__(self):
        return f"<Venta {self.id}>"


# Clase Mantenimiento
class Mantenimiento(db.Model, ModeloBase):
    __tablename__ = "mantenimientos"

    id = db.Column(db.Integer, primary_key=True)
    cliente = db.Column(db.String(100), nullable=False)
    bicicleta = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200), nullable=False)
    estado = db.Column(db.String(30), nullable=False, default="Recibido")
    precio = db.Column(db.Numeric(10, 2), nullable=False)

    def __repr__(self):
        return f"<Mantenimiento {self.bicicleta}>"