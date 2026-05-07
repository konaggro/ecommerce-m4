from datetime import datetime

# clase Producto: representa un producto con id, nombre, categoría y precio

class Producto:
    def __init__(self, id, nombre, categoria, precio):
        self.id = id
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar(self):
        return f"ID: {self.id} | {self.nombre} | {self.categoria} | ${self.precio}"
    
# clase Carrito: maneja los productos agregados, muestra el total y permite vaciar el carrito
    
class Carrito:
    def __init__(self):
        self.carrito = []   

    def agregar(self, producto, cantidad):
        self.carrito.append({
            "producto": producto,
            "cantidad": cantidad    
        })
        print("Producto agregado al carrito ✔")

    def mostrar(self):
        if len(self.carrito) == 0:
            print("El carrito está vacío")
            return 0
            
        total = 0
        print("\nCARRITO:")

        for item in self.carrito:
            subtotal = item["producto"].precio * item["cantidad"]
            total += subtotal
            print(f"{item['producto'].nombre} | Cantidad: {item['cantidad']} | Precio: ${item['producto'].precio} | Subtotal: ${subtotal}")   

        print(f"\nTOTAL A PAGAR: ${total}")
        return total
    
    def vaciar(self):
        self.carrito.clear()
        print("Carrito vacio ✔ ")

#clase Catalogo: maneja el catálogo de productos, permite listar, buscar y obtener productos por ID

class Catalogo:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def listar(self):
        if len(self.productos) == 0:
            print("No hay productos en el catálogo")
            return

        print("\nCATÁLOGO:")
        for p in self.productos:
            print(p.mostrar())

    def buscar(self, texto):
        texto = texto.lower()
        encontrado = False

        for p in self.productos:
            if texto in p.nombre.lower() or texto in p.categoria.lower():
                print(p.mostrar())
                encontrado = True

        if not encontrado:
            print("No se encontraron productos 😢")

    def obtener_por_id(self, id_producto):
          for p in self.productos:
            if p.id == id_producto:
                return p
          return None
    
    def guardar_catalogo(self,catalogo):
        with open("catalogo.txt","w",encoding="utf-8")as f:
            for p in catalogo.productos:
                f.write(f"{p.id},{p.nombre},{p.categoria},{p.precio}\n")
                      
class ProductoNoEncontradoError(Exception):
    pass


# clase usuario: representa un usuario con nombre y email, puede ser admin o cliente

class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email
   
class Admin(Usuario):  
    def agregar_producto(self, catalogo, id, nombre, categoria, precio):
        nuevo_producto = Producto(id, nombre, categoria, precio)
        catalogo.agregar_producto(nuevo_producto)
        print("Producto agregado al catálogo ✔")

    def eliminar_producto(self, catalogo, id_producto):
        producto = catalogo.obtener_por_id(id_producto)
        if producto:
            catalogo.productos.remove(producto)
            print("Producto eliminado")
        else:
            print("producto no encontrado")

    def actualizar_producto(self, catalogo, id_producto):
        producto = catalogo.obtener_por_id(id_producto)
        if producto:
            producto.nombre =input("Nuevo nombre:")
            producto.precio =int(input("Nuevo precio:"))
        else:
            print("Producto no encontrado")

    
class Cliente(Usuario): 
    def realizar_compra(self, carrito):
        total = carrito.mostrar()

        if total == 0:
            print("El carrito está vacío, no se puede realizar la compra") 
            return        
        try:
            with open("ordenes.txt","a",encoding="utf-8") as archivo:
                archivo.write("\n---COMPRA---\n")
                archivo.write(f"cliente{self.nombre}\n")
                archivo.write(f"fecha:{datetime.now()}\n")

                for item in carrito.carrito:
                    producto = item["producto"]
                    cantidad = item["cantidad"]
                    subtotal = producto.precio*cantidad
                    archivo.write(f"{producto.nombre}x{cantidad}=${subtotal}\n")

                    archivo.write(f"TOTAL:${total}\n")

        except Exception as e:
            print("error al guardar la compra",e)
            return

        print(f"Compra realizada por {self.nombre} por un total de ${total} ✔")
        carrito.vaciar()

# crear catálogo y agregar productos    

catalogo = Catalogo()
catalogo.agregar_producto(Producto(1, "Polera", "ropa", 5990))
catalogo.agregar_producto(Producto(2, "Pantalón", "ropa", 19990))
catalogo.agregar_producto(Producto(3, "Notebook", "tecnologia", 549990))
catalogo.agregar_producto(Producto(4, "Taza", "hogar", 4990))
catalogo.agregar_producto(Producto(5, "Audífonos", "tecnologia", 22990))

carrito = Carrito()

# ROL 

rol= input("Selecciona rol(admin/cliente): ").lower()

if rol == "admin":
    usuario = Admin("Admin", "admin@example.com")
elif rol == "cliente":
    usuario = Cliente("Cliente", "cliente@example.com")
else:
    print("Rol no válido, se asignará rol de cliente por defecto")
    usuario = Cliente("Cliente", "cliente@example.com")

while True:

#   ADMIN
    if isinstance(usuario,Admin):
        
        print("\n---MENU ADMIN---")
        print("1)Ver catálogo de productos")
        print("2)Agregar producto al catalogo")
        print("3)Actualizar producto")
        print("4)Eliminar producto")
        print("5)Guardar catalogo")
        print("0)salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            catalogo.listar()

        elif opcion == "2":
            try:
              id = int(input("ID del producto: "))
              nombre = input("Nombre del producto: ")
              categoria = input("Categoría del producto: ")
              precio = int(input("Precio del producto: "))

              usuario.agregar_producto(catalogo, id, nombre, categoria, precio)

            except ValueError:
                print("Ingresa solo numeros validos")

        elif opcion == "3":
            try:
              id_producto =int(input("ID del producto a actualizar:"))
              usuario.actualizar_producto(catalogo, id_producto)

            except ValueError:
                print("Ingresa solo numeros validos")

        elif opcion == "4":
            try:
              id_producto = int(input("ID del producto a eliminar:"))
              usuario.eliminar_producto(catalogo, id_producto)

            except ValueError:
                print("Ingresa solo numeros validos")

        elif opcion == "5":
            try:
              catalogo.guardar_catalogo(catalogo)
              print("catalogo guardado correctamente")

            except Exception as e:
                print("Error al guardar el catalogo:", e)


        elif opcion == "0":
            print("Gracias 👋")
            break

        else:
            print("Opción no válida")
            continue

#   CLIENTE
    elif isinstance(usuario, Cliente):

        print("\n---MENU CLIENTE---")
        print("1)ver catálogo de productos") 
        print("2)buscar producto por nombre o categoría")
        print("3)agregar producto al carrito")
        print("4)ver carrito")
        print("5)comprar")
        print("0)salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        catalogo.listar()

    elif opcion == "2":
        texto = input("Buscar:")
        catalogo.buscar(texto)

    elif opcion == "3":
        try:
            id_producto = int(input("id:"))
            cantidad = int(input("Cantidad:"))
            producto =catalogo.obtener_por_id(id_producto)

            if producto is None:
              raise ProductoNoEncontradoError("producto no existe")
            
            if cantidad <=0:
                print("Cantidad no valida")
                continue

            carrito.agregar(producto,cantidad)

        except ProductoNoEncontradoError as e:
            print(e)

        except ValueError:
            print("Debes ingresar numeros validos")

    elif opcion == "4":
        carrito.mostrar()   

    elif opcion == "5":
        usuario.realizar_compra(carrito)

    elif opcion == "0":
        print("Gracias 👋")
        break

    else:
        print("Opción no válida")


