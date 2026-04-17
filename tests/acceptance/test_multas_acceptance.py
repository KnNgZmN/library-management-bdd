import pytest
from biblioteca import (
    Libro,
    Estudiante,
    registrar_prestamo,
    registrar_devolucion,
    calcular_multa_por_dias,
    aplicar_multa_a_estudiante,
    tiene_multa_pendiente,
)

@pytest.mark.acceptance
class TestMultasAcceptance:

    def test_calculo_multa_escenario_real(self):
        dias_retraso = 3
        multa = calcular_multa_por_dias(dias_retraso)
        assert multa == 1500.0

    def test_flujo_prestamo_y_devolucion(self):
        libro = Libro(1, "Clean Code", "Robert Martin")
        estudiante = Estudiante("1", "Carlos")

        prestamo = registrar_prestamo(libro, estudiante)
        assert libro.disponible is False

        registrar_devolucion(prestamo, libro)
        assert libro.disponible is True

    def test_no_se_puede_prestar_libro_no_disponible(self):
        libro = Libro(1, "Clean Code", "Robert Martin")
        estudiante1 = Estudiante("1", "Carlos")
        estudiante2 = Estudiante("2", "Ana")

        registrar_prestamo(libro, estudiante1)

        with pytest.raises(Exception):
            registrar_prestamo(libro, estudiante2)

    def test_flujo_completo_con_multa(self):
        libro = Libro(1, "Clean Code", "Robert Martin")
        estudiante = Estudiante("1", "Carlos")

        prestamo = registrar_prestamo(libro, estudiante)
        registrar_devolucion(prestamo, libro)

        multa = calcular_multa_por_dias(4)
        aplicar_multa_a_estudiante(estudiante, multa)

        assert libro.disponible is True
        assert multa == 2000.0
        assert estudiante.multas == 2000.0

    def test_no_se_puede_devolver_libro_sin_prestamo(self):
        libro = Libro(1, "Clean Code", "Robert Martin")

        with pytest.raises(Exception):
            registrar_devolucion(None, libro)

    def test_estudiante_con_multa_no_puede_reservar(self):
        libro = Libro(1, "Clean Code", "Robert Martin")
        estudiante = Estudiante("1", "Carlos")
        aplicar_multa_a_estudiante(estudiante, 2000.0)

        assert tiene_multa_pendiente(estudiante) is True
        with pytest.raises(Exception, match="multa pendiente"):
            registrar_prestamo(libro, estudiante)

