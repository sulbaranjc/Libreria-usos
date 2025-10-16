import calcular
# sueldo-neto.py
# Este script calcula el sueldo neto después de aplicar impuestos y deducciones.
def calcular_sueldo_neto(sueldo_bruto, impuestos, deducciones):
    """Calcula el sueldo neto restando impuestos y deducciones del sueldo bruto."""
    return calcular.restar(sueldo_bruto, calcular.sumar(impuestos, deducciones))
# Ejemplo de uso
if __name__ == "__main__":
    sueldo_bruto = 3000.0  # Sueldo bruto mensual
    impuestos = 600.0      # Impuestos mensuales
    deducciones = 200.0    # Otras deducciones mensuales

    sueldo_neto = calcular_sueldo_neto(sueldo_bruto, impuestos, deducciones)
    print(f"Sueldo Neto: {sueldo_neto}")
    calcular.main()