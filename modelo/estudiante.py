class Estudiante:
    def __init__(self, matricula: str, nombre: str):
        self._matricula = matricula
        self._nombre = nombre

    @property
    def matricula(self) -> str:
        return self._matricula

    @property
    def nombre(self) -> str:
        return self._nombre

    def __repr__(self) -> str:
        return f"Estudiante(matricula={self._matricula!r}, nombre={self._nombre!r})"

