def obtener_signo_zodiacal(dia, mes):
    if (mes == 1 and dia >= 19) or (mes == 2 and dia <= 15):
        return "Capricornio"
    elif (mes == 2 and dia >= 16) or (mes == 3 and dia <= 11):
        return "Acuario"
    elif (mes == 3 and dia >= 12) or (mes == 4 and dia <= 18):
        return "Piscis"
    elif (mes == 4 and dia >= 19) or (mes == 5 and dia <= 13):
        return "Aries"
    elif (mes == 5 and dia >= 14) or (mes == 6 and dia <= 19):
        return "Tauro"
    elif (mes == 6 and dia >= 20) or (mes == 7 and dia <= 20):
        return "Géminis"
    elif (mes == 7 and dia >= 21) or (mes == 8 and dia <= 9):
        return "Cáncer"
    elif (mes == 8 and dia >= 10) or (mes == 9 and dia <= 15):
        return "Leo"
    elif (mes == 9 and dia >= 16) or (mes == 10 and dia <= 30):
        return "Virgo"
    elif (mes == 10 and dia >= 31) or (mes == 11 and dia <= 22):
        return "Libra"
    elif (mes == 11 and dia >= 23) or (mes == 11 and dia <= 29):
        return "Escorpio"
    elif (mes == 11 and dia >= 30) or (mes == 12 and dia <= 17):
        return "Ofiuco"
    elif (mes == 12 and dia >= 18) or (mes == 1 and dia <= 18):
        return "Sagitario"
    else:
        return "Fecha no válida"

# Solicitar al usuario que ingrese el día y el mes
dia = int(input("Ingresa el día de nacimiento: "))
mes = int(input("Ingresa el mes de nacimiento (en número): "))

# Obtener y mostrar el signo zodiacal
signo = obtener_signo_zodiacal(dia, mes)
print("Tu signo zodiacal es:", signo)

