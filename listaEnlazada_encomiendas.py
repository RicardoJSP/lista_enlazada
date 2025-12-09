# Clase que representa cada envío con sus respectivos datos (cada envío es un nodo), además
# de un puntero ("self.siguiente") al siguiente nodo en la lista:
class Envio:
    def __init__(self, id_encomienda, destinatario, direccion, fecha, estado):
        self.id_encomienda = id_encomienda
        self.destinatario = destinatario
        self.direccion = direccion
        self.fecha = fecha
        self.estado = estado
        self.siguiente = None


# Clase de la lista enlazada, creada desde cero, con sus respectivos métodos para insertar, eliminar,
# buscar y mostrar los envíos:
class ListaEnvios:
    def __init__(self):
        self.cabeza = None  # Primer nodo de la lista, se inicializa como None, 
                            # indicando que la lista está vacía.

    # Insertar al inicio
    def insertar_inicio(self, id_encomienda, destinatario, direccion, fecha, estado):
        nuevo = Envio(id_encomienda, destinatario, direccion, fecha, estado)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        print(f"Envío agregado al inicio")

    # Insertar al final
    def insertar_final(self, id_encomienda, destinatario, direccion, fecha, estado):
        nuevo = Envio(id_encomienda, destinatario, direccion, fecha, estado)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
        print(f"Envío agregado al final")

    # Eliminar envío
    def eliminar(self, id_encomienda):
        if self.cabeza is None:
            print("Lista vacía")
            return
        if self.cabeza.id_encomienda == id_encomienda:
            self.cabeza = self.cabeza.siguiente
            print("Envío eliminado")
            return
        actual = self.cabeza
        while actual.siguiente:
            if actual.siguiente.id_encomienda == id_encomienda:
                actual.siguiente = actual.siguiente.siguiente
                print("Envío eliminado")
                return
            actual = actual.siguiente
        print("Envío no encontrado")

    # Buscar por número de guía
    def buscar_guia(self, id_encomienda):
        actual = self.cabeza
        while actual:
            if actual.id_encomienda == id_encomienda:
                print(
                    f"\nGuía: {actual.id_encomienda}, Destinatario: {actual.destinatario}, Dirección: {actual.direccion}, Fecha: {actual.fecha}, Estado: {actual.estado}")
                return
            actual = actual.siguiente
        print("Envío no encontrado")

    # Buscar por destinatario
    def buscar_destinatario(self, destinatario):
        actual = self.cabeza
        encontrados = 0
        while actual:
            if destinatario.lower() in actual.destinatario.lower():
                print(
                    f"\nGuía: {actual.id_encomienda}, Destinatario: {actual.destinatario}, Dirección: {actual.direccion}, Fecha: {actual.fecha}, Estado: {actual.estado}")
                encontrados += 1
            actual = actual.siguiente
        if encontrados == 0:
            print("No se encontraron envíos")

    # Mostrar todos
    def mostrar(self):
        if self.cabeza is None:
            print("Lista vacía")
            return
        actual = self.cabeza
        while actual:
            print(f"\nGuía: {actual.id_encomienda}, Destinatario: {actual.destinatario}, Dirección: {actual.direccion}, Fecha: {actual.fecha}, Estado: {actual.estado}")
            actual = actual.siguiente


# Menú
def menu():
    lista = ListaEnvios()
    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar envío al inicio")
        print("2. Agregar envío al final")
        print("3. Eliminar envío")
        print("4. Buscar por número de guía")
        print("5. Buscar por destinatario")
        print("6. Mostrar todos")
        print("7. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            lista.insertar_inicio(input("Guía: "), input("Destinatario: "), input(
                "Dirección: "), input("Fecha: "), input("Estado: "))
        elif opcion == "2":
            lista.insertar_final(input("Guía: "), input("Destinatario: "), input(
                "Dirección: "), input("Fecha: "), input("Estado: "))
        elif opcion == "3":
            lista.eliminar(input("Guía a eliminar: "))
        elif opcion == "4":
            lista.buscar_guia(input("Guía a buscar: "))
        elif opcion == "5":
            lista.buscar_destinatario(input("Destinatario: "))
        elif opcion == "6":
            lista.mostrar()
        elif opcion == "7":
            break


menu()
