"""
Módulo que define la clase Conductor.

Representa a una persona autorizada para operar un vehículo de la flota,
identificada por su número de cédula (que en Colombia coincide con el
número de licencia de conducción).
"""


class Conductor:
    """
    Representa a un conductor de x compañía.

    La cédula actúa como identificador único del conductor, puesto que generalmente también
    es el número de licencia de conducción, y este es único para cada persona.
    """

    def __init__(
        self,
        cedula: str,
        nombre: str,
        telefono: str,
        categoria_licencia: str,
    )-> None:
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.categoria_licencia = categoria_licencia

    def mostrar_info(self) -> str:
        """Devuelve una descripción legible del conductor."""
        return (
            f"CONDUCTOR: {self.nombre}\n"
            f"  Cédula: {self.cedula}\n"
            f"  Teléfono: {self.telefono}\n"
            f"  Categoría de licencia: {self.categoria_licencia}"
        )

    def to_dict(self) -> dict:
        """Serializa el conductor a un diccionario apto para JSON."""
        return {
            "cedula": self.cedula,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "categoria_licencia": self.categoria_licencia,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Conductor":
        """Reconstruye un Conductor a partir de un diccionario."""
        return cls(
            cedula=data["cedula"],
            nombre=data["nombre"],
            telefono=data["telefono"],
            categoria_licencia=data["categoria_licencia"],
        )

    def __repr__(self) -> str:
        return f"Conductor(cedula={self.cedula!r}, nombre={self.nombre!r})"
