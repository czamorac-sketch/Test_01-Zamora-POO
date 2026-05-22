class Asignatura:
    def __init__(self, codigo: str, nombre: str):
        self._codigo = codigo
        self._nombre = nombre

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    def __repr__(self) -> str:
        return f"Asignatura(codigo={self._codigo!r}, nombre={self._nombre!r})"

