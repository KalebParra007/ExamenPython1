from funciones import eliminar_empleado_por_id

opcionDelMenu = 150
empleados = []
while opcionDelMenu != 0:
    print("Menu de opciones")
    print("1. Registrar empleados")
    print("2. Ver todos los empleados")
    print("3. Ver el todal de la nomina")
    print("4. Eliminar empleado por id")
    print("0. Salir")
    opcionDelMenu = int(input("Ingrese la opcion deseada: "))
    if opcionDelMenu == 1:
        empleado = {}
        empleado["id"] = int(input("Ingrese el id del empleado: "))
        empleado["nombre"] = input("Ingrese el nombre del empleado: ")
        empleado["correo"] = input("Ingrese el correo del empleado: ")
        empleado["telefono"] = input("Ingrese el telefono del empleado: ")
        empleado["valorHora"] = float(input("Ingrese el valor de la hora del empleado: "))
        empleado["horasTrabajadas"] = float(input("Ingrese las horas trabajadas del empleado: "))
        empleado["cargo"] = input("Ingrese el cargo del empleado: ")
        empleados.append(empleado)
        print("Producto ingresado correctamente \n")
    elif opcionDelMenu == 2:
        if empleados:
            print("Mostrando los empleados")
            for empleadoSeleccionado in empleados:
                operacionSalario = empleadoSeleccionado["valorHora"] * empleadoSeleccionado["horasTrabajadas"]
                empleadoSeleccionado["salario"] = operacionSalario
                print(f"Nombre: {empleadoSeleccionado["nombre"]}")
                print(f"Cargo: {empleadoSeleccionado["cargo"]}")
                print(f"Salario: {empleadoSeleccionado["salario"]}")
                print("--------------------------------------------------")
        else:
            print("No hay productos en la lista")
    elif opcionDelMenu == 3:
        if empleados:
            totalNomina = 0
            for empleadoSeleccionado in empleados:
                operacionSalario = empleadoSeleccionado["valorHora"] * empleadoSeleccionado["horasTrabajadas"]
                empleadoSeleccionado["salario"] = operacionSalario
                totalNomina += empleadoSeleccionado["salario"]
            print(f"El total de la nomina es: {totalNomina}")
        else:
            print("Error")
    elif opcionDelMenu == 4:
        idAEliminar = int(input("Ingrese el id del empleado a eliminar: "))
        if eliminar_empleado_por_id(empleados, idAEliminar):
            print("Empleado eliminado correctamente")
        else:
            print("No se pudo eliminar el empleado")
    elif opcionDelMenu == 0:
        print("Saliendo del programa")
        break
    else:
        print("Opcion invalida, por favor intente de nuevo")