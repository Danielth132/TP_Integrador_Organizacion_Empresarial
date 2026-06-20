
import csv
import json
from datetime import datetime


# ==========================
# CARGA DE ARCHIVOS
# ==========================

with open("datos/respuestas_chatbot.json", "r", encoding="utf-8") as archivo:
    respuestas = json.load(archivo)


def cargar_salas():
    salas = []

    with open(
        "datos/salas_de_conferencias.csv",
        "r",
        encoding="utf-8"
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:
            salas.append(fila)

    return salas


# ==========================
# VALIDACIONES
# ==========================

def validar_fecha(fecha):

    try:
        fecha_obj = datetime.strptime(fecha, "%d/%m/%y")

        # lunes=0 domingo=6
        if fecha_obj.weekday() > 4:
            return False

        return True

    except ValueError:
        return False


def validar_horario(hora):

    try:
        hora = int(hora)

        if 8 <= hora <= 22:
            return True

        return False

    except ValueError:
        return False


# ==========================
# CONSULTA DE SALAS
# ==========================

def buscar_sala(fecha, hora, salas):

    for sala in salas:

        if (
            sala["fecha"] == fecha
            and sala["horario"] == str(hora)
            and sala["libre"].lower() == "si"
        ):
            return sala

    return None


def buscar_alternativa(fecha, salas):

    for sala in salas:

        if (
            sala["fecha"] == fecha
            and sala["libre"].lower() == "si"
        ):
            return sala

    return None


def registrar_reserva(sala, salas):

    for s in salas:

        if s["id_sala"] == sala["id_sala"]:
            s["libre"] = "no"

    with open(
        "datos/salas_de_conferencias.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as archivo:

        campos = [
            "id_sala",
            "fecha",
            "horario",
            "libre"
        ]

        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(salas)


# ==========================
# CHATBOT
# ==========================

salas = cargar_salas()

estado = "ESPERANDO_INICIO"

fecha = ""
horario = ""

print(respuestas["bienvenida"])

while estado != "FINALIZADO":

    print(f"\nEstado actual: {estado}")

    if estado == "ESPERANDO_INICIO":

        input("Presione ENTER para comenzar...")
        estado = "SOLICITANDO_FECHA"

    elif estado == "SOLICITANDO_FECHA":

        fecha = input(
            respuestas["pedir_fecha"]
        )

        if validar_fecha(fecha):
            estado = "SOLICITANDO_HORARIO"
        else:
            print(
                respuestas["fecha_invalida"]
            )

    elif estado == "SOLICITANDO_HORARIO":

        horario = input(
            respuestas["pedir_horario"]
        )

        if validar_horario(horario):
            estado = "CONSULTANDO_DISPONIBILIDAD"
        else:
            print(
                respuestas["horario_invalido"]
            )

    elif estado == "CONSULTANDO_DISPONIBILIDAD":

        sala = buscar_sala(
            fecha,
            horario,
            salas
        )

        if sala:

            registrar_reserva(
                sala,
                salas
            )

            print(
                f"Sala {sala['id_sala']} reservada."
            )

            print(
                respuestas["confirmada"]
            )

            estado = "FINALIZADO"

        else:

            estado = "OFRECIENDO_ALTERNATIVA"

    elif estado == "OFRECIENDO_ALTERNATIVA":

        alternativa = buscar_alternativa(
            fecha,
            salas
        )

        if alternativa is None:

            print(
                respuestas["sin_disponibilidad"]
            )

            estado = "FINALIZADO"

        else:

            print(
                respuestas["ofrecer_alternativa"]
            )

            print(
                f"Sala: {alternativa['id_sala']}"
            )

            print(
                f"Horario: {alternativa['horario']}:00"
            )

            respuesta = input(
                "¿Desea reservarla? (s/n): "
            ).lower()

            if respuesta == "s":

                registrar_reserva(
                    alternativa,
                    salas
                )

                print(
                    respuestas["confirmada"]
                )

            else:
                print(
                    respuestas["cancelada"]
                )

            estado = "FINALIZADO"

print("\nProceso finalizado.")