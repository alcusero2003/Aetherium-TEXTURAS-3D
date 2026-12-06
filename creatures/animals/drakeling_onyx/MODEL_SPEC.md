# Dracónido Ónice — especificación de modelo

**ID:** `aetherium:drakeling_onyx`  
**Rol:** montura voladora terrestre/aérea, neutral  
**Estado:** `modeling` — blockout inicial creado; textura, renderer, Paper y revisión visual pendientes.

## Silueta y anatomía
- Dragón cuadrúpedo compacto, no wyvern humanoide ni lagarto con alas pegadas.
- Cuerpo bajo y musculoso, pecho ancho, cuello corto ascendente y cabeza angular de hocico corto.
- Dos alas membranosas grandes, cada una articulada en raíz y punta; deben plegarse contra el costado al caminar y desplegarse por completo al planear.
- Cuatro patas separadas con garras oscuras; cola de tres segmentos con punta romboidal tipo hoja de obsidiana.
- Dos cuernos barridos hacia atrás, ojos amatista legibles y cresta pectoral mineral discreta.

## Materiales y paleta
- Escama base: carbón volcánico y basalto negro azulado.
- Planos de luz: grafito y plata fría, aplicados en bordes y placas, no como brillo global.
- Vetas: amatista profunda/violeta, pocas y ramificadas sobre hombros, cuernos y cola.
- Membranas: ciruela oscura con nervaduras violeta; no usar alas transparentes lisas.
- Ojos: iris amatista, pupila oscura y catchlight cuadrado de 1–2 píxeles.
- Pecho: placas de obsidiana escalonadas con un núcleo violeta pequeño, sin convertirlo en foco luminoso gigante.

## Rig y clips
El blockout usa huesos separados para cuello/cabeza/mandíbula, ambas alas y puntas, tres segmentos de cola y cuatro patas. Clips iniciales: `idle`, `walk`, `gallop`, `glide`, `flap`, `land`, `roar`.

## Reglas de montaje y juego
- Paper es autoridad de velocidad, energía, vuelo, colisiones, dueño, persistencia y restricciones de montura.
- Fabric interpola y dibuja solamente; cliente sin Fabric recibe fallback seguro.
- No habilitar vuelo ni montura desde el renderer ni desde el cliente.
- No generar huevo de Zoológico hasta que Paper tenga spawn de prueba autorizado y el registro de especie esté sincronizado.

## Puertas de calidad
1. Revisión Blockbench de frente, perfil, espalda, tres cuartos y UV.
2. Comprobar pliegue de alas y que no atraviesen patas/cuerpo en walk, gallop y land.
3. Pintar atlas 128×128 con islas UV reales y materiales diferenciados.
4. Registrar identidad Paper y renderer GeckoLib con compuerta por species ID.
5. Sincronizar Zoológico/Bestiario y validar con clientes Fabric y vanilla en Minecraft 1.21.4.
