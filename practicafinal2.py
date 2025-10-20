# Paso 1: Solicitar al usuraio las medidas del mueble en centímetros

medida_en_cms = float(input("Ingrese las medidas de la pieza del mueble (en centímetros): "))

# Paso 2: Convertir las medidas de centímetros a pulgadas

medida_en_pulgadas = medida_en_cms / 2.54

# Paso 3: Mostrar las medidas convertidas en pulgadas al usuraio

print("Las medidas en pulgadas de la pieza ingresada son: ", medida_en_pulgadas)