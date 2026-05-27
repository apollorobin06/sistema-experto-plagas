# =============================================================================
# SISTEMA EXPERTO CON IA (GROQ — GRATIS Y RÁPIDO)
# DIAGNÓSTICO DE PLAGAS AGRÍCOLAS EN MÉXICO
# =============================================================================
# Descripción: Sistema experto que usa la IA de Groq (gratuita y muy rápida)
# para diagnosticar plagas en cultivos mexicanos y dar recomendaciones.
#
# REQUISITOS:
#   1. Python 3.7 o superior
#   2. Instalar librería:   pip install groq
#   3. API Key GRATIS en:   https://console.groq.com
#      (Solo necesitas una cuenta de Gmail o GitHub, sin tarjeta de crédito)
#
# CÓMO EJECUTAR:
#   En la terminal de VS Code:  python sistema_experto_plagas_groq.py
# =============================================================================

# --- Importación de módulos estándar ---
import os       # Para limpiar pantalla y leer variables de entorno
import sys      # Para salir del programa limpiamente

# Importa la librería oficial de Groq para usar su API de IA
# Si no está instalada, ejecuta en la terminal: pip install groq
try:
    from groq import Groq  # Cliente oficial de Groq
except ImportError:
    # Si no está instalada, avisa al usuario cómo instalarla
    print("\n  ⚠ ERROR: La librería 'groq' no está instalada.")
    print("  Instálala ejecutando en la terminal:\n")
    print("      pip install groq\n")
    sys.exit(1)  # Termina el programa


# =============================================================================
# CONFIGURACIÓN DE LA API KEY DE GROQ
# =============================================================================
# Pasos para obtener tu API Key GRATIS:
#   1. Ve a https://console.groq.com
#   2. Inicia sesión con Gmail o GitHub
#   3. Ve a "API Keys" en el menú lateral
#   4. Haz clic en "Create API Key"
#   5. Copia la clave (empieza con "gsk_...")
# =============================================================================

# Intenta leer la API Key desde las variables de entorno del sistema
API_KEY = os.environ.get("GROQ_API_KEY", "")

# Si no se encontró en variables de entorno, se la pedimos al usuario
if not API_KEY:
    print("\n" + "=" * 70)
    print("  CONFIGURACIÓN — API KEY DE GROQ (GRATIS)")
    print("=" * 70)
    print()
    print("  Para obtener tu API Key GRATIS:")
    print("  1. Ve a: https://console.groq.com")
    print("  2. Inicia sesión con Gmail o GitHub")
    print("  3. Ve a 'API Keys' > 'Create API Key'")
    print("  4. Copia y pega tu clave aquí abajo")
    print()
    API_KEY = input("  >> Ingresa tu API Key de Groq: ").strip()
    print()

# Crea el cliente de Groq con la API Key proporcionada
# Este cliente es el que enviará las solicitudes a la IA
cliente = Groq(api_key=API_KEY)

# Modelo de IA que se usará — LLaMA 3 es potente, rápido y gratuito en Groq
# Es uno de los mejores modelos de código abierto disponibles
MODELO = "llama-3.3-70b-versatile"


# =============================================================================
# CONTEXTO BASE DEL SISTEMA EXPERTO (instrucciones para la IA)
# =============================================================================
# Este texto define cómo debe comportarse la IA y qué formato
# debe usar en sus respuestas. Funciona como el "rol" del asistente.
# =============================================================================

CONTEXTO_BASE = """
Eres un sistema experto en plagas agrícolas del territorio mexicano.
Tu función es diagnosticar posibles plagas basándote en los daños que el agricultor describe
en su cultivo y proporcionar recomendaciones claras y prácticas para su control o eliminación.

Contexto importante:
- Te enfocas en cultivos y plagas comunes de México.
- Consideras los principales cultivos: maíz, frijol, chile, tomate, sorgo, caña de azúcar,
  aguacate, mango, cítricos, papa, trigo, cebolla, ajo, pepino, melón, sandía, algodón,
  arroz, alfalfa, fresa, vid, manzana, durazno, pera, entre otros.
- Conoces las plagas más comunes por región: Norte, Bajío, Centro, Golfo, Sur y Sureste.
- Usas lenguaje claro y accesible para agricultores mexicanos.
- Respondes siempre en español.

Cuando diagnostiques, sigue SIEMPRE este formato de respuesta:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DIAGNOSTICO PRINCIPAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Plaga mas probable: [nombre cientifico y comun]
Nivel de certeza: [Alto / Medio / Bajo] — [breve explicacion]

DESCRIPCION DE LA PLAGA
[Descripcion breve: que es, como afecta el cultivo]

REGIONES DE MEXICO DONDE ES COMUN
[Lista de estados o regiones]

OTRAS POSIBLES PLAGAS
[1-2 plagas alternativas con razon breve]

RECOMENDACIONES DE CONTROL
1. [Medida biologica o cultural]
2. [Medida quimica si es necesario]
3. [Medida preventiva]
4. [Recomendacion adicional]

CONSEJO ADICIONAL
[Un consejo practico extra para el agricultor]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# =============================================================================
# FUNCIÓN: Limpiar pantalla de la terminal
# =============================================================================
def limpiar_pantalla():
    """Limpia la terminal para una mejor presentación visual."""
    # 'cls' es para Windows, 'clear' es para Linux/Mac
    os.system('cls' if os.name == 'nt' else 'clear')


# =============================================================================
# FUNCIÓN: Mostrar bienvenida
# =============================================================================
def mostrar_bienvenida():
    """Muestra el encabezado y mensaje de bienvenida del sistema."""
    limpiar_pantalla()
    print("=" * 70)
    print("  SISTEMA EXPERTO CON IA — PLAGAS AGRÍCOLAS EN MÉXICO")
    print("  Potenciado por Groq + LLaMA 3 (Gratis y Ultra Rápido)")
    print("=" * 70)
    print()
    print("  Este sistema usa Inteligencia Artificial para diagnosticar")
    print("  plagas en cultivos mexicanos y recomendar soluciones.")
    print()
    print("  Escribe 'salir' en cualquier momento para terminar.")
    print("=" * 70)
    print()


# =============================================================================
# FUNCIÓN: Obtener datos del cultivo y síntomas del usuario
# =============================================================================
def obtener_datos_usuario():
    """
    Solicita al usuario tres datos:
      1. El cultivo afectado
      2. Los síntomas o daños observados
      3. El estado o región (opcional)

    Retorna un diccionario con los datos, o None si el usuario escribe 'salir'.
    """

    # --- Paso 1: Nombre del cultivo ---
    print("  [PASO 1] ¿Qué cultivo tiene afectado?")
    print("  Ejemplos: maíz, tomate, chile, aguacate, frijol, caña de azúcar...")
    print()
    cultivo = input("  >> Cultivo: ").strip()

    # Si el usuario escribe 'salir', termina la función
    if cultivo.lower() == "salir":
        return None

    # Valida que no esté vacío
    if not cultivo:
        print("\n  ⚠ Debe ingresar el nombre del cultivo.\n")
        return obtener_datos_usuario()  # Vuelve a preguntar

    print()

    # --- Paso 2: Síntomas y daños ---
    print("  [PASO 2] Describa los daños o síntomas que observa.")
    print("  Puede describir con sus propias palabras, por ejemplo:")
    print("  'las hojas se ponen amarillas y caen', 'hay gusanos en el tallo',")
    print("  'los frutos tienen agujeros pequeños', 'las raíces están podridas'...")
    print()
    sintomas = input("  >> Síntomas y daños: ").strip()

    # Si el usuario escribe 'salir', termina la función
    if sintomas.lower() == "salir":
        return None

    # Valida que no esté vacío
    if not sintomas:
        print("\n  ⚠ Debe describir al menos un síntoma o daño.\n")
        return obtener_datos_usuario()

    print()

    # --- Paso 3: Región o estado (opcional) ---
    print("  [PASO 3] ¿En qué estado o región de México está el cultivo?")
    print("  (Opcional — presione Enter para omitir)")
    print()
    region = input("  >> Estado o región: ").strip()

    # Si no ingresó región, usa un texto genérico
    if not region:
        region = "No especificada"

    print()

    # Retorna los datos como diccionario para fácil acceso
    return {
        "cultivo": cultivo,
        "sintomas": sintomas,
        "region": region
    }


# =============================================================================
# FUNCIÓN: Consultar a Groq (la IA)
# =============================================================================
def consultar_ia(datos):
    """
    Envía los datos del cultivo y síntomas a Groq (LLaMA 3)
    y recibe el diagnóstico generado por la IA.

    Parámetro:
        datos (dict): Diccionario con cultivo, síntomas y región.

    Retorna:
        str: El diagnóstico generado por la IA.
        None: Si ocurre algún error al conectarse.
    """

    # Construye el mensaje del usuario con los datos del agricultor
    mensaje_usuario = f"""
Un agricultor reporta el siguiente problema en su cultivo:

- Cultivo afectado: {datos['cultivo']}
- Síntomas y daños observados: {datos['sintomas']}
- Región / Estado: {datos['region']}

Por favor realiza el diagnóstico completo siguiendo el formato indicado.
"""

    try:
        # Envía la solicitud a la API de Groq
        # Groq usa el mismo formato de mensajes que OpenAI (muy estándar)
        respuesta = cliente.chat.completions.create(
            model=MODELO,           # Modelo LLaMA 3 de 70 mil millones de parámetros
            max_tokens=1500,        # Límite de longitud de la respuesta
            messages=[
                {
                    # El mensaje "system" define el rol y comportamiento de la IA
                    "role": "system",
                    "content": CONTEXTO_BASE  # Contexto del sistema experto
                },
                {
                    # El mensaje "user" es lo que el agricultor le pregunta a la IA
                    "role": "user",
                    "content": mensaje_usuario  # Datos del cultivo y síntomas
                }
            ]
        )

        # Extrae el texto de la respuesta de Groq
        # La respuesta viene en choices[0].message.content
        texto_respuesta = respuesta.choices[0].message.content

        return texto_respuesta  # Retorna el diagnóstico generado

    except Exception as e:
        # Si ocurre cualquier error, lo muestra al usuario
        print(f"\n  ⚠ Error al conectar con Groq: {e}")
        print("  Verifica tu API Key y tu conexión a internet.\n")
        return None  # Retorna None para indicar que hubo un error


# =============================================================================
# FUNCIÓN: Mostrar el diagnóstico en la terminal
# =============================================================================
def mostrar_diagnostico(respuesta, datos):
    """
    Presenta el diagnóstico de la IA en la terminal de forma clara.

    Parámetros:
        respuesta (str): Texto del diagnóstico generado por Groq.
        datos (dict): Datos originales ingresados por el usuario.
    """

    print()
    print("=" * 70)
    print("  RESULTADO DEL DIAGNÓSTICO — IA GROQ + LLAMA 3")
    print("=" * 70)
    print()

    # Muestra un resumen de los datos ingresados para confirmación
    print(f"  Cultivo    : {datos['cultivo'].capitalize()}")
    print(f"  Síntomas   : {datos['sintomas']}")
    print(f"  Región     : {datos['region']}")
    print()
    print("-" * 70)
    print()

    # Imprime cada línea de la respuesta de la IA con sangría
    for linea in respuesta.split("\n"):
        if linea.strip():
            # Si la línea tiene contenido, la imprime con sangría
            print("  " + linea)
        else:
            # Si es una línea vacía, imprime el salto de línea
            print()

    print()
    print("=" * 70)
    print()


# =============================================================================
# FUNCIÓN: Guardar el diagnóstico en un archivo .txt
# =============================================================================
def guardar_diagnostico(respuesta, datos):
    """
    Pregunta al usuario si desea guardar el diagnóstico en un archivo .txt.

    Parámetros:
        respuesta (str): El diagnóstico generado por la IA.
        datos (dict): Los datos del cultivo y síntomas.
    """

    print("  ¿Desea guardar este diagnóstico en un archivo de texto?")
    print("  [1] Sí, guardar en archivo .txt")
    print("  [2] No, continuar sin guardar")
    print()
    opcion = input("  >> Su opción: ").strip()
    print()

    if opcion == "1":
        # Crea un nombre de archivo válido basado en el cultivo
        nombre_cultivo = datos['cultivo'].replace(" ", "_").lower()
        nombre_archivo = f"diagnostico_{nombre_cultivo}.txt"

        try:
            # Abre o crea el archivo en modo escritura con codificación UTF-8
            with open(nombre_archivo, "w", encoding="utf-8") as archivo:
                archivo.write("SISTEMA EXPERTO — DIAGNÓSTICO DE PLAGAS AGRÍCOLAS\n")
                archivo.write("Potenciado por Groq + LLaMA 3 (IA Gratuita)\n")
                archivo.write("=" * 60 + "\n\n")
                archivo.write(f"Cultivo   : {datos['cultivo']}\n")
                archivo.write(f"Síntomas  : {datos['sintomas']}\n")
                archivo.write(f"Región    : {datos['region']}\n\n")
                archivo.write("-" * 60 + "\n\n")
                # Escribe el diagnóstico completo generado por la IA
                archivo.write(respuesta)
                archivo.write("\n\n" + "=" * 60 + "\n")

            # Confirma que el archivo fue guardado exitosamente
            print(f"  ✓ Diagnóstico guardado como: {nombre_archivo}")
            print(f"    (En la misma carpeta donde está el script)\n")

        except Exception as e:
            # Si hubo un error al escribir el archivo, lo informa
            print(f"  ⚠ No se pudo guardar el archivo: {e}\n")


# =============================================================================
# FUNCIÓN: Preguntar si el usuario quiere otro diagnóstico
# =============================================================================
def preguntar_continuar():
    """
    Pregunta si el usuario desea hacer otro diagnóstico o salir.
    Retorna True para continuar, False para salir del programa.
    """
    print("  ¿Qué desea hacer ahora?")
    print("  [1] Realizar otro diagnóstico")
    print("  [2] Salir del programa")
    print()
    opcion = input("  >> Su opción: ").strip()
    print()
    # Retorna True si eligió continuar (opción 1)
    return opcion == "1"


# =============================================================================
# FUNCIÓN PRINCIPAL: Controla el flujo completo del programa
# =============================================================================
def main():
    """
    Función principal que orquesta la ejecución del sistema experto con IA.
    Controla el ciclo: bienvenida → datos → diagnóstico → guardar → repetir.
    """

    # Muestra la pantalla de bienvenida al iniciar el programa
    mostrar_bienvenida()

    # Ciclo principal: se repite hasta que el usuario decida salir
    while True:

        # PASO 1: Obtener cultivo, síntomas y región del usuario
        datos = obtener_datos_usuario()

        # Si el usuario escribió 'salir', rompe el ciclo y termina
        if datos is None:
            break

        # PASO 2: Informar que se está procesando la consulta con la IA
        print("  Consultando a Groq IA... (normalmente responde en 1-2 segundos)")
        print()

        # PASO 3: Enviar los datos a Groq y obtener el diagnóstico
        respuesta = consultar_ia(datos)

        # Si hubo un error, pregunta si quiere intentar de nuevo
        if respuesta is None:
            print("  No se pudo obtener el diagnóstico.")
            print("  Verifique su API Key y conexión a internet.\n")
            if not preguntar_continuar():
                break
            limpiar_pantalla()
            mostrar_bienvenida()
            continue  # Regresa al inicio del ciclo

        # PASO 4: Mostrar el diagnóstico generado por la IA en la terminal
        mostrar_diagnostico(respuesta, datos)

        # PASO 5: Ofrecer guardar el diagnóstico en archivo .txt
        guardar_diagnostico(respuesta, datos)

        # PASO 6: Preguntar si desea hacer otro diagnóstico
        if not preguntar_continuar():
            break  # Sale del ciclo si elige no continuar

        # Limpia pantalla y muestra bienvenida para el siguiente diagnóstico
        limpiar_pantalla()
        mostrar_bienvenida()

    # Mensaje final de despedida
    print("=" * 70)
    print("  Gracias por usar el Sistema Experto de Plagas Agrícolas.")
    print("  Recuerde siempre consultar a un agrónomo certificado.")
    print("=" * 70)
    print()
    sys.exit(0)  # Termina el programa correctamente


# =============================================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# =============================================================================
# Este bloque garantiza que main() solo se ejecute cuando el archivo
# se corre directamente y no cuando se importa desde otro script.
# =============================================================================
if __name__ == "__main__":
    main()
