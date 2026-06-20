# Sistema de Reserva de Salas Corporativas mediante Chatbot

## Descripción

Este proyecto consiste en el desarrollo de un chatbot en Python para automatizar el proceso de reserva de salas de reuniones corporativas.

El sistema fue desarrollado como parte de un Trabajo Práctico Integrador y simula el funcionamiento de un chatbot capaz de:

* Solicitar una fecha y horario de reserva.
* Validar las entradas del usuario.
* Consultar la disponibilidad de las salas.
* Ofrecer horarios alternativos en caso de no existir disponibilidad.
* Registrar la reserva realizada.
* Mantener el estado de la conversación mediante una Máquina de Estados Finitos (FSM).

El chatbot se ejecuta desde la consola y utiliza archivos externos para almacenar la información de las salas y las respuestas del sistema.

---

## Tecnologías Utilizadas

* Python 3
* CSV
* JSON
* Máquina de Estados Finitos (FSM)

---

## Estructura del Proyecto

```text
proyecto/
│
├── main.py
│
├── datos/
│   ├── salas_de_conferencias.csv
│   └── respuestas_chatbot.json
│
└── README.md
```

---

## Archivos Utilizados

### salas_de_conferencias.csv

Almacena la información de las salas:

* ID de la sala
* Fecha
* Horario
* Disponibilidad

### respuestas_chatbot.json

Contiene todos los mensajes utilizados por el chatbot para facilitar su mantenimiento y personalización.

---

## Requisitos

* Python 3.10 o superior.

Verificar la instalación:

```bash
python --version
```

o

```bash
python3 --version
```

---

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/Danielth132/TP_Integrador_Organizacion_Empresarial.git
```

2. Ingresar al directorio del proyecto:

```bash
cd TP_Integrador_Organizacion_Empresarial
```

---

## Ejecución

Desde la carpeta del proyecto ejecutar:

```bash
python main.py
```

o en algunos sistemas:

```bash
python3 main.py
```

---

## Funcionamiento General

1. El usuario inicia la conversación.
2. El chatbot solicita una fecha.
3. El chatbot valida que la fecha sea correcta y corresponda a un día hábil.
4. El chatbot solicita un horario entre las 08:00 y las 22:00 horas.
5. Se consulta la disponibilidad de las salas.
6. Si existe disponibilidad, se registra la reserva.
7. Si no existe disponibilidad, se ofrecen alternativas.
8. El proceso finaliza con una confirmación o una cancelación.

---

## Máquina de Estados Implementada

* ESPERANDO_INICIO
* SOLICITANDO_FECHA
* SOLICITANDO_HORARIO
* CONSULTANDO_DISPONIBILIDAD
* OFRECIENDO_ALTERNATIVA
* ESPERANDO_CONFIRMACION
* FINALIZADO

---

## Autores

Trabajo Práctico Integrador – Automatización de Procesos mediante Chatbots.

Desarrollado por:

* Daniel Torres