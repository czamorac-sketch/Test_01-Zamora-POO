from __future__ import annotations

from typing import Dict, List

from modelo.asignatura import Asignatura
from modelo.estudiante import Estudiante
from modelo.nota import Nota


class RegistroNotas:
    def __init__(self):
        self._estudiantes: Dict[str, Estudiante] = {}
        self._asignaturas: Dict[str, Asignatura] = {}
        self._notas: List[Nota] = []

    def agregar_estudiante(self, matricula: str, nombre: str) -> None:
        if matricula in self._estudiantes:
            raise ValueError(f"Ya existe un estudiante con matrícula {matricula!r}")
        self._estudiantes[matricula] = Estudiante(matricula, nombre)

    def agregar_asignatura(self, codigo: str, nombre: str) -> None:
        if codigo in self._asignaturas:
            raise ValueError(f"Ya existe una asignatura con código {codigo!r}")
        self._asignaturas[codigo] = Asignatura(codigo, nombre)

    def registrar_nota(self, matricula: str, codigo_asignatura: str, calificacion: float) -> None:
        estudiante = self._estudiantes.get(matricula)
        if estudiante is None:
            raise ValueError(f"No existe el estudiante con matrícula {matricula!r}")

        asignatura = self._asignaturas.get(codigo_asignatura)
        if asignatura is None:
            raise ValueError(f"No existe la asignatura con código {codigo_asignatura!r}")

        nota = Nota(estudiante, asignatura, float(calificacion))
        self._notas.append(nota)

    def obtener_notas_estudiante(self, matricula: str) -> List[Nota]:
        if matricula not in self._estudiantes:
            raise ValueError(f"No existe el estudiante con matrícula {matricula!r}")
        return [n for n in self._notas if n.estudiante.matricula == matricula]

    def promedio_estudiante(self, matricula: str) -> float:
        notas = self.obtener_notas_estudiante(matricula)
        if not notas:
            raise ValueError(f"El estudiante {matricula!r} no tiene notas registradas")
        suma = sum(n.calificacion for n in notas)
        return suma / len(notas)

