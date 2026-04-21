# adivina-el-numero
Juego para adivinar un número creado a partir de la función randint

# 🎲 Adivina el Número

Este es un juego escrito en Python donde el usuario tiene 8 intentos para adivinar un número secreto entre el 1 y el 100.

## 💡 Sobre el código

Este proyecto es un ejercicio de lógica y control de flujo. Para su desarrollo implementé:

* **Generación aleatoria:** Uso de la función `randint` de la librería nativa `random` para crear el número secreto en cada partida.
* **Control de flujo (`while`):** Un ciclo que gestiona el límite exacto de 8 intentos, deteniendo el juego si el usuario acierta antes de agotar sus oportunidades usando la instrucción `break`.
* **Manejo de condicionales y validación:** Estructuras `if-elif-else` para guiar al usuario (indicando si el número es "muy grande" o "muy pequeño") y validación de entrada para asegurar que el jugador no gaste intentos con números fuera del rango del 1 al 100 (`if intento not in range...`).
* **F-Strings:** Formateo de cadenas de texto para personalizar la experiencia con el nombre del jugador y mostrar resultados dinámicos.

## 🚀 Cómo ejecutarlo

1. Asegúrate de tener Python instalado en tu computadora.
2. Descarga o clona este repositorio.
3. Ejecuta el archivo desde tu terminal con el comando:
   `python adivina_el_numero.py`
