def eliminar_empleado_por_id(listaEmpleados, idObjetivo):
    for empleadoSeleccionado in listaEmpleados:
        if empleadoSeleccionado.get("id") == idObjetivo:
            listaEmpleados.remove(empleadoSeleccionado)
            return True
    print("El empleado no se encuentra en la lista")
    return False