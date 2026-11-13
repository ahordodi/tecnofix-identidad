# Reel: cambio de disco rígido (HDD) a disco sólido (SSD)

Duración estimada: 55 s. Personaje: Fixie F13 (poses y expresiones del manual). Voz: ElevenLabs, Vihan.

## Guion por escenas

| # | Locución | En pantalla | Fixie |
|---|---|---|---|
| 1 | ¿Sabías que adentro de tu notebook puede haber un disco girando a más de cinco mil vueltas por minuto? | Disco rígido abierto, el plato girando | P05 piensa → E04 sorprendido |
| 2 | Y un cabezal que lee los datos flotando a unos pocos nanómetros… miles de veces más fino que un pelo. | Zoom al cabezal sobre el plato; un pelo al lado para comparar | P04 señala |
| 3 | Por eso es lento: cada archivo lo tiene que ir a buscar, literalmente. | El cabezal salta de un lado a otro buscando | E10 cansado |
| 4 | Un disco sólido, un SSD, no tiene partes que se muevan. Encuentra un archivo hasta cien veces más rápido. | HDD vs SSD lado a lado | P03 explica → E03 contento |
| 5 | En muchas notebooks, el encendido puede pasar de más de un minuto… a menos de veinte segundos. | Contador de 60+ s a menos de 20 s | E04 sorprendido |
| 6 | Pero antes de cambiarlo, hay que revisar algo clave: la salud del disco. | Título «La salud del disco» | P07 preocupado |
| 7 | El disco lleva su propio registro, el SMART, que avisa si tiene sectores dañados o a punto de fallar. | Ficha: sectores reasignados / pendientes / ilegibles | E06 concentrado |
| 8 | Si aparecen, primero rescatamos tus archivos: un disco con fallas puede no copiarse completo. | Archivos saliendo del disco a salvo | E07 preocupado → P03 |
| 9 | Después elegimos el SSD que entra en tu equipo. No todos son compatibles. | 2,5" SATA · M.2 SATA · M.2 NVMe | P04 señala |
| 10 | Clonamos el disco: Windows, tus programas y tus archivos quedan igual que antes. | Barra de clonado; escritorio igual | E06 → E09 orgulloso |
| 11 | ¿Y el disco viejo? No se tira: puede quedar como respaldo. | El HDD en una caja externa | E11 guiño |
| 12 | Ah… un dato: en un SSD, un archivo borrado es mucho más difícil de recuperar. ¿Por qué? Te lo cuento en el próximo video. | Gancho final: «Próximo video» | P05 piensa |
| 13 | Mientras tanto, mandanos el modelo de tu notebook y te decimos qué disco le va. | Cierre con llamada a la acción | P02 saludo |

## Datos y fuentes

- **Velocidad de giro:** los discos de notebook giran a 5.400 o 7.200 rpm.
- **Altura del cabezal:** vuela a pocos nanómetros del plato (entre menos de 5 y 10 nm según la fuente). Un pelo humano mide decenas de micrones, miles de veces más.
  [Texas A&M, tribología de discos](https://microtribodynamics.engr.tamu.edu/hard-disk-drives) · [Rossmann Group](https://rossmanngroup.com/technical-reference/how-hard-drive-heads-work)
- **Acceso aleatorio:** un HDD de 7.200 rpm tarda unos 12-13 ms por acceso (75-100 IOPS); un SSD SATA, decenas a centenas de microsegundos. Por eso «hasta cien veces más rápido» para encontrar archivos. El SATA tiene un techo cercano a 550 MB/s.
  [Tom's Hardware](https://www.tomshardware.com/features/ssd-vs-hdd-hard-drive-difference/2) · [Gigazine](https://gigazine.net/gsc_news/en/20210607-reading-from-external-memory) · [CubePath](https://cubepath.com/docs/comparison-guide/ssd-vs-nvme-vs-hdd-performance-and-use-cases)
- **Encendido:** ejemplos documentados de notebooks viejas que pasan de unos 67 s con HDD a unos 19 s con SSD; en las pruebas de Kingston, de 77-115 s a 26 s. Varía según el equipo, por eso «puede».
  [Ejemplo de actualización](https://sites.google.com/site/imessagemoc/all-messages/hardwares/upgrading-hdd-to-ssd) · [Kingston](https://media.kingston.com/images/ssd/enterprise/white_paper/MKP_304-1_B2BSSD_KC100_vs_HDD_Brief.pdf)
- **Salud del disco (SMART):** los atributos clave son 05 sectores reasignados, C5 sectores pendientes y C6 sectores ilegibles. CrystalDiskInfo marca «Precaución» cuando superan su umbral. Backblaze investiga cualquier valor mayor que cero; aun así, cerca de un cuarto de los discos que fallan no avisan antes.
  [Backblaze](https://www.backblaze.com/blog/what-smart-stats-indicate-hard-drive-failures/) · [CrystalDiskInfo](https://crystalmark.info/en/software/crystaldiskinfo/crystaldiskinfo-health-status/)
- **Compatibilidad:** las ranuras M.2 pueden aceptar SATA, NVMe o ambos; que el disco entre físicamente no garantiza que funcione. Se confirma con el manual del equipo.
  [Foro de HP](https://h30434.www3.hp.com/t5/Notebook-Hardware-and-Upgrade-Questions/Which-SSD-does-my-motherboard-support-M-2-SATA-NVMe-or-all/m-p/7211657) · [StoredBits](https://storedbits.com/m-2-nvme-vs-m-2-sata-ssd/)
- **Recuperar archivos en SSD:** con TRIM y la nivelación de desgaste, un archivo borrado se recupera mucho menos que en un HDD (tema del próximo video).
  [Rossmann Group, TRIM](https://rossmanngroup.com/problems/can-you-recover-data-after-trim) · [Secure Data Recovery](https://securedatarecovery.com/blog/data-recovery-deleted-files-from-ssd-vs-hdd)
- **Clonado:** existen herramientas gratuitas (Clonezilla, Hasleo, AOMEI Backupper Standard). [StoredBits](https://storedbits.com/free-disk-cloning-software/)

## Para confirmar antes de publicar

- Que el proceso de TECNOFIX incluye revisar el SMART, rescatar archivos si hay fallas, elegir un disco compatible, clonar y probar el arranque.
- Que se ofrece dejar el disco viejo como respaldo externo (requiere una caja USB).
- El cierre promete un próximo video sobre la recuperación de archivos en SSD.
