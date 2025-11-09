#!/usr/bin/env python3
'''
Created on 8/11/2025
Módulo principal de mi_proyecto.

Este módulo contiene la función principal del programa.
@author: andres
'''
def saludar(nombre: str) -> str:
    """
    Genera un saludo personalizado.
    
    Args:
        nombre: Nombre de la persona a saludar.
        
    Returns:
        Mensaje de saludo formateado.
    """
    return f"¡Hola, {nombre}! Bienvenido a mi proyecto Python."


def main() -> None:
    """
    Función principal del programa.
    """
    print("=" * 50)
    print("MI PROYECTO PYTHON")
    print("=" * 50)
    
    nombre = input("\n¿Cómo te llamas? ")
    mensaje = saludar(nombre)
    print(f"\n{mensaje}\n")


if __name__ == '__main__':
    main()