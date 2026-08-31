from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


# ==================================================
# CLASE BASE
# ==================================================

class ModeloBase:

    def guardar(self):
        db.session.add(self)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()


# ==================================================
# PRODUCTO
# ==================================================

class Producto(db.Model, ModeloBase):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    categoria = db.Column(
        db.String(50),
        nullable=False
    )

    precio = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    ventas = db.relationship(
        "Venta",
        back_populates="producto_rel",
        foreign_keys="Venta.producto_id"
    )

    def tiene_stock(self, cantidad):
        return cantidad > 0 and self.stock >= cantidad

    def descontar_stock(self, cantidad):

        if cantidad <= 0:
            raise ValueError(
                "La cantidad debe ser mayor a cero"
            )

        if self.stock < cantidad:
            raise ValueError(
                "Stock insuficiente"
            )

        self.stock -= cantidad

    def __repr__(self):
        return f"<Producto {self.nombre}>"


# ==================================================
# CLIENTE
# ==================================================

class Cliente(db.Model, ModeloBase):
    __tablename__ = "clientes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    telefono = db.Column(
        db.String(20),
        nullable=False
    )

    correo = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    ventas = db.relationship(
        "Venta",
        back_populates="cliente_rel",
        foreign_keys="Venta.cliente_id"
    )

    mantenimientos = db.relationship(
        "Mantenimiento",
        back_populates="cliente_rel",
        foreign_keys="Mantenimiento.cliente_id"
    )

    def __repr__(self):
        return f"<Cliente {self.nombre}>"


# ==================================================
# VENTA
# ==================================================

class Venta(db.Model, ModeloBase):
    __tablename__ = "ventas"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Se mantienen para no romper la aplicación actual
    cliente = db.Column(
        db.String(100),
        nullable=False
    )

    producto = db.Column(
        db.String(100),
        nullable=False
    )

    cantidad = db.Column(
        db.Integer,
        nullable=False
    )

    total = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    fecha = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.now
    )

    # Claves foráneas
    cliente_id = db.Column(
        db.Integer,
        db.ForeignKey("clientes.id"),
        nullable=True
    )

    producto_id = db.Column(
        db.Integer,
        db.ForeignKey("productos.id"),
        nullable=True
    )

    cliente_rel = db.relationship(
        "Cliente",
        back_populates="ventas",
        foreign_keys=[cliente_id]
    )

    producto_rel = db.relationship(
        "Producto",
        back_populates="ventas",
        foreign_keys=[producto_id]
    )

    def calcular_total(self):

        if self.producto_rel:
            return (
                self.producto_rel.precio *
                self.cantidad
            )

        return self.total

    def __repr__(self):
        return f"<Venta {self.id}>"


# ==================================================
# MANTENIMIENTO
# ==================================================

class Mantenimiento(db.Model, ModeloBase):
    __tablename__ = "mantenimientos"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    cliente = db.Column(
        db.String(100),
        nullable=False
    )

    bicicleta = db.Column(
        db.String(100),
        nullable=False
    )

    descripcion = db.Column(
        db.String(200),
        nullable=False
    )

    estado = db.Column(
        db.String(30),
        nullable=False,
        default="Pendiente"
    )

    precio = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    cliente_id = db.Column(
        db.Integer,
        db.ForeignKey("clientes.id"),
        nullable=True
    )

    cliente_rel = db.relationship(
        "Cliente",
        back_populates="mantenimientos",
        foreign_keys=[cliente_id]
    )

    def cambiar_estado(self, nuevo_estado):

        estados_validos = [
            "Pendiente",
            "En proceso",
            "Finalizado",
            "Entregado"
        ]

        if nuevo_estado not in estados_validos:
            raise ValueError(
                "Estado de mantenimiento inválido"
            )

        self.estado = nuevo_estado

    def __repr__(self):
        return f"<Mantenimiento {self.bicicleta}>"