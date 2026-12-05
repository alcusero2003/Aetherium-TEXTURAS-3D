# Solaryn, Corcel del Alba — modelo anime 3D Minecraft

Estado: `modeling`. Primer blockout geométrico y siete clips prototipo creados. No existe aún atlas pintado ni renderer integrado.

## Silueta y personalidad
Montura cuadrúpeda celestial, de cuerpo compacto y pecho fuerte, cuello elevado, cabeza ligeramente grande y hocico corto. Debe leerse como criatura de Minecraft a distancia y como personaje anime 3D al acercarse. Su silueta se reconoce por la crin escalonada como rayos del alba, el cuerno-cresta solar facetado y la cola con penacho de llama.

## Paleta/materiales
- Marfil cálido: masa principal del pelaje.
- Oro amanecer y ámbar: crin, cresta y emblema del pecho; metal/pigmento mate, no plástico.
- Cobre tostado: sombras cálidas de articulaciones y hocico.
- Marrón carbón: pezuñas.
- Ojos ámbar con iris en 2–3 tonos, pupila oscura y brillos pixelados; volumen por capas.
- Marmoleado: vetas cálidas discretas sobre crin y cresta; mantener más del 60% de cada zona como color base.

## Geometría incluida
`root`, `body`, `chest`, `neck`, `head`, `muzzle`, `horn_suncrest`, orejas independientes, cuatro patas y cuatro pezuñas, `mane_crown`, `mane_chest`, `tail`, `tail_flame`, `eyes`, `cheeks`, `sun_emblem`. El blockout usa cubos y planos escalonados; pivotes son provisionales.

## Clips
`idle`, `walk`, `gallop`, `look`, `rear`, `rest`, `dawn_step`. `dawn_step` es únicamente una previsualización visual del poder; la aceleración, coste de resistencia y cooldown deben ser autoritativos en Paper y no se implementan con una animación cliente.

## Aprobación pendiente
1. Pintar atlas 128×128 con costuras coherentes, ojos legibles, crin dorada facetada, pezuñas oscuras y sombras por planos.
2. Abrir en Blockbench y corregir pivotes, silueta y UV por cara.
3. Revisar transiciones GeckoLib y escala junto a jugador/Zorrito/Kirin.
4. Implementar renderer Fabric ligado al species_id de Paper.
5. Probar montura, stamina, salto, desmonte seguro, persistencia y multiplayer en Paper/Fabric 1.21.4.
