# Skyray — brief de producción visual Fabric / GeckoLib

Estado: **concept**. No hay todavía geometría, atlas, animaciones ni renderer de Skyray. Este brief coordina el trabajo con el Bestiario y evita marcar assets inexistentes como terminados.

## Identidad enlazada
- Adulto: `aetherium:skyray` — Skyray, Mantarraya Celeste.
- Cría: `aetherium:skyray_calf` — Cría de Skyray.
- Origen: Aeralith — Islas Suspendidas.
- Repositorio de identidad y comportamiento: Aetherium-bestiario.
- Minecraft Java 1.21.4; Fabric cliente opcional; GeckoLib según la arquitectura vigente.

## Dirección de arte
Crear una mantarraya celeste estilizada, claramente reconocible desde arriba, frente y perfil. El disco corporal debe ser ancho y romboidal, con cabeza corta, dos lóbulos cefálicos y aletas pectorales integradas al contorno. La cola larga y segmentada equilibra la silueta. No convertirla en pez convencional, raya marina con alas añadidas, murciélago o dragón.

**Estilo obligatorio:** anime 3D dentro de Minecraft, geometría cúbica/facetada/escalonada, pixel-art nítido, sombras por planos, ojos volumétricos y materiales pintados por caras. Nada de suavizado plástico, degradados borrosos ni anime 2D plano.

## Rig sugerido
Nombres estables propuestos (ajustables antes de producir clips):
- `root`, `body`, `head`, `cephalic_left`, `cephalic_right`
- `fin_left_root`, `fin_left_mid`, `fin_left_tip`
- `fin_right_root`, `fin_right_mid`, `fin_right_tip`
- `tail_01`, `tail_02`, `tail_03`, `tail_fluke`
- `eyes`, `glow_core` (si se requiere animación independiente)

Evitar huesos innecesarios; pivotes en las raíces reales de las aletas y segmentos de cola. Mantener volumen de disco sin cubos flotantes ni intersecciones visibles.

## Clips requeridos
- `idle_float`: flotación y ondulación suave de aletas/cola.
- `glide`: aletas extendidas, ajustes mínimos.
- `flap_up`: batido simétrico para ascenso.
- `turn_left` / `turn_right`: inclinación asimétrica del disco.
- `dive`: puntas plegadas y cola curvada.
- `land`: amortiguación y estabilización.
- `alert`: elevación breve de puntas y pulso del núcleo.
- `juvenile_idle` y `juvenile_swim` para la cría cuando su rig exista.

Los clips deben corresponder a estados enviados por Paper; no simular autoridad de vuelo en el cliente.

## Atlas y materiales
Paleta: dorso índigo/azul profundo, cantos cian/turquesa, vientre marfil frío, marcas de constelación azul grisáceo y núcleo cristalino con emisión localizada. Ojos turquesa de 2–3 tonos, pupila y brillos pixelados. Usar patrones de puntos/estrellas siguiendo el volumen, no ruido uniforme. Mantener el núcleo luminoso pequeño para no lavar la textura.

Resolución inicial propuesta: 128×128 para prototipo; subir solo si el detalle anatómico lo exige y se documenta. Usar nearest-neighbor, UV sin islas fuera del atlas y costuras comprobadas.

## Orden de producción y validación
1. Blockout de silueta en cinco vistas y revisión anatómica.
2. Rig y pivotes; validar que aletas y cola no atraviesen el cuerpo.
3. Atlas base y materiales por región.
4. Clips GeckoLib y verificación de nombres de huesos.
5. Renderer Fabric gated por UUID/species_id enviado por Paper; fallback vanilla intacto.
6. Verificadores JSON/UV/animaciones y build CI.
7. Capturas reales de Blockbench y prueba Minecraft 1.21.4 con un cliente Fabric y otro vanilla.

No crear renderer ni declarar `integrating` hasta que existan assets y registro real. No marcar `in_game_verified` solo por CI verde.