# 🎬 Cortador de Videos Automático

Este script procesa videos automáticamente utilizando `ae.exe` (Auto-Editor) para eliminar silencios y optimizar el contenido.

## 📋 Requisitos Previos

1.  **Python 3.10+** instalado.
2.  **FFmpeg** instalado y agregado al PATH (necesario para Auto-Editor).
3.  **ae.exe**: Debes tener el ejecutable de Auto-Editor en la raíz del proyecto.

## 🚀 Instalación y Uso

1.  **Clona este repositorio** (o descarga el código).
2.  **Prepara tus archivos**:
    *   Coloca el archivo `ae.exe` en la carpeta principal del proyecto.
    *   Crea una carpeta llamada `videos_input` si no existe.
3.  **Ejecuta el script**:
    ```bash
    python main.py
    ```
4.  **Proceso**:
    *   El script detectará los videos en `videos_input`.
    *   Procesará cada video eliminando silencios (margen de 0.2s).
    *   Guardará los resultados en `videos_output`.

## 📂 Estructura del Proyecto

*   `main.py`: Script principal de orquestación.
*   `videos_input/`: Carpeta para tus videos originales (ignorada en git).
*   `videos_output/`: Carpeta donde aparecen los videos editados (ignorada en git).
*   `ae.exe`: Ejecutable del motor de edición (ignorado en git).

## ⚠️ Nota
Asegúrate de no subir `ae.exe` ni tus videos a GitHub, ya que son archivos pesados. El archivo `.gitignore` ya está configurado para evitarlos.

Descargarlo de aqui y renombrarlo a `ae.exe` y colocarlo en la carpeta al lado de main.py:
https://github.com/WyattBlue/auto-editor/releases/download/29.3.1/auto-editor-windows-amd64.exe
