# 🌱 Sistema Experto con IA — Diagnóstico de Plagas Agrícolas en México

Sistema experto que usa Inteligencia Artificial (Groq + LLaMA 3) para diagnosticar plagas en cultivos mexicanos y recomendar soluciones de control. Diseñado para agricultores en zonas vulnerables.

---

## ✨ ¿Qué hace este sistema?

- Recibe el nombre del cultivo afectado, los síntomas observados y la región de México
- Consulta a LLaMA 3 (modelo de IA de 70 mil millones de parámetros) a través de Groq
- Genera un diagnóstico con: plaga más probable, nivel de certeza, regiones donde es común y recomendaciones de control
- Permite guardar el diagnóstico en un archivo `.txt`
- **Completamente gratuito** — sin tarjeta de crédito

---

## 📋 Requisitos

- Python 3.7 o superior
- Conexión a internet
- Una cuenta en [Groq](https://console.groq.com) (gratuita, solo necesitas Gmail o GitHub)

---

## ⚙️ Instalación paso a paso

### 1. Descarga el proyecto

Si tienes Git instalado, abre la terminal y escribe:

```bash
git clone https://github.com/TU_USUARIO/sistema-experto-plagas.git
cd sistema-experto-plagas
```

O bien, descarga el ZIP desde el botón verde **"Code > Download ZIP"** en GitHub y descomprímelo.

---

### 2. Instala las dependencias

En la terminal, dentro de la carpeta del proyecto:

```bash
pip install -r requirements.txt
```

Esto instala automáticamente la librería `groq` que necesita el sistema.

---

### 3. Obtén tu API Key de Groq (gratis)

1. Ve a [https://console.groq.com](https://console.groq.com)
2. Inicia sesión con tu cuenta de Gmail o GitHub
3. En el menú lateral, haz clic en **"API Keys"**
4. Haz clic en **"Create API Key"**
5. Copia la clave generada (empieza con `gsk_...`)

---

### 4. Configura tu API Key

**Opción A — Variable de entorno (recomendada, más segura):**

En Windows (PowerShell):
```powershell
$env:GROQ_API_KEY = "gsk_TU_CLAVE_AQUI"
```

En Mac / Linux:
```bash
export GROQ_API_KEY="gsk_TU_CLAVE_AQUI"
```

> 💡 Si usas esta opción, la clave se carga automáticamente al ejecutar el programa.

**Opción B — Ingresarla manualmente:**

Si no configuras la variable de entorno, el programa te la pedirá al iniciar.

---

### 5. Ejecuta el programa

```bash
python PLAGA.py
```

---

## 🖥️ Ejemplo de uso

```
======================================================================
  SISTEMA EXPERTO CON IA — PLAGAS AGRÍCOLAS EN MÉXICO
  Potenciado por Groq + LLaMA 3 (Gratis y Ultra Rápido)
======================================================================

  [PASO 1] ¿Qué cultivo tiene afectado?
  >> Cultivo: tomate

  [PASO 2] Describa los daños o síntomas que observa.
  >> Síntomas y daños: manchas amarillas en las hojas y puntos blancos en el envés

  [PASO 3] ¿En qué estado o región de México está el cultivo?
  >> Estado o región: Sinaloa

  Consultando a Groq IA... (normalmente responde en 1-2 segundos)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DIAGNÓSTICO PRINCIPAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Plaga más probable: Ácaro Tetraníquido (Tetranychus urticae)
Nivel de certeza: 88% — síntomas clásicos en clima cálido y seco
...
```

---

## 📁 Estructura del proyecto

```
sistema-experto-plagas/
│
├── PLAGA.py            # Código principal del sistema experto
├── requirements.txt    # Librerías necesarias para ejecutar el proyecto
└── README.md           # Este archivo — instrucciones del proyecto
```

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Descripción |
|---|---|
| Python 3 | Lenguaje de programación principal |
| Groq API | Plataforma de IA ultrarrápida y gratuita |
| LLaMA 3 (70B) | Modelo de lenguaje de Meta, usado para el diagnóstico |

---

## ⚠️ Limitaciones

- Requiere conexión a internet
- No reemplaza la consulta con un agrónomo certificado
- Funciona en terminal (sin interfaz gráfica)

---

## 🚀 Trabajo futuro

- [ ] Integración con WhatsApp Business API
- [ ] Interfaz gráfica (GUI) para mayor accesibilidad
- [ ] Soporte para diagnóstico por imágenes (visión computacional)
- [ ] App Android con modelo offline

---

## 📄 Licencia

Este proyecto es de uso educativo y social. Libre para usar, modificar y distribuir con fines no comerciales.
