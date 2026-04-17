import pytest
import datetime
from biblioteca import (
    registrar_prestamo,
    registrar_devolucion,
    calcular_multa_por_dias,
    Libro,
    Estudiante,
    aplicar_multa_a_estudiante,
    tiene_multa_pendiente,
)

@pytest.mark.regression
class TestPrestamosRegression:

    def test_libro_prestado_no_esta_disponible(self):
        libro = Libro(1, "Clean Code", "Robert Martin")
        estudiante = Estudiante("1", "Carlos")

        registrar_prestamo(libro, estudiante)

        assert libro.disponible == False

    def test_libro_disponible_tras_devolucion(self):
        libro = Libro(2, "Refactoring", "Fowler")
        estudiante = Estudiante("2", "Ana")

        prestamo = registrar_prestamo(libro, estudiante)
        registrar_devolucion(prestamo, libro)

        assert libro.disponible == True

    def test_bug_2024_031_no_disponible_con_prestamo_antiguo(self):
        libro = Libro(3, "DDD", "Evans")
        estudiante = Estudiante("3", "Luis")

        prestamo = registrar_prestamo(libro, estudiante)

        prestamo.fecha_prestamo -= datetime.timedelta(days=45)

        assert libro.disponible == False

    def test_multa_no_afecta_disponibilidad_de_otro_libro(self):
        libro1 = Libro(4, "Libro 1", "Autor")
        libro2 = Libro(5, "Libro 2", "Autor")

        estudiante = Estudiante("4", "Pedro")

        aplicar_multa_a_estudiante(estudiante, 2000)

        assert libro2.disponible == True

    def test_calculo_multa_tres_dias_retraso(self):
        multa = calcular_multa_por_dias(3)
        assert multa == 1500.0

    # --- Valores límite ---

    def test_multa_cero_dias_retraso(self):
        assert calcular_multa_por_dias(0) == 0.0

    def test_multa_dias_negativos_retorna_cero(self):
        assert calcular_multa_por_dias(-5) == 0.0

    def test_multa_numero_grande_de_dias(self):
        assert calcular_multa_por_dias(365) == 365 * 500.0

    # --- Múltiples préstamos ---

    def test_estudiante_puede_tener_multiples_prestamos(self):
        libro_a = Libro(10, "Libro A", "Autor")
        libro_b = Libro(11, "Libro B", "Autor")
        estudiante = Estudiante("10", "Marta")

        registrar_prestamo(libro_a, estudiante)
        registrar_prestamo(libro_b, estudiante)

        assert len(estudiante.prestamos) == 2

    def test_multa_acumulada_en_estudiante(self):
        estudiante = Estudiante("11", "Juan")
        aplicar_multa_a_estudiante(estudiante, 1000.0)
        aplicar_multa_a_estudiante(estudiante, 500.0)
        assert estudiante.multas == 1500.0

    def test_estudiante_sin_multas_no_tiene_pendiente(self):
        estudiante = Estudiante("12", "Laura")
        assert tiene_multa_pendiente(estudiante) is False