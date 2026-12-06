# AETHERIUM Texturas 3D — arquitectura del mod cliente

## Objetivo
Mod opcional Fabric para Minecraft 1.21.4 / Java 21. Mejora la representación visual de criaturas y NPC sin trasladar la autoridad de juego al cliente. El servidor Paper decide identidad, IA, facción, atributos y estado; el cliente representa esos datos con geometría, texturas, animaciones y efectos.

## Capas
- `creatures/` y `npcs/`: biblioteca fuente de modelos, texturas, animaciones y manifiestos.
- `client/`: mod Fabric que empaqueta recursos y registra renderizadores.
- Paper / plugins AETHERIUM: autoridad de gameplay y sincronización de identidad/estado.
- EÓNARIS: consume la misma identidad estable para fichas, descubrimientos y progreso.

## Contrato de recursos
Cada entidad debe tener ID estable, categoría, alineamiento, modelo GeckoLib, animaciones, textura, variantes declaradas y licencia/atribución. El manifiesto es la referencia de integración. No se debe inventar una variante si no existe su textura.

## Reglas visuales
- Mantener siluetas, volúmenes y lectura visual compatibles con Minecraft.
- Evitar convertir criaturas en modelos realistas lisos o personajes ajenos al estilo del juego.
- Texturas pixel-art con UV coherentes; geometría articulada solo donde aporte expresividad.
- Renderizadores específicos solo para entidades identificadas por ID sincronizado desde servidor.
- Las entidades vanilla no deben cambiar de apariencia por accidente.

## Estado inicial
El proyecto ya contiene el módulo Fabric, el renderer GeckoLib del Zorrito, el registro de payloads Paper→Fabric y el empaquetado automático de modelo, textura y animaciones. El renderer solo sustituye zorros cuyo ID sincronizado sea `aetherium:jade_whisperfox`; los zorros vanilla conservan su renderer original. La compilación de Actions está verificada, pero la apariencia, el orden de sincronización y las animaciones todavía requieren pruebas dentro de Minecraft y en multiplayer.
