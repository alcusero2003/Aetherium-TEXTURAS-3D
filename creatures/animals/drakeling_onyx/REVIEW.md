# Dracónido Ónice — revisión de producción

## Estado honesto
`modeling`: existe un blockout geométrico de 23 huesos y siete clips. No existe todavía atlas PNG final, renderer GeckoLib, runtime Paper ni validación in-game. No marcar como integrating ni in_game_verified.

## Checklist estático
- [x] ID estable y manifest inicial
- [x] Rig cuadrúpedo con cuello, mandíbula, alas articuladas, cola segmentada y cuatro patas
- [x] Clips idle/walk/gallop/glide/flap/land/roar
- [ ] Validación automática de geometría, UV y referencias de huesos en CI
- [ ] Atlas 128×128 pintado sobre las UV reales
- [ ] Revisión Blockbench frontal/perfil/espalda/tres cuartos/UV
- [ ] Renderer Fabric species-gated y fallback vanilla
- [ ] Identidad y controlador de montura Paper
- [ ] Sincronización de catálogo Bestiario/Zoológico
- [ ] Prueba multiplayer Minecraft 1.21.4 con clientes Fabric y vanilla

## Revisión visual requerida
Revisar que la silueta no parezca un caballo alado, que ambas alas tengan membrana legible, que las cuatro patas queden separadas, que la cabeza y mandíbula no se fusionen, y que las vetas violetas no saturen el negro. Confirmar pivotes de alas y cola en animación.
