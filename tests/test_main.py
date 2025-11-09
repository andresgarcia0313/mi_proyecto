"""
Created on 8/11/2025
Tests para el módulo main.
@author: andres
"""

import unittest
from mi_proyecto.main import saludar


class TestSaludar(unittest.TestCase):
    """Pruebas para la función saludar."""
    
    def test_saludar_nombre_simple(self):
        """Verifica que el saludo funcione con nombre simple."""
        print("\n→ Ejecutando: test_saludar_nombre_simple")
        resultado = saludar("Andrés")
        self.assertIn("Andrés", resultado)
        self.assertIn("Hola", resultado)
        print(f"  ✓ Resultado: {resultado}")
    
    def test_saludar_formato(self):
        """Verifica el formato del saludo."""
        print("\n→ Ejecutando: test_saludar_formato")
        resultado = saludar("Test")
        self.assertTrue(resultado.startswith("¡Hola,"))
        print(f"  ✓ Resultado: {resultado}")
    
    def test_saludar_vacio(self):
        """Verifica el comportamiento con string vacío."""
        print("\n→ Ejecutando: test_saludar_vacio")
        resultado = saludar("")
        self.assertIsInstance(resultado, str)
        print(f"  ✓ Resultado: {resultado}")


if __name__ == '__main__':
    # Ejecutar con verbosidad nivel 2
    unittest.main(verbosity=2)