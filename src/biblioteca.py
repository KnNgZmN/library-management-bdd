from dataclasses import dataclass
from datetime import datetime


# =========================
# MODELOS
# =========================

@dataclass
class Libro:
    id: int
    titulo: str
    autor: str
    disponible: bool = True


@dataclass
class Estudiante:
    id: str
    nombre: str
    prestamos: list = None

    def __post_init__(self):
        if self.prestamos is None:
            self.prestamos = []


@dataclass
class Prestamo:
    libro: Libro
    estudiante: Estudiante
    fecha_prestamo: datetime
    devuelto: bool = False


# =========================
# LÓGICA DE PRÉSTAMOS
# =========================

def calcular_disponibilidad(libro: Libro) -> bool:
    return libro.disponible


def tiene_multa_pendiente(estudiante: Estudiante) -> bool:
    return getattr(estudiante, "multas", 0.0) > 0.0


def registrar_prestamo(libro: Libro, estudiante: Estudiante):
    """
    Registra un préstamo. Lanza excepción si el libro no está disponible
    o si el estudiante tiene multas pendientes.
    """
    if not libro.disponible:
        raise Exception("Libro no disponible")

    if tiene_multa_pendiente(estudiante):
        raise Exception("Estudiante tiene multa pendiente")

    prestamo = Prestamo(
        libro=libro,
        estudiante=estudiante,
        fecha_prestamo=datetime.now()
    )

    libro.disponible = False
    estudiante.prestamos.append(prestamo)

    return prestamo


def registrar_devolucion(prestamo: Prestamo, libro: Libro):
    """
    Marca la devolución del libro. Si no hay préstamo, lanza excepción.
    """
    if prestamo is None:
        raise Exception("No existe préstamo")

    prestamo.devuelto = True
    libro.disponible = True

    return True


# =========================
# MULTAS
# =========================

TARIFA_DIA = 500.0


def calcular_multa_por_dias(dias_retraso: int) -> float:
    """
    Calcula la multa por días de retraso.
    """
    if dias_retraso <= 0:
        return 0.0

    return dias_retraso * TARIFA_DIA


def aplicar_multa_a_estudiante(estudiante: Estudiante, monto: float):
    """
    Acumula multas al estudiante.
    """
    if not hasattr(estudiante, "multas"):
        estudiante.multas = 0.0

    estudiante.multas += monto
    return estudiante.multas