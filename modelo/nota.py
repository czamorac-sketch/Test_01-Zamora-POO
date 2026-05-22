from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Nota:
    _estudiante: object
    _asignatura: object
    _calificacion: float

    @property
    def estudiante(self) -> object:
        return self._estudiante

    @property
    def asignatura(self) -> object:
        return self._asignatura

    @property
    def calificacion(self) -> float:
        return self._calificacion

    def __repr__(self) -> str:
        return (
            "Nota("
            f"estudiante={self._estudiante.matricula!r}, "
            f"asignatura={self._asignatura.codigo!r}, "
            f"calificacion={self._calificacion!r})"
        )

