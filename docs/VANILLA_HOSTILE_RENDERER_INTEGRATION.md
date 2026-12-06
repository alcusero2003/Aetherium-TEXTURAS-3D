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

El callback se ejecuta cuando se registran las capas de un renderizador de entidad viva. Sirve para añadir una capa adicional sin reconstruir ni reemplazar la lista vanilla. **No sustituye el modelo base**: una FeatureRenderer se ejecuta como pase adicional, después del modelo principal. Por tanto, este callback por sí solo no implementa el reemplazo visual solicitado.

La jerarquía de Minecraft 1.21.4 también confirma que `LivingEntityRenderer` mantiene una lista de `FeatureRenderer` y expone `addFeature`; las capas vanilla forman parte del flujo de renderizado existente.

## Arquitectura decidida

1. Mantener los renderizadores vanilla registrados por Minecraft. No llamar a `EntityRendererRegistry.register` para reemplazar zombie, skeleton, creeper, spider o drowned.
2. No usar `LivingEntityFeatureRendererRegistrationCallback` como sustituto del modelo base. Reservarlo para efectos o piezas adicionales que no oculten ni dupliquen el mob.
3. Implementar un hook estrecho en el pase del modelo base vanilla, condicionado a UUID + ID visual exacto sincronizado por Paper. El hook debe dejar pasar sin cambios a toda entidad que no tenga identidad AETHERIUM autorizada.
4. El modelo AETHERIUM debe renderizarse en el mismo espacio, orientación, escala y estado de animación que el modelo vanilla reemplazado. El estado de animación se deriva de datos vanilla observables en cliente; Paper sigue siendo autoridad de combate y comportamiento.
5. No cancelar el render completo de `LivingEntityRenderer`: las capas vanilla deben seguir ejecutándose. Verificar expresamente armadura, objetos en mano, capas de variante, ojos, brillo de creeper y tridente. Si una capa vanilla necesita anclajes incompatibles con la nueva geometría, implementar una adaptación por familia en lugar de borrar todas las capas.
6. No alterar escala física, caja de colisión, atributos, navegación, IA ni paquetes de servidor.

## Restricción importante de GeckoLib

Los assets generados actualmente son geometría/atlas/animaciones GeckoLib. `GeoRenderLayer` está diseñado para adjuntarse a un `GeoRenderer`; no es automáticamente un `FeatureRenderer` vanilla. Además, el renderer GeckoLib de entidad no es un `LivingEntityRenderer` vanilla al que se pueda conectar como si fuera una capa. No se debe pasar una GeoRenderLayer directamente al callback Fabric ni asumir que el renderer de Skyray basado en Allay sirve para mobs con equipo.

**Ruta técnica pendiente de prueba:** un mixin mínimo en el pase del modelo base vanilla, que detecte solo entidades con identidad AETHERIUM y delegue el dibujo al modelo GeckoLib correspondiente; el resto del ciclo de render vanilla debe continuar. El callback Fabric queda disponible para adornos/capas adicionales, no para el reemplazo principal. Antes de implementarlo hay que verificar los puntos de inyección y las firmas reales de GeckoLib Fabric 4.8.4 + Yarn 1.21.4, configurar el mixin en `fabric.mod.json` y comprobar el orden de render. No habilitar las cinco familias hasta tener esa prueba compilada.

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
- La entidad identificada reemplaza solo el pase del modelo base; el renderizador y las capas vanilla siguen ejecutándose.
- Un mob vanilla sin identidad AETHERIUM conserva su renderer vanilla sin cambios.
- Un mob de una de las cinco familias con identidad autorizada muestra el aspecto AETHERIUM.
- Armadura, objetos en mano, variantes, brillo de creeper y ojos de araña siguen renderizándose.
- No se modifica lógica ni datos de Paper.
- Pruebas con cliente Fabric y cliente vanilla: el cliente vanilla ve la apariencia original.
- Revisión visual de los cinco grupos en juego antes de marcar cobertura como verificada.

## Identidad dentro del pipeline de render 1.21.4

Minecraft 1.21.4 usa `LivingEntityRenderState` para el pase de renderizado. La API documenta `LivingEntityRenderer.updateRenderState(T, S, float)` y `LivingEntityRenderer.render(S, MatrixStack, VertexConsumerProvider, int)`. El render state estándar no expone UUID de entidad. Por eso no se debe intentar recuperar la entidad desde el `FeatureRenderer` ni usar coordenadas/nombre como identidad.

El puente de identidad debe copiar `entity.getUuid()` a un campo propio del render state durante `updateRenderState` (mediante interfaz mixin aplicada al `LivingEntityRenderState`), y limpiar/reemplazar ese dato cada vez que se actualice el estado reutilizable. El pase de modelo base consulta ese UUID contra el mapa Paper→Fabric y valida también la familia/tipo exacto. Si falta UUID, especie o coincide una familia incorrecta, se ejecuta el render vanilla normal.

Selector Yarn verificado para el punto de actualización de la clase base:

```text
Lnet/minecraft/client/render/entity/LivingEntityRenderer;updateRenderState(Lnet/minecraft/entity/LivingEntity;Lnet/minecraft/client/render/entity/state/LivingEntityRenderState;F)V
```

Selector Yarn verificado para el render de la clase base:

```text
Lnet/minecraft/client/render/entity/LivingEntityRenderer;render(Lnet/minecraft/client/render/entity/state/LivingEntityRenderState;Lnet/minecraft/client/util/math/MatrixStack;Lnet/minecraft/client/render/VertexConsumerProvider;I)V
```

Estos selectores identifican los métodos, pero todavía no autorizan un `@Inject` definitivo: falta inspeccionar el bytecode exacto de `render` y localizar la invocación concreta del modelo base para evitar cancelar o duplicar las capas. La primera implementación debe añadir pruebas de regresión por renderer y no usar `require = 0` para ocultar un selector roto.

## Estado de entrega

Los rigs, atlas y clips iniciales de las cinco familias se generan en CI y se empaquetan en el JAR. La validación automatizada de geometría, atlas, animaciones y contenido del JAR no equivale a validar la capa de renderizado en Minecraft. No declarar las cinco familias terminadas hasta superar las puertas anteriores.
