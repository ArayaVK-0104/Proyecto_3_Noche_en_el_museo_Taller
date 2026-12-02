import tkinter as tk
from tkinter import messagebox, simpledialog
import random


#PROYECTO PROGRAMADO #3 - NOCHE EN EL MUSEO
#Kristian Araya Valverde
# ---------------------

#CLASE LABERINTO: Se responsabiliza de guardar, cargar y validar las matrices desde sus archivos.
class Laberinto: 
    #Método Constructor
    #E: Recibe un archivo
    #S: Inicializa los valores en su forma base 
    #R: --------------
    def __init__(self, archivo):
        self.archivo= archivo
        self.matriz= []
        self.nombre_nivel= ""
        self.limite_movimientos= 0
        self.total_piezas= 0

    #E: Analiza la información en el parámetro archivo
    #S: Si la matriz cumple con todas las validaciones, retorna True para indicar que es jugable.
    #R: Solo analiza un archivo a la vez, se valida que el archivo exista, y que no se ingresen datos incorrecto o falten datos del nivel 
    def cargar_nivel(self):
        self.matriz= []
        self.total_piezas= 0
        try: 
            with open(self.archivo, "r") as archivo:
                linea= archivo.readline()
                datos_nivel= linea.strip().split(";")
                if len(datos_nivel) != 2: 
                    return "ERROR: El encabezado del nivel es incorrecto. Formato(Nombre;cant_movimientos)"
                else:    
                    self.nombre_nivel= datos_nivel[0]
                    self.limite_movimientos= int(datos_nivel[1])
                    for linea in archivo:
                        linea= linea.strip()
                        fila= []
                        for char in linea : 
                            if char == "*":
                                self.total_piezas= self.total_piezas + 1
                            fila= fila + [char]
                        self.matriz= self.matriz + [fila]
            return self.validar_matriz()
        except FileNotFoundError:
            return "ERROR: El archivo de nivel que intento abrir no existe."
        except ValueError:
            return "ERROR: El dato que ingreso como límite de movimientos no es un número."

    #E: Va a recibir la matriz que estamos procesando
    #S: Aplica varias validaciones para comprobar un juego correcto
    #R: (Las restricciones estan en cada bloque, se hizo muy larga la lista)
    def validar_matriz(self):
        jugador_encontrado= 0
        salida_encontrada= 0
        llaves_encontradas= []
        vitrinas_encontradas= []
        simbolos_validos= "#.JS*12346789ABCDEFGHIT<>^vOX"
        numeros= "12346789"
        letras= "ABCDFGHI"
        if self.matriz == [] or self.matriz[0] == []:
            return "ERROR: Esta matriz esta vacía."
        if self.total_piezas < 1:
            return "ERROR: Debe de haber al menos 1 pieza en la matriz."
        else:
            #Validar que la matriz se rectangular, y que sus bordes izquierdo y derecho esten cerrados por "#".
            for i in range(len(self.matriz)):
                if len(self.matriz[i]) != len(self.matriz[0]):
                    return "ERROR: La matriz que ingreso no es rectangular."
                if self.matriz[i][0] != "#":
                    return "ERROR: El borde izquierdo de la matriz no esta cerrado."
                if self.matriz[i][-1] != "#":
                    return "ERROR: El borde derecho de la matriz no esta cerrado."
            
            #Validar que el borde inferior y superior de la matriz esten cerrador por "#".
            for j in range(len(self.matriz[0])):
                if self.matriz[0][j] != "#":
                    return "ERROR: El borde superior de la matriz no esta cerrado"
                if self.matriz[-1][j] != "#":
                    return "ERROR: El borde inferior de la matriz no esta cerrado"
            
            #Validar que la matriz solo se conforme por símbolos validos.
            for fila in range(len(self.matriz)):
                for columna in range(len(self.matriz[fila])):
                    if self.matriz[fila][columna] not in simbolos_validos:
                        return "ERROR: Su matriz contiene símbolos no permitidos."
                    #Validar que solo exista una copia de cada llave. 
                    if self.matriz[fila][columna] in "12346789":
                        if self.matriz[fila][columna] in llaves_encontradas:
                            return "ERROR: Se encontro una llave repetida en la matriz"
                        else:
                            llaves_encontradas= llaves_encontradas + [self.matriz[fila][columna]]
                    #Validar que solo exista una copia de cada vitrina.
                    elif self.matriz[fila][columna] in "ABCDFGHI":
                        if self.matriz[fila][columna] in vitrinas_encontradas:
                            return "ERROR: Se encontro una vitrina repetida en la matriz"
                        else:
                            vitrinas_encontradas= vitrinas_encontradas + [self.matriz[fila][columna]]         
                    #Valide que solo exista un jugador en la matriz
                    elif self.matriz[fila][columna] == "J":
                        jugador_encontrado = jugador_encontrado + 1
                    #Valide que solo exista una salida en la matriz 
                    elif self.matriz[fila][columna] == "S":
                        salida_encontrada = salida_encontrada + 1
            # Validar que exista un solo jugador y una sola salida.
            if jugador_encontrado != 1:
                return "ERROR: Debe de haber exactamente 1 jugador en la matriz."
            if salida_encontrada != 1:
                return "ERROR: Debe de haber exactamente 1 salida en la matriz."                                  
            #Validar que exista la llave para su vitrina correspondiente
            for i in range(len(numeros)):
                if letras[i] in vitrinas_encontradas and numeros[i] not in llaves_encontradas:
                    return "ERROR: Hay una vitrina que no tiene su llave correspondinte"
            #Validar que la cantidad límite de movimientos sea un número entero
            if not isinstance(self.limite_movimientos, int):
                return "ERROR: El límite de movimientos debe de ser un número entero mayor a 0"
            if self.limite_movimientos <= 0:
                return "ERROR: El límite de movimientos debe de ser mayor a 0"
        #Si la matriz cumple con todo, es válida
        return True

    #E: Recibe la fila y columna que queremos consultar
    #S: Retorna el símbolo de la casilla que consultemos, si es inválida no retorna nada
    #R: La casilla consultada debe de existir dentro de los limites de la matriz y sus coordenadas ser números enteros
    def obtener_casilla(self, fila, columna):
        if isinstance(fila, int) and isinstance(columna, int):
            if fila >= 0 and fila < len(self.matriz):
                if columna >= 0 and columna < len(self.matriz[fila]):
                    return self.matriz[fila][columna]
                else:
                    return None
            else:
                return None
        else:
            return None 

#CLASE JUGADOR: Se encargara de mantener su posición, inventario, escudos y movimientos restantes guardados para la partida.
class Jugador:
    #Método constructor
    #E: Recibe su posición en la matriz y cuantos movimientos permite el nivel 
    #S: Mantiene los atributos del jugador a través de la partida 
    #R: ---------------------
    def __init__(self, posicion, limite_movimientos):
        self.posicion_inicial= posicion + []
        self.posicion= posicion + []
        self.movimientos_restantes= limite_movimientos
        self.inventario= []
        self.escudos= 0
        self.piezas_recolectadas= 0

    #E: Se llama desde la partida cuando el jugador se intenta mover
    #S: Si el movimiento fue válido, se llama esta función y nos guardamos la nueva posición
    #R: -----------
    def movimiento_jugador(self, posicion):
        self.posicion= posicion + []

    #E: Se llama al método desde la partida
    #S: Si tiene escudos, da True y te devuelve a la posición incial, si no retorna False y pierdes
    #R: ----------------
    def usar_escudo(self):
        if self.escudos > 0:
            self.escudos= self.escudos - 1
            self.posicion= self.posicion_inicial + []
            return True
        else:
            return False

    #E: Se llama si el jugador pasa por encima de un escudo
    #S: Le agrega ese escudo a su contador de escudos 
    #R: --------------
    def recoger_escudos(self):
        self.escudos= self.escudos + 1

    #E: El jugador pasa sobre una llave en la partida
    #S: Le agregamos su llave al inventario 
    #R: -------------
    def recoger_llave(self, llave):
        self.inventario= self.inventario + [llave]

    #E: Recibe la llave que se debería de usar según la vitrina que queremos abrir 
    #S: Si la tenemos se abre la vitrina y se gasta, si no, no podemos abrir la vitrina
    #R: --------------
    def utilizar_llave(self, llave):
        nuevo_inventario= []
        if llave in self.inventario:
            for elemento in self.inventario:
                if elemento != llave:
                    nuevo_inventario= nuevo_inventario + [elemento]
            self.inventario= nuevo_inventario
            return True
        else:
            return False 

    #E: Cuando en la partida el jugador se mueve, se llama este método
    #S: Si todavia hay movimientos restantes, se resta un movimiento 
    #R: ----------------
    def descontar_movimientos(self):
        if self.movimientos_restantes > 0:
            self.movimientos_restantes= self.movimientos_restantes - 1
            return True
        else:
            return False 

    #E: El jugador recoge un reloj en la partida
    #S: Le suma 10 movimientos más a su contador 
    #R: ---------------
    def recuperar_movimientos(self):
        self.movimientos_restantes= self.movimientos_restantes + 10

    #E: El jugador recolecta una pieza en la partida
    #S: Se le agrega a su contador de piezas recuperadas
    #R: ------------
    def recolectar_pieza(self):
        self.piezas_recolectadas= self.piezas_recolectadas + 1

#CLASE PERSISTENCIA: Se encarga de guardar los datos del programa entre partidas y reinicios de este mismo.
class Persistencia:
    #Método Constructor 
    #E:
    #S:
    #R: 
    def __init__(self):
        self.archivo_progreso= "progreso.txt"
        self.archivo_marcas= "marcas.txt"

    #E: Recibe el nombre del jugador del cual se va a revisar el progreso.
    #S: Retorna el último nivel que ganaron, si no han ganado ninguno retorna 0, si el archivo no existe, retorne un 0.
    #R: ------------------
    def leer_progreso(self, nombre):
        try:
            with open(self.archivo_progreso, "r")as archivo:
                for linea in archivo:
                    datos_jugador= linea.strip().split(";")
                    if datos_jugador[0] == nombre:
                        return int(datos_jugador[1])
                return 0
        except FileNotFoundError:
            return 0

    #E: Recibe el nombre de los jugadores y que nivel ganaron 
    #S: Se guarda su progreso en el .txt con el nivel que acaban de pasar.
    #R: ---------------
    def guardar_progreso(self, nombre, nivel):
        registros= []
        try:
            #Guardamos lo antiguo para que el uso de "w" no borre todo
            with open(self.archivo_progreso, "r")as archivo:
                for linea in archivo:
                    registros= registros + [linea]
        except FileNotFoundError:
            #Si el archivo no existe "w" lo crea, asi que podemos simplemente seguir ejecutando la instrucción.
            pass
        #Recorremos los registros viejos, agregandolos a la lista que tendra los datos para el nuevo archivo.
        registros_actualizados= []
        encontrado= False
        for datos in registros:
            datos_jugador= datos.strip().split(";")
            if datos_jugador[0] == nombre:
                encontrado= True
                if nivel > int(datos_jugador[1]):
                    res = nombre + ";" + str(nivel) + "\n"
                    registros_actualizados= registros_actualizados + [res]
                else:
                    registros_actualizados= registros_actualizados + [datos]
            else:
                registros_actualizados= registros_actualizados + [datos]
        if encontrado == False:
            registros_actualizados= registros_actualizados + [nombre + ";" + str(nivel) + "\n"]
        #Se guarda todo lo antiguo, más lo nuevo en el archivo 
        with open(self.archivo_progreso, "w")as archivo:
            for registro in registros_actualizados:
                archivo.write(registro)

    #E: Recibe el nivel del cuál revisaremos la mejor marca
    #S: Si la tiene, retorna la cantidad de movimientos que uso y la pareja que lo logro, si no, devuelve None
    #R: --------------------
    def mejor_marca(self, nivel):
        try:
            with open(self.archivo_marcas, "r")as archivo:
                for linea in archivo:
                    marcas= linea.strip().split(";")
                    if marcas[0] == str(nivel):
                        return [int(marcas[1])] + [marcas[2]]
                return None
        except FileNotFoundError:
            return None

    #E: Los jugadores logran superar el record anterior 
    #S: Se agrega el record nuevo y se pone de primero
    #R: ----------------
    def guardar_mejor_marca(self, nivel, movimientos_usados, jugador):
        registros= []
        try: 
            with open(self.archivo_marcas, "r")as archivo:
                for linea in archivo:
                    registros= registros + [linea]
        except FileNotFoundError:
            pass
        registros_actualizados= []
        encontrado= False
        for datos in registros:
            datos_nivel= datos.strip().split(";")
            if datos_nivel[0] == str(nivel):
                encontrado= True
                if movimientos_usados < int(datos_nivel[1]):
                    res = str(nivel) + ";" + str(movimientos_usados) + ";" + jugador + "\n"
                    registros_actualizados= registros_actualizados + [res]
                else:
                    registros_actualizados= registros_actualizados + [datos]
            else:
                registros_actualizados = registros_actualizados + [datos]
        if encontrado == False:
            registros_actualizados = registros_actualizados + [str(nivel) + ";" + str(movimientos_usados) + ";" + jugador + "\n"]
        with open(self.archivo_marcas, "w")as archivo:
            for registro in registros_actualizados:
                archivo.write(registro)


#CLASE ELEMENTO: Guarda la posición de un elemento y ejecuta su acción (indicar qué le ocurre al jugador cuando lo recoge).
class Elemento:
    #Método Constructor 
    #E: Recibe la posición del elemento en partida
    #S: La guarda para usarse a la hora de llamar a los elementos
    #R: ------------------
    def __init__(self, posicion):
        self.posicion= posicion 

    #E: El jugador pasa sobre el elemento en partida
    #S: Según sea el elemento, decidira que acción se realiza 
    #R: -------------------
    def recoger_elemento(self, jugador):
        #Si la sub-clase no sobrescribe este método para su propio uso, da error
        raise NotImplementedError

#SUB-CLASE PIEZA: Hija de la clase Elementos, se encargara de como se comportan las piezas.
class Pieza(Elemento):

    #E: El jugador pasa por encima de una pieza
    #S: Llama al método de la clase jugador para recolectar piezas
    #R: -----------------------
    def recoger_elemento(self, jugador):
        jugador.recolectar_pieza()

#SUB-CLASE LLAVE: Hija de clase Elementos, se encargara de su posición y número 
class Llave(Elemento):

    #E: Reicbe la posición de la llave y que número tiene.
    #S: Hereda la posición de elementos, su número es de ella misma, pues hay diferentes llaves
    #R: ----------------------
    def __init__(self, posicion, numero):
        super().__init__(posicion)
        self.numero= numero

    #E: El jugador pasa sobre una llave en la partida
    #S: Se le suma esa llave a su inventario
    #R: ----------------------
    def recoger_elemento(self, jugador):
        jugador.recoger_llave(self.numero)

#SUB-CLASE RELOJ: Hija de clase elementos, si se obtiene le suma 10 movimientos a el jugador
class Reloj(Elemento):

    #E: El jugador pasa sobre un reloj en la partida
    #S: Se le suman 10 movimientos a los movimientos restante del jugador
    #R: ----------------------
    def recoger_elemento(self, jugador):
        jugador.recuperar_movimientos()

#SUB-CLASE ESCUDO: Hija de la clase elementos, si atrapan al jugador y tiene un escudo, lo devuelve al inicio en vez de perder.
class Escudo(Elemento):

    #E: El jugador pasa sobre un escudo en la partida
    #S: Se le suma 1 escudo al jugador
    #R: ----------------------
    def recoger_elemento(self, jugador):
        jugador.recoger_escudos()











#PROYECTO PROGRAMADO #3 - NOCHE EN EL MUSEO
#Said Bolívar Díaz
# ---------------------

#CLASE PARTIDA: Controla el funcionamiento de una partida.
class Partida:

    #Nombre: __init__
    #E: Recibe el laberinto, el jugador y la interfaz
    #S: Guarda los objetos necesarios para controlar la partida
    #R: El laberinto y el jugador deben existir
    def __init__(self, laberinto, jugador, interfaz):
        self.laberinto = laberinto
        self.jugador = jugador
        self.interfaz = interfaz
        self.elementos= []   
        self.cargar_elementos()
        self.terminada = False

    #E: Recorre la matriz buscado los diferentes elementos de la matriz
    #S: Según se el elemento, lo agregamos con sus carácteristicas a la lista de elementos
    #R: -------------------
    def cargar_elementos(self):
        for i in range(len(self.laberinto.matriz)):
            for j in range(len(self.laberinto.matriz[i])):
                casilla= self.laberinto.obtener_casilla(i, j)
                if casilla == "*":
                    pieza= Pieza([i, j])
                    self.elementos= self.elementos + [pieza]
                elif casilla in "12346789":
                    llave = Llave([i, j], casilla)
                    self.elementos= self.elementos + [llave]
                elif casilla == "T":
                    reloj= Reloj([i, j])
                    self.elementos= self.elementos + [reloj]
                elif casilla == "E":
                    escudo= Escudo([i, j])
                    self.elementos= self.elementos + [escudo]

    #Nombre: mover_jugador
    #E: El movimiento en filas y el movimiento en columnas
    #S: Mueve al jugador si la casilla destino es válida
    #R: No permite salir del laberinto, atravesar paredes ni puertas sin llave
    def mover_jugador(self, movimiento_fila, movimiento_columna):

        #Si la partida ya terminó, no permite seguir moviéndose
        if self.terminada:
            return
        
        #Si no quedan movimientos, no se puede mover
        if self.jugador.movimientos_restantes <= 0:
            return

        #Calcula la nueva posición del jugador
        fila = self.jugador.posicion[0] + movimiento_fila
        columna = self.jugador.posicion[1] + movimiento_columna

        #Obtiene el contenido de la casilla destino
        casilla = self.laberinto.obtener_casilla(fila, columna)

        #Comprueba que la casilla esté dentro de la matriz
        if casilla == None:
            return

        #Comprueba que la casilla no sea una pared
        if casilla == "#":
            return

        #Comprueba si la casilla es la salida
        if casilla == "S":
            if self.jugador.piezas_recolectadas < self.laberinto.total_piezas:
                return

        #Comprueba si la casilla es una puerta
        if casilla in "ABCDFGHI":

            #Relaciona cada puerta con su llave
            if casilla == "A":
                llave = "1"
            elif casilla == "B":
                llave = "2"
            elif casilla == "C":
                llave = "3"
            elif casilla == "D":
                llave = "4"
            elif casilla == "F":
                llave = "6"
            elif casilla == "G":
                llave = "7"
            elif casilla == "H":
                llave = "8"
            elif casilla == "I":
                llave = "9"

            #Si no tiene la llave, no puede abrir la puerta
            if self.jugador.utilizar_llave(llave) == False:
                return

            #La puerta queda abierta
            self.laberinto.matriz[fila][columna] = "."
            casilla = "."

        #Guarda la posición anterior del jugador
        fila_anterior = self.jugador.posicion[0]
        columna_anterior = self.jugador.posicion[1]

        #Recoge el objeto de la casilla destino
        elementos_restantes= []
        for elemento in self.elementos:
            if elemento.posicion == [fila, columna]:
                elemento.recoger_elemento(self.jugador)
            else:
                elementos_restantes = elementos_restantes + [elemento]
        self.elementos= elementos_restantes
        self.interfaz.etiqueta_objetos.config(text="Piezas restantes: " + str(self.laberinto.total_piezas - self.jugador.piezas_recolectadas))


        #Actualiza la matriz
        self.laberinto.matriz[fila_anterior][columna_anterior] = "."
        self.laberinto.matriz[fila][columna] = "J"

        #Actualiza la posición del jugador
        self.jugador.movimiento_jugador([fila, columna])

        #Descuenta un movimiento
        self.jugador.descontar_movimientos()
        self.interfaz.etiqueta_movimientos.config( text="Movimientos restantes: " + str(self.jugador.movimientos_restantes))

        #Actualiza la apariencia de las casillas en la ventana
        self.interfaz.actualizar_apariencia( self.interfaz.etiquetas[fila_anterior][columna_anterior], ".")

        self.interfaz.actualizar_apariencia( self.interfaz.etiquetas[fila][columna], "J")

        #Comprueba si el jugador llegó a la salida
        if casilla == "S":
            self.terminada = True
            messagebox.showinfo("Victoria", "¡Has completado el nivel!")

        #Mover los enemigos
        Patrullero().mover( self.laberinto.matriz, self.jugador.posicion, self.interfaz)
        Vigilante().mover( self.laberinto.matriz, self.jugador.posicion, self.interfaz)
        Errante().mover( self.laberinto.matriz, self.jugador.posicion, self.interfaz)


#clase donde se realiza el funcionamiento de las clases 
class Interfaz:
    #Nombre : __init__
    #E:ventana, titulo, tamaño de la interfaz
    #S:Una ventana con el contenido de la ventana inicial
    #R:ninguno 
    def __init__(self):

        self.boton = Boton(self)
        self.partida = None
        self.jugador = None
        self.partida = None
        self.etiquetas = []
        self.llaves_jugador = ""
        self.matriz = []
        self.posicion_jugador = []
        self.casilla = []
        self.caracter = ""
        

        #ventana
        self.ventana = tk.Tk()
        self.titulo = self.ventana.title("Laberinto")
        self.tamaño = self.ventana.geometry("700x600")

        #ventana para preguntar el nombre 
        self.nom_jugador = tk.simpledialog.askstring("Nombre", "Digite el nombre del jugador:      ")
        if self.nom_jugador == None or self.nom_jugador == "":
            self.nom_jugador = "Jugador anónimo"

        #inicio de la ejecucion del programa
        self.ventana_inicio()

        self.ventana.mainloop()

    #Nombre : ventana_inicio 
    #E:none 
    #S:la eliminacion del contenido de la ventana anterior y el nuevo contenido de la funcion llamada 
    #R:ninguna
    def ventana_inicio(self):

        for contenido_actual in self.ventana.winfo_children():
            contenido_actual.destroy()
            
        titu_lo = tk.Label(self.ventana, text="NOCHE EN EL MUSEO", font=("Arial", 20))
        titu_lo.pack(pady=10)

        boton_S_nivel = tk.Button(self.ventana, text="Seleccionar Nivel", width=22, command=lambda: self.ventana_niveles())
        boton_S_nivel.pack(pady=20)

        boton_M_Marcas = tk.Button(self.ventana, text="Mejores Marcas", width=22, command=lambda: self.ventana_niveles())
        boton_M_Marcas.pack(pady=10)

        boton_salir = tk.Button(self.ventana, text="Salir del Juego", width=14, command=lambda: self.destruir_ventana())
        boton_salir.pack(pady=20)

    #Nombre : ventana_niveles               
    #E:none 
    #S:la eliminacion del contenido de la ventana anterior y el nuevo contenido de la funcion llamada 
    #R:ninguna

    def ventana_niveles(self):

        for contenido_actual in self.ventana.winfo_children():
            contenido_actual.destroy()
            
        titu_lo= tk.Label(self.ventana, text="SELECCIONAR NIVEL", font=("Arial", 20))
        titu_lo.pack(pady=10)

        #botones de la fila 1
        fila1= tk.Frame(self.ventana)
        fila1.pack(pady=10)

        boton_nivel1 = tk.Button(fila1, text="Nivel 1", width=14, command=lambda: self.boton.seleccionar_nivel("nivel1.txt"))
        boton_nivel1.pack(side="left", padx=5)

        boton_nivel2 = tk.Button(fila1, text="Nivel 2", width=14, command=lambda: self.boton.seleccionar_nivel("nivel2.txt"))
        boton_nivel2.pack(side="left", padx=5)

        boton_nivel3 = tk.Button(fila1, text="Nivel 3", width=14, command=lambda: self.boton.seleccionar_nivel("nivel3.txt"))
        boton_nivel3.pack(side="left", padx=5)

        #botones de la fila 2
        fila2= tk.Frame(self.ventana)
        fila2.pack(pady=10)
        
        boton_jugar = tk.Button(fila2, text="Jugar nueva partida", width=24, command=lambda: self.boton.jugar())
        boton_jugar.pack(side="left", padx=5)

        boton_continuar = tk.Button(fila2, text="Continuar partida anterior", width=24)
        boton_continuar.pack(side="left", padx=5)
        
        #boton que solo se coloca debajo de todos los demas 
        boton_regresar = tk.Button(self.ventana, text="Regresar", width=14, command=lambda: self.ventana_inicio())
        boton_regresar.pack(pady=30)

    #Nombre : ventana_juego
    #E:none
    #S:la eliminacion del contenido de la ventana anterior y el nuevo contenido de la ventana de juegos 
    #R:ninguna
    def ventana_juego(self):
        for contenido_actual in self.ventana.winfo_children():
            contenido_actual.destroy()

        #botones de la fila 1
        fila1 = tk.Frame(self.ventana)
        fila1.pack(pady=10)

        boton_reinicio = tk.Button(fila1, text="Reiniciar partida", width=14)
        boton_reinicio.pack(side = "left", padx=10)
        
        boton_guardar = tk.Button(fila1, text="Guardar progreso", width=14)
        boton_guardar.pack(side = "left", padx=10)

        boton_atras = tk.Button(fila1, text="Volver(Menú Principal)", width=18, command=lambda: self.ventana_inicio())
        boton_atras.pack(side = "left", padx=10)

        #variables informativas en la segunda fila 
        fila2= tk.Frame(self.ventana)
        fila2.pack(pady=10)

        self.etiqueta_movimientos = tk.Label(fila2, text="Movimientos restantes:"+ str(self.laberinto.limite_movimientos))
        self.etiqueta_movimientos.pack(side="left", padx=10)

        self.etiqueta_objetos = tk.Label(fila2, text="Piezas restantes: " + str(self.laberinto.total_piezas))
        self.etiqueta_objetos.pack(side = "left", padx=10)

        etiqueta_nombre = tk.Label(fila2, text="Jugador: " + self.nom_jugador)
        etiqueta_nombre.pack(side = "left", padx=10)   
        

        #frame utilizado para mostrar el laberinto 
        frame_laberinto = tk.Frame(self.ventana)
        frame_laberinto.pack(pady=10)

        i=0
        self.matriz = self.laberinto.matriz
        
        while i < len(self.matriz):
            #Crear una fila de etiquetas
            self.etiquetas += [[]]

            j = 0
            while j < len(self.matriz[i]):

                #Crear la casilla
                casilla = tk.Label(frame_laberinto, width=4, height=2, relief="solid")

                #Apariencia dentro de la ventana
                self.actualizar_apariencia( casilla, self.matriz[i][j])

                #Posicionar la casilla
                casilla.grid(row=i, column=j)

                #Guardar la etiqueta en la matriz
                self.etiquetas[i] += [casilla]

                if self.matriz[i][j] == "J":
                    self.posicion_jugador = [i, j]

                j += 1

            i += 1

        #Crear el objeto jugador con su posición inicial
        self.jugador = Jugador(self.posicion_jugador, self.laberinto.limite_movimientos)

        #Crear el objeto que controlará la partida
        self.partida = Partida(self.laberinto, self.jugador, self)

        #Conectar las teclas con el movimiento del jugador
        self.ventana.bind("<w>", lambda evento: self.partida.mover_jugador(-1, 0))
        self.ventana.bind("<Up>", lambda evento: self.partida.mover_jugador(-1, 0))

        self.ventana.bind("<s>", lambda evento: self.partida.mover_jugador(1, 0))
        self.ventana.bind("<Down>", lambda evento: self.partida.mover_jugador(1, 0))

        self.ventana.bind("<a>", lambda evento: self.partida.mover_jugador(0, -1))
        self.ventana.bind("<Left>", lambda evento: self.partida.mover_jugador(0, -1))

        self.ventana.bind("<d>", lambda evento: self.partida.mover_jugador(0, 1))
        self.ventana.bind("<Right>", lambda evento: self.partida.mover_jugador(0, 1))


    #Nombre : actualizar_apariencia
    #E: recibe una etiqueta y el caracter de la matriz
    #S: cambia la apariencia de la casilla
    #R: la etiqueta debe existir
    def actualizar_apariencia(self, casilla, caracter):

        if caracter == "#":
            casilla.config(text="", bg="gray", fg="black")

        elif caracter == ".":
            casilla.config(text="", bg="white", fg="black")

        elif caracter == "J":
            casilla.config(text="J", bg="white", fg="green")

        elif caracter == "*":
            casilla.config(text="🏆", bg="white", fg="orange")

        elif caracter == "T":
            casilla.config(text="⏰", bg="white", fg="blue")

        elif caracter == "E":
            casilla.config(text="🛡", bg="white", fg="purple")

        elif caracter == ">":
            casilla.config(text="→", bg="white", fg="red")

        elif caracter == "<":
            casilla.config(text="←", bg="white", fg="red")

        elif caracter == "^":
            casilla.config(text="↑", bg="white", fg="red")

        elif caracter == "v":
            casilla.config(text="↓", bg="white", fg="red")

        elif caracter == "O":
            casilla.config(text="●", bg="white", fg="red")

        elif caracter == "X":
            casilla.config(text="X", bg="white", fg="red")
        else:
            casilla.config(text=caracter, bg="white", fg="black")



    
    #E:la ventana 
    #S:la ventana actual destruida 
    #R:ninguna
    def destruir_ventana(self):
        self.ventana.destroy()
    



#El funcionamiento de los botones ira en esta clase
class Boton:

    #Nombre : __init__
    #E: funciones de la clase interfaz
    #S: nombre del nivel y la ejecucuion del programa venatana_juego 
    #R:ninguna
    def __init__(self, interfaz):
        self.interfaz = interfaz
        self.laberinto_seleccionado = None

    #Nombre : seleccionar_nivel
    #E:Nombre del archivo
    #S:el nombre del nivel guardado 
    #R:ninguna
    def seleccionar_nivel(self, name_nivel):
        self.laberinto_seleccionado = Laberinto(name_nivel)

    #Nombre : jugar
    #E: no recibe parámetros
    #S: carga y valida el nivel seleccionado; abre el juego si es válido
    #R: debe haberse seleccionado un nivel
    def jugar(self):
        if self.laberinto_seleccionado == None:
            messagebox.showerror("Error", "Seleccione un nivel primero, por favor.")
            return
            
        resultado = self.laberinto_seleccionado.cargar_nivel()

        if resultado == True:
            self.interfaz.laberinto = self.laberinto_seleccionado
            self.interfaz.ventana_juego()
        else:
            messagebox.showerror("Error", resultado)

        

            
#Clase ladron       
class Ladron:

    #Nombre : mover
    #E: la matriz y el jugador
    #S: mueve al ladron
    #R: cada clase hija define su movimiento

    def mover(self, matriz, jugador, interfaz):
        pass


class Patrullero(Ladron):

    #Nombre : mover
    #E: la matriz y el jugador
    #S: mueve el guardia patrullero
    #R: la matriz debe estar creada

    def mover(self, matriz, jugador, interfaz):

        i = 0
        while i < len(matriz):
            j = 0

            while j < len(matriz[i]):

                if matriz[i][j] in "<^>v":

                    direccion = matriz[i][j]
                    nueva_fila = i
                    nueva_columna = j

                    #Determinar direccion
                    if direccion == ">":
                        nueva_columna += 1

                    elif direccion == "<":
                        nueva_columna -= 1

                    elif direccion == "^":
                        nueva_fila -= 1

                    elif direccion == "v":
                        nueva_fila += 1

                    destino = matriz[nueva_fila][nueva_columna]

                    #Verificar si el guardia captura al jugador
                    if matriz[nueva_fila][nueva_columna] == "J":
                        messagebox.showinfo("Derrota", "¡Has sido atrapado!")
                        return

                    #Validar obstaculos
                    if destino != "." and destino != "J":

                        #Cambiar la direccion y quedarse en la misma posicion
                        if direccion == ">":
                            matriz[i][j] = "<"

                        elif direccion == "<":
                            matriz[i][j] = ">"

                        elif direccion == "^":
                            matriz[i][j] = "v"

                        elif direccion == "v":
                            matriz[i][j] = "^"

                        interfaz.actualizar_apariencia( interfaz.etiquetas[i][j],matriz[i][j])
                        return

                    else:

                        #Mover el guardia
                        matriz[i][j] = "."
                        matriz[nueva_fila][nueva_columna] = direccion

                        #Actualizar la apariencia
                        interfaz.actualizar_apariencia( interfaz.etiquetas[i][j], ".")
                        interfaz.actualizar_apariencia( interfaz.etiquetas[nueva_fila][nueva_columna], direccion)
                        return
                j += 1
            
            i += 1       




class Vigilante(Ladron):
    #Nombre: mover
    #E: matriz, posicion del jugador 
    #S: mueve al vigilante si detecta al jugador
    #R: la matriz debe estar creada
    def mover(self, matriz, jugador, interfaz):

        i = 0
        while i < len(matriz):
            j = 0

            while j < len(matriz[i]):

                if matriz[i][j] == "O":

                    fila_jugador = jugador[0]
                    columna_jugador = jugador[1]

                    nueva_fila = i
                    nueva_columna = j

                    #Detectar jugador en la misma fila
                    if i == fila_jugador:

                        if j < columna_jugador:
                            paso = 1
                        else:
                            paso = -1

                        k = j + paso

                        while k != columna_jugador and matriz[i][k] not in "#ASABCDEFGHIT><^vO":
                            k += paso

                        if k == columna_jugador:
                            nueva_columna += paso

                    #Detectar jugador en la misma columna
                    elif j == columna_jugador:

                        if i < fila_jugador:
                            paso = 1
                        else:
                            paso = -1

                        k = i + paso

                        while k != fila_jugador and matriz[k][j] not in "#ASABCDEFGHIT><^vO":
                            k += paso

                        if k == fila_jugador:
                            nueva_fila += paso

                    #Mover vigilante
                    if nueva_fila != i or nueva_columna != j:

                        if matriz[nueva_fila][nueva_columna] == "J":
                            messagebox.showinfo("Derrota", "¡Has sido atrapado!")
                            return
                        matriz[i][j] = "."
                        matriz[nueva_fila][nueva_columna] = "O"

                        interfaz.actualizar_apariencia(interfaz.etiquetas[i][j], ".")
                        interfaz.actualizar_apariencia(interfaz.etiquetas[nueva_fila][nueva_columna], "O")

                        return
                j += 1

            i += 1


class Errante(Ladron):
    #Nombre: mover
    #E: matriz, jugador e interfaz
    #S: mueve al errante una casilla en una dirección aleatoria
    #R: la matriz debe estar creada
    def mover(self, matriz, jugador, interfaz):

        i = 0
        while i < len(matriz):

            j = 0
            while j < len(matriz[i]):
                if matriz[i][j] == "X":

                    fila_jugador = jugador[0]
                    colum_jugador = jugador[1]

                    k = 0
                    while k < 9:

                        # Se vuelve a la posición original antes de cada intento
                        nueva_fila = i
                        nueva_colum = j

                        numero = random.randint(0, 3)

                        if numero == 0:
                            nueva_fila -= 1

                        elif numero == 1:
                            nueva_fila += 1

                        elif numero == 2:
                            nueva_colum -= 1

                        elif numero == 3:
                            nueva_colum += 1

                        # Si la casilla está bloqueada, intenta otra dirección
                        if matriz[nueva_fila][nueva_colum] in "#ASABCDEFGHIT><^vO":
                            k += 1

                        else:
                            # Si llega aquí, la casilla está disponible
                            if matriz[nueva_fila][nueva_colum] == "J":
                                messagebox.showinfo("Derrota", "¡Has sido atrapado!")
                                return

                            matriz[i][j] = "."
                            matriz[nueva_fila][nueva_colum] = "X"

                            interfaz.actualizar_apariencia(interfaz.etiquetas[i][j], ".")
                            interfaz.actualizar_apariencia(interfaz.etiquetas[nueva_fila][nueva_colum], "X")

                            k = 9

                j += 1
            i += 1
                            
                        


        
Interfaz()
