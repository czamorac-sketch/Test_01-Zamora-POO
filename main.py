from modelo.registro_notas import RegistroNotas


def main() -> None:
    registro = RegistroNotas()

    # 2 estudiantes
    registro.agregar_estudiante("2024-0001", "Ana Zamora")
    registro.agregar_estudiante("2024-0002", "Luis Pérez")

    # 2 asignaturas
    registro.agregar_asignatura("POO101", "Programación Orientada a Objetos")
    registro.agregar_asignatura("MAT100", "Matemáticas")

    # 3 notas (están asociadas a estudiante + asignatura)
    registro.registrar_nota("2024-0001", "POO101", 18.5)
    registro.registrar_nota("2024-0001", "MAT100", 15.0)
    registro.registrar_nota("2024-0002", "POO101", 17.0)

    matricula_objetivo = "2024-0001"
    promedio = registro.promedio_estudiante(matricula_objetivo)

    print(f"Promedio del estudiante {matricula_objetivo}: {promedio:.2f}")


if __name__ == "__main__":
    main()

