# Umbrafang — revisión de producción

## Identidad visual
- Especie: `aetherium:umbrafang`
- Nombre: Umbrafang, Lobo de Eclipse
- Rol: montura neutral de afinidad umbría.
- Silueta: lobo cuadrúpedo alto, pecho ancho, hocico angular, orejas erguidas, melena en placas oscuras, tres segmentos de cola y pequeñas espinas dorsales.
- Paleta: carbón azulado, violeta eclipse, plata fría, marcas de ceniza y ojos carmesí con brillo de dos píxeles.

## Modelo y animación incluidos
- Rig de 26 huesos con patas separadas, mandíbula, ojos, orejas, melena, cola articulada y sigilo del pecho.
- Atlas objetivo 128×128 generado durante el build.
- Clips: idle, walk, gallop, look, howl y pounce.

## Criterios de revisión pendientes
- Abrir en Blockbench y revisar frontal, perfil, espalda, tres cuartos y UV.
- Confirmar que el hocico y el pecho no se fusionan visualmente y que la melena conserva lectura cúbica.
- Revisar pivotes de patas, cola y mandíbula; comprobar que el galope no atraviese el torso.
- Ajustar el atlas si las costuras o los tonos se mezclan a distancia normal.
- Integrar renderer species-gated y protocolo Paper solo después de validar la identidad runtime.

## Estado honesto
`integrating`: el renderer Fabric GeckoLib ya está registrado sobre `WolfEntity`, pero solo se activa cuando Paper sincronice `aetherium:umbrafang` para ese UUID. Sin esa identidad, los lobos vanilla conservan su apariencia normal. Falta el piloto Paper, la revisión visual real en Blockbench y la prueba Minecraft 1.21.4. No marcar `in_game_verified`.
