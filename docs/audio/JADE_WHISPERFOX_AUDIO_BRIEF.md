# Diseño de audio — Zorrito Susurrante de Jade

Especie: `aetherium:jade_whisperfox`  
Minecraft: Java 1.21.4  
Estado: contrato de eventos conectado; grabaciones originales pendientes.

## Dirección sonora
El zorrito debe sonar pequeño, curioso y vivo, con una identidad suave de bosque de bambú. Evitar ladridos agresivos, chillidos caricaturescos o sonidos que parezcan un zorro vanilla con pitch alterado. La capa sonora debe sentirse natural dentro de Minecraft y no competir con música ni diálogos.

## Grabaciones requeridas

| Archivo | Intención | Duración objetivo |
|---|---|---:|
| `jade_whisperfox_breath.ogg` | Respiración tranquila y cálida durante el descanso | 1–2 s |
| `jade_whisperfox_sniff.ogg` | Olfateo corto, curioso, con pequeñas variaciones | 0,35–0,8 s |
| `jade_whisperfox_call.ogg` | Llamada suave y rara para comunicar presencia | 1–2,5 s |
| `jade_whisperfox_forage.ogg` | Reacción delicada al encontrar/recolectar bambú | 0,4–1 s |
| `jade_whisperfox_alert.ogg` | Aviso breve de peligro, no un rugido | 0,5–1,2 s |

## Especificación técnica
- OGG Vorbis, mono, 44.1 kHz.
- Pico recomendado cercano a -3 dBFS; mantener loudness percibido coherente entre eventos.
- Sin clipping, silencios iniciales largos ni reverberación excesiva.
- Los sonidos de ambiente deben tener variaciones naturales; no repetir un mismo archivo en cada ciclo de IA.
- Reproducción posicional vinculada a la entidad; alcance objetivo 24 bloques.
- Prioridad: alerta > recolección > olfateo > respiración/llamada.
- Deduplicar por UUID de entidad y evento; aplicar cooldowns del manifiesto.

## Reglas de integración
1. Los eventos de Paper son señales semánticas, no reproducción de audio.
2. Fabric solo acepta eventos para UUIDs previamente identificados como `aetherium:jade_whisperfox`.
3. No habilitar sonidos ni crear `sounds.json` hasta que estén presentes las cinco grabaciones originales y se haya verificado que decodifican.
4. No sustituir las grabaciones faltantes por sonidos vanilla ni por archivos vacíos.
5. Mantener los sonidos vanilla actuales como temporales del piloto hasta validar una transición completa a audio personalizado.


## Protección de eventos en el cliente
- Fabric conserva las señales semánticas durante un máximo de 40 ticks para tolerar el orden de llegada de paquetes.
- Aplica cooldown por UUID y evento con los valores del manifiesto: breath/call 2400, sniff 160, forage 1200 y alert 200 ticks.
- La prioridad de señales simultáneas es alert > forage > sniff > breath/call; una señal inferior no reemplaza una superior todavía vigente.
- La caché y los cooldowns se limpian al descargar la entidad, salir del mundo o cambiar de dimensión/mundo cliente.
- Esta protección prepara el transporte para el audio posicional, pero **no reproduce sonidos todavía**. La reproducción seguirá desactivada hasta incorporar los cinco OGG originales, registrar sus eventos y validar la mezcla en juego.
