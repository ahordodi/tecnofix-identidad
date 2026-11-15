"""Genera la voz de un reel con ElevenLabs (Eleven v4) a partir de un archivo de texto con etiquetas de emoción.

Uso:
  python herramientas/generar_voz.py GUION.txt SALIDA.mp3 [--voz "Vihan"] [--estabilidad 0.5] [--similitud 0.75]

- GUION.txt: una frase por línea; las etiquetas de ElevenLabs ([excited], [curious], [whispers]…) van al principio
  de cada frase. Las líneas vacías se ignoran.
- La clave se lee de la variable ELEVENLABS_API_KEY, como hace el SDK; nunca va en el código.
  En la nube de Claude Code la clave está guardada como secreto de red y la variable puede tener un valor de relleno.
- Ajustes por defecto: los mismos que se usaron en la web (estabilidad 0,5, similitud 0,75), modelo eleven_v4, español.
"""
import argparse
from pathlib import Path
from elevenlabs import ElevenLabs, VoiceSettings


def buscar_voz(client, nombre):
    for voz in client.voices.get_all().voices:
        if nombre.lower() in voz.name.lower():
            return voz.voice_id, voz.name
    raise SystemExit(f'No se encontró una voz que contenga «{nombre}» en la cuenta.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('guion'); p.add_argument('salida')
    p.add_argument('--voz', default='Vihan'); p.add_argument('--modelo', default='eleven_v4')
    p.add_argument('--estabilidad', type=float, default=.5); p.add_argument('--similitud', type=float, default=.75)
    a = p.parse_args()
    texto = '\n'.join(l.strip() for l in Path(a.guion).read_text(encoding='utf-8').splitlines() if l.strip())
    client = ElevenLabs()
    voice_id, nombre = buscar_voz(client, a.voz)
    audio = client.text_to_speech.convert(
        text=texto, voice_id=voice_id, model_id=a.modelo, language_code='es', output_format='mp3_44100_128',
        voice_settings=VoiceSettings(stability=a.estabilidad, similarity_boost=a.similitud))
    with open(a.salida, 'wb') as f:
        for trozo in audio:
            f.write(trozo)
    print(f'{a.salida} · voz {nombre} · {len(texto)} caracteres enviados')


if __name__ == '__main__':
    main()
