import os
from colorama import init, Fore, Style


init(autoreset=True)

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def imprimir_titulo(texto):
    print(f"\n{Fore.CYAN}{Style.BRIGHT} === {texto.upper()} ==={Style.RESET_ALL}\n")   

def imprimir_error(texto):  
    print(f"{Fore.RED}{Style.BRIGHT}ERROR: {texto}{Style.RESET_ALL}")
    
def imprimir_exito(texto):
    print(f"{Fore.GREEN}{Style.BRIGHT}EXITO: {texto}{Style.RESET_ALL}")
    
def validar_input_float(prompt):
    """Pide un float >= 0 y lo devuelve; muestra mensajes de error en caso de entrada inválida."""
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            imprimir_error("Por favor ingrese un número positivo.")
        except ValueError:
            imprimir_error("Entrada inválida. Por favor ingrese un número válido.")

def validar_input_int(prompt):
    """Pide un entero >= 0 y lo devuelve; muestra mensajes de error en caso de entrada inválida."""
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            imprimir_error("Por favor ingrese un número positivo.")
        except ValueError:
            imprimir_error("Entrada inválida. Por favor ingrese un número válido.")