print("----- PROMEDIO DE NOTAS -----")


def calcular_promedio(a,b,c):
    return (a+b+c)/3

def estado_estudiante(p):
    if p < 4:
        return "Reprobado"
    else:
        return "Aprobado"

n1 = float(input("Ingrese su primera nota: "))
n2 = float(input("Ingrese su segunda nota: "))
n3 = float(input("Ingrese su tercera nota: "))
print()

promedio = calcular_promedio(n1,n2,n3)
estado = estado_estudiante(promedio)

print(f"¡{estado}! con promedio {round(promedio,1)}")
