Feature: Sistema de multas por devolución tardía

  Como estudiante de la Universitaria de Colombia
  Quiero conocer y gestionar mis multas
  Para poder planificar mis reservas

  Scenario: Cálculo de multa por 3 días de retraso
    Given un estudiante devuelve un libro con 3 días de retraso
    When el sistema calcula la multa
    Then la multa debe ser 1500 COP

  Scenario: Estudiante sin multa pendiente
    Given un estudiante sin multas
    When consulta su estado
    Then el sistema muestra "Sin multa pendiente"

  Scenario: Estudiante con multa no puede reservar
    Given un estudiante con multa de 2000 COP
    When intenta reservar un libro
    Then el sistema rechaza la reserva
    And muestra mensaje de multa pendiente