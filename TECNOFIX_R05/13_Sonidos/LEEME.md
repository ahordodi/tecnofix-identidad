# Biblioteca de sonidos TECNOFIX

Música y efectos con licencia **CC0 1.0** (dominio público: se pueden usar en publicaciones comerciales, sin dar crédito ni pedir permiso),
bajados de [Freesound](https://freesound.org). Son las vistas previas en alta calidad (mp3); el archivo original sin comprimir se baja a mano desde el enlace de cada sonido, con cuenta de Freesound.

- `manifiesto.json`: todos los datos de cada archivo (autor, enlace, licencia, duración, volumen en LUFS, pico, etiquetas).
- Buscar más: `python3 -I herramientas/freesound_buscar.py salida.json` · bajar una selección: `python3 -I herramientas/freesound_bajar.py candidatos.json DESTINO` (editá las listas dentro de cada script).
- Los efectos están cargados como biblioteca `TECNOFIX` de la skill `real-sfx` (`.claude/skills/real-sfx/config.json`). Si se agregan efectos, reindexar con
  `python3 .claude/skills/real-sfx/scripts/setup.py scan`.
- El volumen varía mucho entre temas (de −28 a −8 LUFS): al usarlos en un reel, ajustá el nivel antes de mezclar (por ejemplo `ffmpeg -af loudnorm=I=-20`).
- La licencia CC0 la declara quien sube el sonido. Se eligieron los más descargados y valorados y se descartaron los que usan samples conocidos. Escuchalos antes de usarlos y anotá acá los favoritos.
- Rotación: no repetir la música del reel anterior (ver `09_Publicaciones/*/LEEME.md`).

## musica/alegre (6)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `little_happy_tune_22_10_fs335361.mp3` | 40.1 s | -18.3 | [Little, happy tune - 22.10.2015](https://freesound.org/people/cabled_mess/sounds/335361/) | cabled_mess |
| `fun_dancetrack_fs320089.mp3` | 75.47 s | -11.6 | [fun dancetrack](https://freesound.org/people/evanjones4/sounds/320089/) | evanjones4 |
| `full_of_energy_fs520192.mp3` | 34.82 s | -18.5 | [Full of Energy](https://freesound.org/people/code_box/sounds/520192/) | code_box |
| `tropicorp_advertisement_fs561190.mp3` | 37.69 s | -16.3 | [Tropicorp Advertisement](https://freesound.org/people/code_box/sounds/561190/) | code_box |
| `ukulele_jingle_fs389758.mp3` | 32.64 s | -26.3 | [ukulele jingle.wav](https://freesound.org/people/buzbe20/sounds/389758/) | buzbe20 |
| `cute_happy_background_music_fs666720.mp3` | 184.74 s | -17.4 | [Cute Happy Background Music](https://freesound.org/people/Seth_Makes_Sounds/sounds/666720/) | Seth_Makes_Sounds |

## musica/electronica (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `electrohouse_cheesy_fs51278.mp3` | 61.47 s | -8.8 | [ElectroHouse Cheesy.wav](https://freesound.org/people/RutgerMuller/sounds/51278/) | RutgerMuller |
| `space_arp_f_chords_fs473996.mp3` | 150.86 s | -10.9 | [Space Arp F Chords.wav](https://freesound.org/people/BuytheField/sounds/473996/) | BuytheField |
| `melodic_synths_fs330830.mp3` | 56.48 s | -17.1 | [Melodic Synths](https://freesound.org/people/cassn003/sounds/330830/) | cassn003 |
| `dx7_synthwave_chords_fs554256.mp3` | 46.86 s | -17.2 | [DX7 SynthWave Chords](https://freesound.org/people/ValentinSosnitskiy/sounds/554256/) | ValentinSosnitskiy |
| `beach_dance_edm_dance_cinematic_party_el_fs607304.mp3` | 35.86 s | -12.1 | [Beach Dance - EDM Dance Cinematic Party Eletro Chill Happy 120bpm Music - EQ Mastered.wav](https://freesound.org/people/szegvari/sounds/607304/) | szegvari |

## musica/funky (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `strolling_stripes_fs520845.mp3` | 31.97 s | -13.3 | [Strolling Stripes](https://freesound.org/people/code_box/sounds/520845/) | code_box |
| `arcade_aroma_fs614130.mp3` | 72.39 s | -8.3 | [Arcade Aroma](https://freesound.org/people/Touda/sounds/614130/) | Touda |
| `wah_clavinet_funky_fs168578.mp3` | 26.98 s | -16.6 | [Wah clavinet funky](https://freesound.org/people/EKVelika/sounds/168578/) | EKVelika |

## musica/lofi (6)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `chill_background_music_fs670039.mp3` | 150.05 s | -17.9 | [Chill Background Music](https://freesound.org/people/Seth_Makes_Sounds/sounds/670039/) | Seth_Makes_Sounds |
| `easy_going_music_loop_fs691837.mp3` | 188.26 s | -16.9 | [Easy Going Music Loop](https://freesound.org/people/Seth_Makes_Sounds/sounds/691837/) | Seth_Makes_Sounds |
| `chill_lofi_beat_70bpm_fs659451.mp3` | 55.9 s | -16.9 | [Chill Lofi Beat 70bpm](https://freesound.org/people/Seth_Makes_Sounds/sounds/659451/) | Seth_Makes_Sounds |
| `hip_hop_beat_chill_calm_music_fs264081.mp3` | 133.36 s | -13.0 | [Hip Hop beat Chill , calm, music](https://freesound.org/people/klaudux/sounds/264081/) | klaudux |
| `lo_fi_type_beat_freelncr_fs561282.mp3` | 154.46 s | -15.5 | [Lo-fi Type Beat FREELNCR](https://freesound.org/people/freelncr/sounds/561282/) | freelncr |
| `chill_lofi_melody_loop_95_bpm_fs629147.mp3` | 40.46 s | -11.2 | [Chill Lofi Melody Loop 95 BPM.wav](https://freesound.org/people/holizna/sounds/629147/) | holizna |

## musica/hiphop (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `electro_hip_hop_beat_fs719540.mp3` | 101.04 s | -15.1 | [Electro Hip Hop Beat](https://freesound.org/people/Seth_Makes_Sounds/sounds/719540/) | Seth_Makes_Sounds |
| `over_loaded_hiphop_instrumental_fs790942.mp3` | 60.08 s | -11.2 | [Over Loaded / Hiphop Instrumental](https://freesound.org/people/kontraamusic/sounds/790942/) | kontraamusic |
| `outside_the_box_hiphop_instrumental_fs790954.mp3` | 60.08 s | -8.5 | [Outside The Box / Hiphop Instrumental](https://freesound.org/people/kontraamusic/sounds/790954/) | kontraamusic |

## musica/tecnologia (4)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `corporate_company_introduction_video_fs524308.mp3` | 58.7 s | -28.3 | [Corporate company introduction video](https://freesound.org/people/Bertsz/sounds/524308/) | Bertsz |
| `wandering_fs455855.mp3` | 289.54 s | -19.1 | [Wandering](https://freesound.org/people/Andrewkn/sounds/455855/) | Andrewkn |
| `cosmic_glow_fs391438.mp3` | 277.76 s | -15.2 | [Cosmic Glow](https://freesound.org/people/Andrewkn/sounds/391438/) | Andrewkn |
| `scanner_reel_fs466445.mp3` | 131.57 s | -18.8 | [Scanner Reel.wav](https://freesound.org/people/makenoisemusic/sounds/466445/) | makenoisemusic |

## efectos/whoosh (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `whoosh_fs60013.mp3` | 0.47 s | -18.0 | [Whoosh](https://freesound.org/people/qubodup/sounds/60013/) | qubodup |
| `woosh_fs683096.mp3` | 1.75 s | -24.2 | [Woosh](https://freesound.org/people/florianreichelt/sounds/683096/) | florianreichelt |
| `quick_woosh_fs683101.mp3` | 2.09 s | -23.1 | [quick woosh](https://freesound.org/people/florianreichelt/sounds/683101/) | florianreichelt |
| `swipe_whoosh_fs60007.mp3` | 0.5 s | -17.8 | [Swipe Whoosh](https://freesound.org/people/qubodup/sounds/60007/) | qubodup |
| `swoosh_fs169867.mp3` | 2.35 s | -19.1 | [swoosh](https://freesound.org/people/Halgrimm/sounds/169867/) | Halgrimm |

## efectos/pop (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `pop_made_by_duffybro_fs319107.mp3` | 2.22 s | -27.5 | [Pop (made by DuffyBro)](https://freesound.org/people/DuffyBro/sounds/319107/) | DuffyBro |
| `plop_fs447910.mp3` | 0.29 s | — | [Plop!](https://freesound.org/people/Breviceps/sounds/447910/) | Breviceps |
| `cartoon_pop_or_drip_fs221091.mp3` | 0.19 s | — | [cartoon pop or drip](https://freesound.org/people/AlaskaRobotics/sounds/221091/) | AlaskaRobotics |
| `pop_sound_fs401542.mp3` | 0.29 s | — | [Pop Sound](https://freesound.org/people/ConarB13/sounds/401542/) | ConarB13 |
| `toony_pops_fs321163.mp3` | 0.38 s | — | [TOONY pops.wav](https://freesound.org/people/mikala_oidua/sounds/321163/) | mikala_oidua |

## efectos/click (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `mouse_click_sound_fs678248.mp3` | 1.28 s | -23.7 | [Mouse Click Sound.mp3](https://freesound.org/people/Pixeliota/sounds/678248/) | Pixeliota |
| `menu_selection_click_fs171697.mp3` | 0.26 s | — | [Menu Selection Click](https://freesound.org/people/NenadSimic/sounds/171697/) | NenadSimic |
| `videogame_menu_button_click_fs342200.mp3` | 0.18 s | — | [Videogame Menu BUTTON CLICK](https://freesound.org/people/Christopherderp/sounds/342200/) | Christopherderp |
| `mouse_click_fs256455.mp3` | 0.34 s | — | [Mouse Click](https://freesound.org/people/HunteR4708/sounds/256455/) | HunteR4708 |
| `ui_button_click_fs467951.mp3` | 0.16 s | — | [UI Button Click](https://freesound.org/people/benzix2/sounds/467951/) | benzix2 |

## efectos/ding (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `soft_notifications_bell_highding_fs571512.mp3` | 0.77 s | -38.6 | [Soft-Notifications - Bell - HighDing.mp3](https://freesound.org/people/LegitCheese/sounds/571512/) | LegitCheese |
| `soft_notifications_bell_ding_dong_fs571513.mp3` | 0.86 s | -37.3 | [Soft-Notifications - Bell - Ding-Dong.mp3](https://freesound.org/people/LegitCheese/sounds/571513/) | LegitCheese |
| `victory_chime_fs717771.mp3` | 0.84 s | -7.1 | [victory chime](https://freesound.org/people/1bob/sounds/717771/) | 1bob |
| `achievment_chimes_fs635665.mp3` | 6.45 s | -32.7 | [Achievment Chimes.wav](https://freesound.org/people/LaurenPonder/sounds/635665/) | LaurenPonder |
| `triangle_open_03_fs349502.mp3` | 5.26 s | -31.8 | [Triangle_Open_03](https://freesound.org/people/cabled_mess/sounds/349502/) | cabled_mess |

## efectos/error (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `wrong_answer_fs648462.mp3` | 1.1 s | -8.1 | [Wrong Answer](https://freesound.org/people/-Andreas/sounds/648462/) | -Andreas |
| `wrong_buzzer_fs331912.mp3` | 0.52 s | -4.0 | [Wrong Buzzer](https://freesound.org/people/KevinVG207/sounds/331912/) | KevinVG207 |
| `acess_denied_buzz_fs419023.mp3` | 0.34 s | — | [acess denied buzz](https://freesound.org/people/Jacco18/sounds/419023/) | Jacco18 |

## efectos/glitch (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `tv_glitch_fs534695.mp3` | 7.39 s | -12.6 | [TV glitch](https://freesound.org/people/humanhasbeenneutralized/sounds/534695/) | humanhasbeenneutralized |
| `glitch_01_fs237607.mp3` | 0.44 s | — | [Glitch 01](https://freesound.org/people/JacksonMiller0/sounds/237607/) | JacksonMiller0 |
| `glitch_computer_fs434657.mp3` | 2.93 s | -26.0 | [Glitch Computer](https://freesound.org/people/TheMinkman/sounds/434657/) | TheMinkman |
| `digital_glitches_fs349900.mp3` | 6.77 s | -31.4 | [Digital Glitches](https://freesound.org/people/dotY21/sounds/349900/) | dotY21 |
| `electric_static_interference_sound_fs347698.mp3` | 2.77 s | -24.5 | [Electric static interference sound](https://freesound.org/people/dotY21/sounds/347698/) | dotY21 |

## efectos/teclado (4)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `typing_fs323432.mp3` | 8.72 s | -37.5 | [typing](https://freesound.org/people/Alivvie/sounds/323432/) | Alivvie |
| `digital_typing_fs416777.mp3` | 1.03 s | -15.7 | [digital_typing.wav](https://freesound.org/people/Sky_Motion/sounds/416777/) | Sky_Motion |
| `iphone_text_type_keypress_keyboard_fs640365.mp3` | 8.57 s | -28.0 | [iPhone text type keypress keyboard](https://freesound.org/people/jordanielmills/sounds/640365/) | jordanielmills |
| `keyboard5_fs194799.mp3` | 0.44 s | -25.6 | [keyboard5.wav](https://freesound.org/people/jim-ph/sounds/194799/) | jim-ph |

## efectos/taller (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `impact_drill_fs179725.mp3` | 4.34 s | -12.4 | [impact_drill.flac](https://freesound.org/people/wjoojoo/sounds/179725/) | wjoojoo |
| `hit_a_screwdriver_on_wood_fs171306.mp3` | 0.31 s | — | [Hit a screwdriver on wood](https://freesound.org/people/Consul92/sounds/171306/) | Consul92 |
| `computer_hum_3_fs146950.mp3` | 5.93 s | -36.0 | [Computer Hum 3](https://freesound.org/people/elle-trudgett/sounds/146950/) | elle-trudgett |
| `fan_3_fs352805.mp3` | 5.04 s | -14.5 | [fan_3.wav](https://freesound.org/people/DeVern/sounds/352805/) | DeVern |
| `fans_loop_fs271096.mp3` | 6.74 s | -11.0 | [Industrial Factory/Fans Loop](https://freesound.org/people/IanStarGem/sounds/271096/) | IanStarGem |

## efectos/encendido (5)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `computer_chimes_program_start_fs351878.mp3` | 4.03 s | -15.4 | [Computer Chimes - Program Start.aif](https://freesound.org/people/marlonnnnnn/sounds/351878/) | marlonnnnnn |
| `lovelyboot1_fs320664.mp3` | 4.05 s | -26.2 | [lovelyboot1.ogg](https://freesound.org/people/pizzaiolo/sounds/320664/) | pizzaiolo |
| `crt_computer_monitor_startup_fs415594.mp3` | 7.39 s | -26.2 | [CRT computer monitor startup](https://freesound.org/people/corkob/sounds/415594/) | corkob |
| `computer_beep_fs250104.mp3` | 0.26 s | — | [Computer Beep](https://freesound.org/people/phatcorns/sounds/250104/) | phatcorns |
| `retro_audio_logo_fs564237.mp3` | 8.44 s | -13.0 | [Retro Audio Logo](https://freesound.org/people/Breviceps/sounds/564237/) | Breviceps |

## efectos/impresora (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `epson_receipt_printer6_fs345053.mp3` | 5.41 s | -16.0 | [epson receipt printer6](https://freesound.org/people/azumarill/sounds/345053/) | azumarill |
| `printerfax_print1page_fs145265.mp3` | 9.89 s | -25.1 | [printerFax_Print1page.wav](https://freesound.org/people/Zabuhailo/sounds/145265/) | Zabuhailo |
| `label_printer_printing_a_label_fs546605.mp3` | 4.99 s | -24.1 | [Label Printer - Printing a Label](https://freesound.org/people/Philip_Berger/sounds/546605/) | Philip_Berger |

## efectos/consola (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `console_clicking_sound_fs735803.mp3` | 0.17 s | — | [Console clicking sound](https://freesound.org/people/BiORNADE/sounds/735803/) | BiORNADE |
| `6_jump_sounds_for_the_game_fs548371.mp3` | 3.55 s | -19.9 | [6 jump sounds for the game](https://freesound.org/people/Tetoszka/sounds/548371/) | Tetoszka |
| `remote_control_fs267883.mp3` | 2.16 s | -21.4 | [Remote Control.wav](https://freesound.org/people/JaenKleynhans/sounds/267883/) | JaenKleynhans |

## efectos/riser (4)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `riser_sound_effect_short_fs685256.mp3` | 3.08 s | -21.2 | [Riser sound effect short.wav](https://freesound.org/people/syntheffects/sounds/685256/) | syntheffects |
| `riser_sound_effect_long_fs685255.mp3` | 3.79 s | -20.1 | [Riser sound effect long.wav](https://freesound.org/people/syntheffects/sounds/685255/) | syntheffects |
| `echo_chromatic_riser_fs464250.mp3` | 9.53 s | -21.4 | [Echo Chromatic Riser.wav](https://freesound.org/people/DylanTheFish/sounds/464250/) | DylanTheFish |
| `energy_bounce_1_fs523088.mp3` | 1.25 s | -14.6 | [Energy Bounce 1](https://freesound.org/people/magnuswaker/sounds/523088/) | magnuswaker |

## efectos/golpe (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `cinematic_impact_fs177242.mp3` | 7.97 s | -16.5 | [Cinematic Impact](https://freesound.org/people/deleted_user_3277771/sounds/177242/) | deleted_user_3277771 |
| `dramatic_hit_fs222517.mp3` | 7.08 s | -19.1 | [Dramatic Hit](https://freesound.org/people/qubodup/sounds/222517/) | qubodup |
| `stingers_and_stabs_001_fs271945.mp3` | 4.05 s | -17.6 | [Stingers and Stabs 001.wav](https://freesound.org/people/OverlookHotelRecords/sounds/271945/) | OverlookHotelRecords |

## efectos/papel (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `rolled_paper_slapping_8_fs131359.mp3` | 0.39 s | — (muy corto) | [Rolled paper,slapping 8.wav](https://freesound.org/people/nahmandub/sounds/131359/) | nahmandub |
| `newspaper_9_fs67040.mp3` | 0.57 s | -17.2 | [Newspaper_9.wav](https://freesound.org/people/waterboy920/sounds/67040/) | waterboy920 |
| `paperslide_fs464302.mp3` | 1.67 s | -20.3 | [PaperSlide.wav](https://freesound.org/people/eyesonlegs/sounds/464302/) | eyesonlegs |

## efectos/marcador (3)

| Archivo | Duración | LUFS | Título original | Autor |
|---|---|---|---|---|
| `sharpie_marker_drawing_circle_01_fs321137.mp3` | 0.84 s | -35.5 | [Sharpie marker drawing circle 01.wav](https://freesound.org/people/elliott.klein/sounds/321137/) | elliott.klein |
| `scribble_fs211247.mp3` | 1.23 s | -41.5 | [Scribble](https://freesound.org/people/Tomoyo Ichijouji/sounds/211247/) | Tomoyo Ichijouji |
| `underlining_stroke_on_paper_fs428338.mp3` | 2.04 s | -41.4 | [Underlining Stroke on Paper](https://freesound.org/people/zembacraftworks/sounds/428338/) | zembacraftworks |
