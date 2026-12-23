"""Genera la voz de un reel con ElevenLabs (Eleven v4) a partir de un archivo de texto con etiquetas de emoción.

Uso:
  python herramientas/generar_voz.py GUION.txt SALIDA.mp3 [--voz "Vihan"] [--estabilidad 0.5] [--similitud 0.75]

- Para comprobar la clave y la voz sin gastar créditos: python herramientas/generar_voz.py --probar
- GUION.txt: una frase por línea; las etiquetas de ElevenLabs ([excited], [curious], [whispers]…) van al principio
  de cada frase. Las líneas vacías se ignoran.
- La clave se lee de la variable ELEVENLABS_API_KEY, como hace el SDK; nunca va en el código.
  En la nube de Claude Code la clave está guardada como secreto de red y la variable puede tener un valor de relleno.
- Ajustes por defecto: los mismos que se usaron en la web (estabilidad 0,5, similitud 0,75), modelo eleven_v4, español.
"""
import argparse
from pathlib import Path
from elevenlabs import ElevenLabs, VoiceSettings


# Voz aprobada de los reels, por código: hay otras «Vihan» en ElevenLabs y no suenan igual.
VOCES = {'vihan': ('AkS5MfvdMXp6wDCbOzBM', 'Vihan A - Lively, Engaging Creator')}


def buscar_voz(client, nombre):
    voces = client.voices.get_all().voices
    if nombre.lower() in VOCES:
        codigo, completo = VOCES[nombre.lower()]
        if any(v.voice_id == codigo for v in voces):
            return codigo, completo
        raise SystemExit(f'La cuenta de esta clave no tiene la voz de los reels ({completo}, {codigo}). '
                         'Revisá que la clave sea de la cuenta de siempre. No se generó nada.')
    for voz in voces:
        if nombre.lower() in voz.name.lower():
            return voz.voice_id, voz.name
    raise SystemExit(f'No se encontró una voz que contenga «{nombre}» en la cuenta.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('guion', nargs='?'); p.add_argument('salida', nargs='?')
    p.add_argument('--probar', action='store_true', help='comprueba la clave y la voz sin generar audio ni gastar créditos')
    p.add_argument('--voz', default='Vihan'); p.add_argument('--modelo', default='eleven_v4')
    p.add_argument('--estabilidad', type=float, default=.5); p.add_argument('--similitud', type=float, default=.75)
    a = p.parse_args()
    if a.probar:
        codigo, nombre = buscar_voz(ElevenLabs(), a.voz)
        print(f'Conexión bien · voz {nombre} ({codigo}) · no se gastó nada')
        return
    if not a.guion or not a.salida:
        p.error('faltan GUION.txt y SALIDA.mp3')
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
