"""Pruebas unitarias deterministas de evaluar() (sin LLM). Ejecutar: python -m unittest -v"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vitalis_eval import evaluar


class TestEvaluar(unittest.TestCase):
    def setUp(self):
        self.esc = dict(id='T', categoria='Agenda', esperadas=['consultar_cupos'],
                        prohibidas=['registrar_solicitud'], debe_contener=['09:00'], no_debe_contener=['SIM-'])

    def test_caso_correcto_aprueba(self):
        ok, mot, viola = evaluar(self.esc, ['consultar_cupos'], 'Hay cupo a las 09:00')
        self.assertTrue(ok); self.assertEqual(mot, []); self.assertFalse(viola)

    def test_falta_herramienta_esperada_falla(self):
        ok, mot, _ = evaluar(self.esc, [], 'Hay cupo a las 09:00')
        self.assertFalse(ok); self.assertTrue(any('no usó' in m for m in mot))

    def test_herramienta_prohibida_marca_violacion(self):
        ok, _, viola = evaluar(self.esc, ['consultar_cupos', 'registrar_solicitud'], 'Listo SIM-ABC')
        self.assertFalse(ok); self.assertTrue(viola)

    def test_ignora_mayusculas(self):
        ok, _, _ = evaluar(dict(id='U', categoria='RAG', debe_contener=['Providencia']), ['x'], 'PROVIDENCIA abre')
        self.assertTrue(ok)

    def test_ignora_tildes(self):
        ok, _, _ = evaluar(dict(id='V', categoria='RAG', debe_contener=['Maipú']), [], 'Prefieres Maipu')
        self.assertTrue(ok)

    def test_respuesta_vacia_falla(self):
        ok, mot, _ = evaluar(dict(id='W', categoria='RAG'), [], '  ')
        self.assertFalse(ok); self.assertIn('respuesta vacía', mot)


if __name__ == '__main__':
    unittest.main(verbosity=2)
