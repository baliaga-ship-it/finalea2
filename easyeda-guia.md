# Guía para reproducir la fuente en EasyEDA (Standard)

Sigue estos pasos para tener el **esquemático** y la **PCB** en EasyEDA a partir
del `netlist.net` y la `BOM.csv`. Tiempo estimado: ~30 min.

## A. Crear el proyecto
1. EasyEDA Standard → `File > New > Project` → nombre "Fuente-Dual-Protoboard".
2. `New > Schematic`.

## B. Colocar componentes (buscar en `Library`, pestaña *EasyEDA* y *LCSC*)

| Buscar en librería | Coloca como | Cant |
|---|---|---|
| `L7812` (TO-220) | U1 | 1 |
| `L7912` (TO-220) | U2 | 1 |
| `L7805` (TO-220) | U3 | 1 |
| `KBU4` o `Bridge Rectifier` | BR1 | 1 |
| `1N4007` | D1, D2, D3 | 3 |
| `LED 5mm` (verde/rojo/amarillo) | D4, D5, D6 | 3 |
| `CAP_POL` 4700uF/35V | C1, C2 | 2 |
| `CAP_POL` 10uF/25V | C7, C10, C13 | 3 |
| `CAP` cerámico 0.1uF | C3,C4,C6,C9,C12 | 5 |
| `CAP` cerámico 0.33uF | C5, C8, C11 | 3 |
| `RES` 1k | R1, R2 | 2 |
| `RES` 220 | R3 | 1 |
| `RES` 10k 1W | R4, R5 | 2 |
| `Screw Terminal` 5.08mm 3P | J1 | 1 |
| `Screw Terminal` 5.08mm 2P | J2, J3, J4 | 3 |
| `Header` 1x4 2.54mm macho | J5 | 1 |
| `Switch SPDT/SPST` | SW1 | 1 |
| `Fuse Holder` 5x20 | F1 | 1 |

> Renombra cada referencia (doble clic → *Prefix/Name*) para que coincida con la BOM.

## C. Cablear según `netlist.net`
Conecta pin a pin siguiendo cada `NET` del archivo `netlist.net`. Atajos útiles:
- Usa **etiquetas de net (Netlabel, tecla `P`)** para los nodos repetidos:
  `+12V`, `-12V`, `+5V`, `VRAW_POS`, `VRAW_NEG`, `GND`. Así evitás cables largos:
  poné la etiqueta en cada pin que pertenece a ese net y EasyEDA los une.
- Coloca un símbolo **GND** en todos los pines del net `GND`.

### Cuidados al cablear (ver también README §5)
- **7912**: pin1=GND, pin2=IN, pin3=OUT (¡distinto al 7812!).
- **Diodos de protección**: D1 y D3 ánodo→OUT, cátodo→IN. **D2 invertido**: ánodo→IN, cátodo→OUT.
- **Electrolíticos del riel negativo** (C2, C10): el **+** va a GND.
- El **tap central** de J1 va a `GND`. El puente toma **solo** AC1 y AC2.

## D. Pasar a PCB
1. `Design > Convert Schematic to PCB`.
2. Define el **contorno de placa** (ej. 80 × 60 mm) en la capa *BoardOutline*.
3. Ubica primero los TO-220 (U1/U2/U3) en un borde para los **disipadores**, el
   trafo/borneras de entrada de un lado y las salidas del otro.
4. **Ancho de pista:** señales 0.4 mm; **pistas de potencia** (VRAW, rieles de salida,
   GND) **≥ 1 mm** (a 1 A conviene 1–1.5 mm). Usa un **polígono de cobre (GND pour)**.
5. `Route > Auto Router` para empezar y ajustá a mano las pistas de potencia.
6. **Aislación**: separá las pistas de AC de entrada del resto; clearance ≥ 1 mm.

## E. Verificación y fabricación
1. `Design > DRC` (Design Rule Check) → corregí errores.
2. `Fabrication > Photo View` para revisar visualmente.
3. `Fabrication > Generate Gerber` → exporta los **Gerber + drill** (estos son los
   archivos que se envían a fabricar la PCB) o exporta PDF para hacerla por
   transferencia térmica.

## F. Simulación (etapa requerida)
Usá `simulacion.cir` (deck SPICE del rectificador+filtro) en EasyEDA
(`Import > Spice Netlist`) o en LTspice para mostrar las tensiones de riel y el
rizado, tal como pide la *Guía de Procedimiento*.
