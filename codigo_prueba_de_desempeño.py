#dictionary with all students
Estudiantes = {"1":{"nombre":"angela","apellido":"manjarres","id":1043438306,"curso":"2A","estado":"activo"},
            "2":{"nombre":"nalfi","apellido":"mercado","id":32731606,"curso":"10A","estado":"inactivo"},
            "3":{"nombre":"lucia","apellido":"insignares","id":1043438307,"curso":"4B","estado":"activo"},
            "4":{"nombre":"jesus","apellido":"casadiego","id":1043438308,"curso":"4c","estado":"activo"},
            "5":{"nombre":"geraldin","apellido":"landinez","id":1043438309,"curso":"4a","estado":"activo"},
            "6":{"nombre":"leonardo","apellido":"mercado","id":1043438310,"curso":"2B","estado":"inactivo"},

            }
def agregar_estudiante(c):
#Add a student to the dictionary automatically.
    if c in Estudiantes: #----to see if it exists in the already established dictionary.
        print("Este estudiante ya existe dentro de la base de datos")
    else:
        nombre =input("Nombre: ").strip().lower()
        apellido= input("Apellido: ").strip().lower()
        id =input("id: ").strip().lower()
        lo_hizo_bien = False
        #Ensure that the ID is written as a number for logical reasons
        while not lo_hizo_bien:
            try:
                id = int(input("NUMERO de indentificacion: "))
                lo_hizo_bien = True
            except:
                print("ingresa un valor valido")
            
        curso =input("Curso: ").strip().lower()
        estado =input("estado: ").strip().lower()
       

        Estudiantes[c] ={"nombre":nombre,"apellido":apellido,"id":id,"curso":curso,"estado":estado}
        print("estudiante agregado con exito...")

def actualizar_dato(c):
    
#update a selected field of the student
    if c not in Estudiantes:
        print("Este estudiante no existe")

    else:
#so that it first shows which current data can be modified
        
        print("===Elige un numero===")
        opcion = input("|1. Nombre |2.Apellido |3. ID |4. Curso |5. Estado(ACTIVO/INACTIVO): ").strip()
        if opcion == "1":
             Estudiantes[c]["nombre"] = input("Ingresa nuevo dato: ").strip().lower()
        elif opcion =="2":
            Estudiantes[c]["apellido"]=input("Ingresa nuevo dato: ").strip().lower()
        elif opcion =="3":
            Estudiantes[c]["id"]= input("Ingresa el nuevo dato: ").strip().lower()
        elif opcion =="4":
            Estudiantes[c]["curso"]=input("Ingresa el nuevo dato: ").strip().lower()
        elif opcion =="5":
            Estudiantes[c]["estado"]=input("Ingresa el nuevo dato: ")
        else:
            print("El numero ingresado no pertene a nigun campo")
        print("dato actualizado con exito...")

def consultar_estudiante(c):
#displays students by key number
    if c in Estudiantes:
        print(Estudiantes.get(c))
    else:
        print("Este estudiante no existe...")

def buscar_por_nombre(nombre_buscado):
#search for the student by name
    nombre_buscado = nombre_buscado.strip().lower()
    encontrado = False
    for llave in Estudiantes:                                   
        if Estudiantes[llave]["nombre"] == nombre_buscado:      
            print(llave, ":",Estudiantes[llave])
            encontrado = True
    if not encontrado:
        print(" No se encontró ningún estudiante con ese nombre en la base de datos")


    
def eliminar(c):
  #remove a student permanently from the list  
    ver_todos()
    eliminar_definitivo = input("Indica el numero de lista del estudiante que deseas eliminar: " )
    del Estudiantes[eliminar_definitivo]

def ver_todos():
#show all students
    if len(Estudiantes) == 0:
        print(" No hay estudiantes registrados")
    else:
        print("=== LISTA DE ESTUDIANTES ===")
        for llave in Estudiantes:
            print(llave, ":", Estudiantes[llave])


def salir():
#The program ends
    print("saliendo...")
    exit()
    

def menu_principal():
  #The whole system is chained together, they are called functions, it exits the system.
    sistema = True
    while sistema:
        print("======== BASE DE DATOS SANTA BERNARDITA ======")
        print("|1. agregar estudiante |2. actualizar dato |3. ver toda la lista |4. buscar por nombre |5. eliminar |6.consultar estudiante |0. salir")

        opcion = input("Elige una opcion: ").strip()

        if not opcion.isdigit():
            print("SOLO INGRESA NUMEROS")
            continue

        opcion = int(opcion)
        if opcion == 1:
            nu  = input("Numero de lista nuevo estudiante: ").strip()
            agregar_estudiante(nu)

        elif opcion == 2:
            ver_todos()
            nu = input("Ingresa el numero del estudiante para actualizar dato: ")
            actualizar_dato(nu)

        elif opcion == 6:
            ver_todos()
            nu = input("consultar estudiante por numero lista: ")
            consultar_estudiante(nu)
        elif opcion == 4:
            nu = input("buscar por nombre: ")
            buscar_por_nombre(nu)

        elif opcion == 5:
            nu =input("elimina estudiante por numero de lista: ").strip
            eliminar(nu)

        elif opcion == 3:
            ver_todos()

        elif opcion == 0:
            salir()
            print("Hazta pronto...")
            sistema = False

        else:
            print("opcion no valida...")

menu_principal()







    











    


    
   
