# Integración de renderizado para hostiles vanilla — Minecraft 1.21.4

Estado: **assets generados y validados; integración runtime de renderizadores pendiente**.

## Objetivo

Aplicar la apariencia AETHERIUM a cinco familias vanilla sin sustituir su entidad, lógica de servidor, hitbox, IA, ataques, drops, sonidos ni compatibilidad de equipo:

- Zombis: zombie, husk y zombie villager.
- Esqueletos: skeleton, stray, bogged y wither skeleton.
- Creepers: creeper.
- Arañas: spider y cave spider.
- Ahogados: drowned.

Los demás mobs vanilla conservan íntegramente su aspecto y comportamiento original. No se crean especies, huevos ni entidades Paper nuevas para estos mobs.

## Hallazgo técnico verificado

El proyecto usa Fabric API `0.119.2+1.21.4`. Esa versión expone:

- `net.fabricmc.fabric.api.client.rendering.v1.LivingEntityFeatureRendererRegistrationCallback`
- `LivingEntityFeatureRendererRegistrationCallback.EVENT`
- `RegistrationHelper.register(FeatureRenderer<T, ? extends EntityModel<T>>)`

El callback se ejecuta cuando se registran las capas de un renderizador de entidad viva. Es el punto de extensión preferido para añadir una capa sin reconstruir ni reemplazar la lista de capas vanilla.

La jerarquía de Minecraft 1.21.4 también confirma que `LivingEntityRenderer` mantiene una lista de `FeatureRenderer` y expone `addFeature`; las capas vanilla forman parte del flujo de renderizado existente.

## Arquitectura decidida

1. Mantener los renderizadores vanilla registrados por Minecraft. No llamar a `EntityRendererRegistry.register` para reemplazar zombie, skeleton, creeper, spider o drowned.
2. Registrar una capa AETHERIUM mediante `LivingEntityFeatureRendererRegistrationCallback.EVENT`, filtrando estrictamente el `EntityType` y el renderer esperado.
3. La capa consulta la identidad visual sincronizada por Paper (UUID + ID exacto de especie/visual). Nunca rediseña una entidad vanilla normal por compartir clase o tipo.
4. El estado de animación se deriva de los estados vanilla observables en cliente. El servidor sigue siendo autoridad de combate y comportamiento.
5. Conservar las capas vanilla de armadura, objetos en mano, capas de variante, ojos y equipamiento. Si el diseño final requiere ocultar el modelo base, hacerlo de forma localizada y reversible durante el pase del modelo base; no eliminar ni saltar el render de las capas vanilla.
6. No alterar escala, caja de colisión, atributos, navegación, IA ni paquetes de servidor.

## Restricción importante de GeckoLib

Los assets generados actualmente son geometría/atlas/animaciones GeckoLib. `GeoRenderLayer` está diseñado para adjuntarse a un `GeoRenderer`; no es automáticamente un `FeatureRenderer` vanilla. Por eso no se debe pasar una GeoRenderLayer directamente al callback Fabric ni asumir que el renderer de Skyray basado en Allay sirve para mobs con equipo.

La integración necesita un adaptador de capa compatible con el ciclo vanilla que invoque el render GeckoLib con el estado y matrices correctos, o una ruta de mixin muy acotada para el pase del modelo base. Este adaptador debe compilar contra las APIs exactas de GeckoLib Fabric 4.8.4 y Yarn 1.21.4 antes de habilitar los cinco grupos.

## Matriz de cobertura y preservación

| Familia | Variantes | Capas/equipo que deben preservarse |
|---|---|---|
| Zombi | zombie, husk, zombie villager | armadura, objetos en mano, cabeza y ropa de aldeano |
| Esqueleto | skeleton, stray, bogged, wither skeleton | arco/objetos, armadura y diferencias de variante |
| Creeper | creeper | brillo/overlay de carga y pase de hinchado |
| Araña | spider, cave spider | ojos/emisión y diferencias de tamaño/variante |
| Ahogado | drowned | armadura, tridente y objetos en mano |

## Puertas de aceptación

- Compila con Java 21, Fabric Loader 0.16.10, Fabric API 0.119.2+1.21.4, Minecraft 1.21.4 y GeckoLib 4.8.4.
- Un mob vanilla sin identidad AETHERIUM conserva su renderer vanilla sin cambios.
- Un mob de una de las cinco familias con identidad autorizada muestra el aspecto AETHERIUM.
- Armadura, objetos en mano, variantes, brillo de creeper y ojos de araña siguen renderizándose.
- No se modifica lógica ni datos de Paper.
- Pruebas con cliente Fabric y cliente vanilla: el cliente vanilla ve la apariencia original.
- Revisión visual de los cinco grupos en juego antes de marcar cobertura como verificada.

## Estado de entrega

Los rigs, atlas y clips iniciales de las cinco familias se generan en CI y se empaquetan en el JAR. La validación automatizada de geometría, atlas, animaciones y contenido del JAR no equivale a validar la capa de renderizado en Minecraft. No declarar las cinco familias terminadas hasta superar las puertas anteriores.
