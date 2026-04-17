import pytest
from simulador_api import SimuladorAPIBiblioteca

@pytest.mark.smoke
class TestBibliotecaSmoke:

    def setup_method(self):
        self.api = SimuladorAPIBiblioteca(estado='ok')

    def test_01_api_disponible(self):
        respuesta = self.api.get('/api/health')
        assert respuesta.status_code == 200

    def test_02_login_funciona(self):
        respuesta = self.api.post('/api/auth/login', {
            'email': 'test@uni.edu.co',
            'password': '123'
        })
        assert respuesta.status_code == 200

    def test_03_listar_libros_responde(self):
        respuesta = self.api.get('/api/libros')
        assert respuesta.status_code in [200, 401]

    def test_04_base_de_datos_conectada(self):
        respuesta = self.api.get('/api/health/db')
        assert respuesta.status_code == 200

    def test_05_modulo_multas_responde(self):
        respuesta = self.api.get('/api/multas/2024-001')
        assert respuesta.status_code != 500