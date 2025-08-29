class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class ArbolBinario:
    def __init__(self):
        self.raiz = None

    # Se insertar valor en el árbol
    def insertar(self, valor):
        self.raiz = self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izquierda = self._insertar_recursivo(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._insertar_recursivo(nodo.derecha, valor)
        return nodo

    # Visualice el árbol en orden.
    def Enorden(self):
        self._orden(self.raiz)
        print()

    def _orden(self, nodo):
        if nodo:
            self._orden(nodo.izquierda)
            print(nodo.valor, end=" ")
            self._orden(nodo.derecha)

    # Visualice los nodos en donde tiene dos hijos en orden.
    def nodos_dos_hijos(self):
        self._nodos_con_dos_hijos(self.raiz)
        print()

    def _nodos_con_dos_hijos(self, nodo):
        if nodo:
            self._nodos_con_dos_hijos(nodo.izquierda)
            if nodo.izquierda and nodo.derecha:
                print(nodo.valor, end=" ")
            self._nodos_con_dos_hijos(nodo.derecha)

    # Visualice la cantidad de nodos que tengan por lo menos un hijo que sea un número par (en preorden).
    def nodos_con_hijo_par(self):
        #lista de nodos que se encontraron o cumple con los requisitos de al menos un hijo par
        listaNodos=self._obtener_nodos_con_hijo_par(self.raiz, [])

        #cantidad de nodos con almenos un hijo par
        cantidad = len(listaNodos)        
        print(f"Cantidad: {cantidad}")

        if cantidad>0:
            valoresNodos=[nodo.valor for nodo in listaNodos]
            print(f"{valoresNodos}")
        else:
            print("No se encontraron nodos con al menos un hijo par")

#este metodo recorre el arbol y agrega a una lista los nodos que tienen al menos un hijo par
    def _obtener_nodos_con_hijo_par(self, nodo, listaNodos):
        if not nodo:
            return listaNodos
                
        if (nodo.izquierda and nodo.izquierda.valor % 2 == 0) or \
           (nodo.derecha and nodo.derecha.valor % 2 == 0):
            listaNodos.append(nodo)
        
        #llamadas recursivas para seguir recorriendo el arbol
        self._obtener_nodos_con_hijo_par(nodo.izquierda, listaNodos)
        self._obtener_nodos_con_hijo_par(nodo.derecha, listaNodos)
            
        return listaNodos

    # Por cada nodo, visualice la suma de sus hijos (en preorden).
    def suma_hijos(self):
        self._suma_hijos(self.raiz)

    def _suma_hijos(self, nodo):
        if nodo:
            suma = 0
            if nodo.izquierda:
                suma += nodo.izquierda.valor
            if nodo.derecha:
                suma += nodo.derecha.valor
            print(f"Nodo {nodo.valor}: Suma de hijos = {suma}")
            self._suma_hijos(nodo.izquierda)
            self._suma_hijos(nodo.derecha)

    # El camino para llegar al nodo X, si no existe el nodo mostrar un mensaje “El nodo no existe”.
    def camino_nodo_x(self, valor):
        camino = []
        encontrado = self._buscar(self.raiz, valor, camino)
        if encontrado:
            print(" - ".join(map(str, camino)))
        else:
            print("El nodo no existe")


    def _buscar(self, nodo, valor, camino):
        if nodo is None:
            return False
        camino.append(nodo.valor)
        if nodo.valor == valor:
            return True
        if valor < nodo.valor:
            if self._buscar(nodo.izquierda, valor, camino):
                return True
        else:
            if self._buscar(nodo.derecha, valor, camino):
                return True
        camino.pop()
        return False


# Inicio de programa

if __name__ == "__main__":
    arbol = ArbolBinario()

    # Insertar N nodos en el árbol
    N = int(input("¿Cuántos nodos deseas insertar? :"))
    print("Introduce los valores:")
    for _ in range(N):
        valor = int(input("Valor: "))
        arbol.insertar(valor)

    print("\n -------------")
    print("Visualización en orden:")
    arbol.Enorden()
    print("\n -------------")

    print("Nodos con dos hijos en orden:")
    arbol.nodos_dos_hijos()
    print("\n -------------")

    print("Nodos con al menos un hijo par:")
    arbol.nodos_con_hijo_par()
    print("\n -------------")

    print("Suma de los hijos por nodo:")
    arbol.suma_hijos()
    print("\n -------------")

    # Buscar camino de  un nodo
    x = int(input("\nIngrese el número del nodo a buscar: "))
    arbol.camino_nodo_x(x)