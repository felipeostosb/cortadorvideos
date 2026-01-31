import subprocess
from pathlib import Path

def procesar_videos():
    # 1. Configuración de carpetas
    base_dir = Path.cwd() # Carpeta actual
    input_dir = base_dir / "videos_input"
    output_dir = base_dir / "videos_output"
    executable = base_dir / "ae.exe" # Tu archivo descargado

    # 2. Verificar que todo existe
    if not executable.exists():
        print(f"❌ ERROR: No encuentro el archivo 'ae.exe' en {base_dir}")
        return

    input_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)

    # 3. Extensiones de video a buscar
    extensiones = {".mp4", ".mov", ".mkv", ".avi"}
    videos_encontrados = [f for f in input_dir.iterdir() if f.suffix.lower() in extensiones]

    if not videos_encontrados:
        print(f"⚠️ No hay videos en la carpeta '{input_dir.name}'.")
        print("   👉 Pon un video ahí para empezar.")
        return

    print(f"🚀 Encontrados {len(videos_encontrados)} videos. Empezando...")

    # 4. Bucle de procesamiento
    for archivo in videos_encontrados:
        print(f"\n🎬 Procesando: {archivo.name}...")
        
        # COMANDO:
        # --margin 0.2sec: Deja 0.2s de aire antes/después del corte (suena más natural)
        # --export: Por defecto exporta video, pero puedes cambiarlo a premiere/resolve
        comando = [
            str(executable), 
            str(archivo),
            "--output", str(output_dir / archivo.name),
            "--margin", "0.2sec",
            "--no-open" # Para que no abra el video al terminar
        ]
        
        try:
            # Ejecutamos el comando y esperamos a que termine
            subprocess.run(comando, check=True)
            print(f"✅ LISTO: {archivo.name} guardado en /videos_output")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error al procesar {archivo.name}.")
            print("   (Asegúrate de tener FFmpeg instalado si esto falla)")

if __name__ == "__main__":
    procesar_videos()