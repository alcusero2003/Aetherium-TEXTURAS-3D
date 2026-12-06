# Zombi de la Plaga Antigua — especificación visual

Estado: primera capa 3D aditiva integrada en el cliente; pendiente de inspección visual en Blockbench y prueba dentro de Minecraft 1.21.4.

## Dirección artística

El zombi deja de ser una recoloración verde genérica. Su identidad visual combina piel oliva enferma, heridas profundas, hueso expuesto, cuero viejo cosido y pequeños focos de corrupción jade. La lectura debe seguir siendo inmediatamente reconocible como zombi vanilla.

- **Cabeza:** cresta ósea rota, ceja partida, mejillas hundidas y mandíbula con placa irregular.
- **Torso:** collar de cuero corroído, hombreras asimétricas, costillas expuestas en placas individuales, vendaje diagonal y espina dorsal segmentada.
- **Materiales:** piel mate por píxeles escalonados; cuero marrón oscuro con bordes gastados; hueso marfil apagado con sombra; infección jade limitada a pequeños nódulos.
- **Geometría:** cubos de bajo poligonaje, capas separadas y relieves cortos para evitar una silueta excesivamente voluminosa.
- **Textura:** atlas 256×256 con marcas duras y zonas de material legibles; sin blur, gradientes plásticos ni ruido fino excesivo.

## Integración y límites

ZombieVisualFeature añade detalles sobre el modelo vanilla y copia sus transformaciones de cabeza y torso. El renderer vanilla conserva la piel base, animaciones, armadura, objetos en mano y demás capas. No se cambian IA, atributos, hitbox, ataques, drops, sonidos ni tipo de entidad.

La capa inicial solo se registra para minecraft:zombie. Husk, zombi aldeano y las otras familias hostiles siguen pendientes de adaptadores específicos.

## Validación pendiente

1. Confirmar compilación y empaquetado del JAR para el commit actual.
2. Abrir el asset generado en Blockbench y revisar pivotes, solapes y UV.
3. Probar zombi con y sin armadura, objetos en mano, daño, caminar y atacar.
4. Comprobar lectura a distancia y que no haya clipping visible con la cabeza y el torso vanilla.
5. Solo después de aprobar este piloto, trasladar el estándar de acabado a esqueletos, creepers, arañas y ahogados.
