# Sistema web para una tienda de bicicletas

## Descripción

Aplicación web desarrollada para administrar una tienda de bicicletas.

El sistema permite registrar productos, clientes, ventas y órdenes de
mantenimiento. También incluye un panel administrativo con información
general de la tienda.

## Tecnologías utilizadas

- Python
- Flask
- PostgreSQL
- SQLAlchemy
- HTML5
- CSS3
- Visual Studio Code
- pgAdmin 4

## Programación orientada a objetos

La aplicación utiliza clases para representar las entidades principales:

- Producto
- Cliente
- Venta
- Mantenimiento

Estas clases heredan métodos de la clase ModeloBase, como guardar y eliminar
registros.

## Funcionalidades

- Registrar productos
- Editar productos
- Eliminar productos
- Controlar el stock
- Registrar clientes
- Editar clientes
- Eliminar clientes
- Registrar ventas
- Calcular el total de las ventas
- Reducir automáticamente el stock
- Registrar órdenes de mantenimiento
- Consultar el historial de ventas
- Visualizar un panel administrativo
- Almacenar la información en PostgreSQL

## Instalación

Crear y activar el entorno virtual:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1