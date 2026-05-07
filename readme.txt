Repositorio
https://github.com/konaggro/ecommerce-m4.git

Módulo 4
Ecommerce en Consola (Python)

Descripción del proyecto

Este portafolio consiste en una aplicación de ecommerce que se ejecuta en consola, desarrollada en Python utilizando Programación Orientada a Objetos (POO).

La aplicación permite gestionar un catálogo de productos y simular un proceso de compra dentro de la consola, utilizando dos tipos de usuarios: Admin y Cliente.

--------------------------------------------------

Funcionalidades

Rol Admin
- Ver catálogo de productos.
- Agregar nuevos productos.
- Actualizar productos existentes.
- Eliminar productos.
- Guardar catálogo en archivo .txt.

Rol Cliente
- Ver catálogo de productos.
- Buscar productos por nombre o categoría.
- Agregar productos al carrito.
- Ver carrito con detalle y total.
- Confirmar compra.
- Guardar compra en archivo .txt.
- Vaciar el carrito después de la compra.

--------------------------------------------------

Estructura del proyecto

El sistema funciona utilizando las siguientes clases:

- Producto:
  Representa un producto del catálogo.

- Catalogo:
  Gestiona la colección de productos.

- Carrito:
  Almacena los productos seleccionados por el cliente.

- Usuario:
  Clase base para los usuarios del sistema.

- Admin:
  Hereda de Usuario y administra el catálogo.

- Cliente:
  Hereda de Usuario y realiza compras.

--------------------------------------------------

Tecnologías utilizadas

- Python 3.13.7
- Programación Orientada a Objetos (POO)
- Manejo de archivos (.txt)
- Manejo de excepciones
- Manejo de errores

--------------------------------------------------

Manejo de errores

El sistema incluye control de errores mediante try/except, incluyendo:

- Validación de ID de producto.
- Validación de cantidades.
- Manejo de errores de archivos.
- Excepción personalizada:
  ProductoNoEncontradoError.

--------------------------------------------------

Cómo ejecutar el programa

1. Abrir la terminal en la carpeta del proyecto.
2. Ejecutar el siguiente comando:

python ecommerce_m4.py

3. Seleccionar el rol:
- admin
- cliente

4. Navegar por el menú según corresponda.

--------------------------------------------------

Archivos generados

- catalogo.txt
  Guarda productos del catálogo (ADMIN).

- ordenes.txt
  Guarda el historial de compras (CLIENTE).

--------------------------------------------------

Conceptos aplicados

Este proyecto aplica conceptos de:

- Herencia
- Composición
- Encapsulamiento
- Manejo de excepciones
- Programación Orientada a Objetos