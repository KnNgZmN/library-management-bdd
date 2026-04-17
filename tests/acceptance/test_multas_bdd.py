import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from biblioteca import (
    Libro,
    Estudiante,
    registrar_prestamo,
    calcular_multa_por_dias,
    aplicar_multa_a_estudiante,
    tiene_multa_pendiente,
)

scenarios("../../src/features/multas.feature")


# ── Scenario: Cálculo de multa por 3 días de retraso ──────────────────────────

@given(parsers.parse("un estudiante devuelve un libro con {dias:d} días de retraso"), target_fixture="estudiante_con_retraso")
def estudiante_con_retraso(dias):
    return {"dias": dias}


@when("el sistema calcula la multa", target_fixture="multa_calculada")
def calcular(estudiante_con_retraso):
    return calcular_multa_por_dias(estudiante_con_retraso["dias"])


@then(parsers.parse("la multa debe ser {monto:d} COP"))
def verificar_multa(multa_calculada, monto):
    assert multa_calculada == float(monto)


# ── Scenario: Estudiante sin multa pendiente ──────────────────────────────────

@given("un estudiante sin multas", target_fixture="estudiante_limpio")
def estudiante_sin_multas():
    return Estudiante("99", "Sin Multas")


@when("consulta su estado", target_fixture="estado_multa")
def consultar_estado(estudiante_limpio):
    return "Sin multa pendiente" if not tiene_multa_pendiente(estudiante_limpio) else "Multa pendiente"


@then(parsers.parse('el sistema muestra "{mensaje}"'))
def verificar_mensaje(estado_multa, mensaje):
    assert estado_multa == mensaje


# ── Scenario: Estudiante con multa no puede reservar ─────────────────────────

@given(parsers.parse("un estudiante con multa de {monto:d} COP"), target_fixture="estudiante_con_multa")
def estudiante_multado(monto):
    est = Estudiante("98", "Con Multa")
    aplicar_multa_a_estudiante(est, float(monto))
    return est


@when("intenta reservar un libro", target_fixture="resultado_reserva")
def intentar_reserva(estudiante_con_multa):
    libro = Libro(99, "Cualquier Libro", "Autor")
    try:
        registrar_prestamo(libro, estudiante_con_multa)
        return {"error": None}
    except Exception as e:
        return {"error": str(e)}


@then("el sistema rechaza la reserva")
def verificar_rechazo(resultado_reserva):
    assert resultado_reserva["error"] is not None


@then("muestra mensaje de multa pendiente")
def verificar_mensaje_multa(resultado_reserva):
    assert "multa pendiente" in resultado_reserva["error"].lower()
