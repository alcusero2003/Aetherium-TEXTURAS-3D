# Dracónido Ónice — atlas 128×128

El atlas se genera desde las UV del modelo con `tools/generate_drakeling_onyx_atlas.py`; cada isla se pinta según el material del hueso y se mantiene dentro de 128×128.

## Distribución UV empaquetada (net box UV)

| Isla | UV origen | Tamaño |
|---|---:|---:|
| Cuerpo | (0, 0) | 60×26 |
| Pecho | (62, 0) | 36×15 |
| Alas izquierda/derecha | (0, 28) / (50, 28) | 48×14 cada una |
| Puntas de ala | (0, 44) / (42, 44) | 40×14 cada una |
| Cabeza | (84, 44) | 32×14 |
| Cuello | (0, 60) | 26×14 |
| Cola base/media | (28, 60) / (58, 60) | 28×12 / 24×11 |
| Patas delanteras | (84, 60) / (100, 60) | 14×11 cada una |
| Patas traseras | (0, 76) / (16, 76) | 14×11 cada una |
| Hocico | (32, 76) | 22×8 |
| Punta de cola | (56, 76) | 26×7 |
| Cresta pectoral | (84, 76) | 24×7 |
| Cuernos | (110, 76) / (120, 76) | 8×7 cada uno |
| Mandíbula y ojos | (0, 89), (22, 89), (28, 89) | 20×6, 4×3, 4×3 |

Las islas tienen gutters de al menos 2 px en el empaquetado. El atlas generado es un primer pase técnico, no una aprobación artística: revisar orientación por cara, costuras, ojos y lectura de membranas en Blockbench.
