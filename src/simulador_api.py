class RespuestaSimulada:
    """
    Simula una respuesta HTTP tipo requests.
    """
    def __init__(self, status_code: int, json_data=None):
        self.status_code = status_code
        self._json = json_data or {}

    def json(self):
        return self._json


class SimuladorAPIBiblioteca:
    """
    Simulador de API para pruebas smoke.
    No usa HTTP real, solo simula respuestas.
    """

    def __init__(self, estado="ok"):
        self.estado = estado

    def get(self, endpoint: str):
        """
        Simula peticiones GET.
        """
        if self.estado != "ok":
            return RespuestaSimulada(500, {"error": "API caída"})

        if endpoint == "/api/health":
            return RespuestaSimulada(200, {"status": "ok"})

        if endpoint == "/api/libros":
            return RespuestaSimulada(200, {"libros": []})

        if endpoint == "/api/health/db":
            return RespuestaSimulada(200, {"db": "conectada"})

        if endpoint.startswith("/api/multas/"):
            return RespuestaSimulada(200, {"multa": 0})

        return RespuestaSimulada(404, {"error": "endpoint no encontrado"})

    def post(self, endpoint: str, data: dict):
        """
        Simula peticiones POST.
        """
        if self.estado != "ok":
            return RespuestaSimulada(500, {"error": "API caída"})

        if endpoint == "/api/auth/login":
            if data.get("email") and data.get("password"):
                return RespuestaSimulada(200, {"token": "fake-token"})
            return RespuestaSimulada(401, {"error": "credenciales inválidas"})

        return RespuestaSimulada(404, {"error": "endpoint no encontrado"})