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
