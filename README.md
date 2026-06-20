# Fuente de Tensión Dual para Protoboard (+12 V / −12 V / +5 V)

**Materia:** Electrónica Analógica 2 — Proyecto final
**Salidas:** +12 V, −12 V y +5 V · 1 A máx por riel (ver nota térmica)
**Entrada:** secundario de transformador con **punto medio**, rectificación en placa.

---

## 1. Topología

Fuente simétrica clásica: un transformador con **tap central** (ej. `15-0-15 VAC`)
alimenta un único puente rectificador. El tap central es la masa (GND); el puente
entrega un riel positivo y otro negativo sin regular, que luego filtran los
electrolíticos y regulan los integrados de la familia 78xx/79xx.

```
                 ┌───────────────► VRAW+ (~+20 V) ──► 7812 ──► +12 V ──► 7805 ──► +5 V
  15VAC ─~┐      │                                                 (cascada)
          ├─[PUENTE BR1]──┤
   0V(CT)─┼──────┼────────┴─► GND (masa común)
          │      │
  15VAC ─~┘      └───────────► VRAW− (~−20 V) ──► 7912 ──► −12 V
```

- **U1 = L7812** → +12 V
- **U2 = L7912** → −12 V (¡pinout distinto al 7812! ver §5)
- **U3 = L7805** → +5 V, alimentado **desde el riel de +12 V** (cascada) para bajar
  la disipación. Ver nota térmica en §4.
- Cada regulador lleva su **diodo de protección** (1N4007), **filtros cerámicos**
  (0.33 µF entrada, 0.1 µF salida) y **electrolítico de salida** (10 µF).
- Un **LED indicador por riel** (verde +12, rojo −12, amarillo +5).
- **Interruptor** SW1 y **fusible** F1 en la línea de AC de entrada.

## 2. Cálculos de diseño

**Tensión de los rieles sin regular** (con secundario 15-0-15):
- Pico por rama: `15 V × √2 ≈ 21,2 V`
- Menos caída del puente (~1 V): `VRAW ≈ ±20 V`

**Rizado (ripple)** con `C = 4700 µF`, rectificación de onda completa (100 Hz), I = 1 A:
- `Vrizado(pp) ≈ I / (f·C) = 1 / (100 × 4700e-6) ≈ 2,1 V`
- Mínimo de riel: `21,2 − 2,1 − 1 ≈ 18 V` → con margen sobre el *dropout* del 7812 (~2 V).

Por eso el secundario es **15-0-15** (no 12-0-12, que quedaría justo) y los filtros
principales son **4700 µF / 35 V**.

**LEDs** (≈10–13 mA):
- +12 V: `R1 = 1 kΩ` → `(12−2)/1k = 10 mA`
- −12 V: `R2 = 1 kΩ` → 10 mA
- +5 V:  `R3 = 220 Ω` → `(5−2)/220 ≈ 13 mA`

## 3. Conexionado de salida

- `J2`: +12 V / GND
- `J3`: −12 V / GND
- `J4`: +5 V / GND
- `J5`: header macho 4 pines `[+12V][+5V][GND][−12V]` para pinchar directo en la protoboard.

## 4. ⚠ Nota térmica (importante)

El 7805 toma su entrada del riel de **+12 V** (no del de +20 V) para reducir la
disipación: `P = (12−5)×I`. En uso típico de protoboard (Iload_5V < 200 mA) son ~1,4 W.
En el peor caso (1 A) son **7 W** → requiere **disipador**.

Consecuencia: con esta cascada, el **7812 debe entregar su propia carga + la del 7805**.
Si necesitás 1 A **simultáneo** en +12 V *y* en +5 V (2 A por el 7812, supera su límite),
cambiá la entrada del 7805 al riel **VRAW+** y poné un disipador más grande
(disipará 15 W a 1 A). Para alimentar una protoboard, la cascada es la opción correcta.

**Todos los TO-220 (7812/7912/7805) llevan disipador.** El 7812 y 7912 disipan
hasta `(18−12)×1 ≈ 6 W`.

## 5. Cuidados de armado

- **Pinout 7912 ≠ 7812.** Mirando el frente (texto hacia vos), TO-220:
  - **7812 / 7805:** 1=IN, 2=GND, 3=OUT
  - **7912:** 1=GND, 2=IN, 3=OUT
- Respetar **polaridad de electrolíticos**. En el riel negativo (C2, C10) el
  terminal **positivo va a GND**.
- Diodo de protección: en reguladores positivos ánodo→OUT, cátodo→IN.
  En el **7912 (negativo) la orientación se invierte** (ánodo→IN, cátodo→OUT).
- Descargar C1/C2 antes de manipular (resistencias *bleeder* R4/R5 opcionales lo hacen solo).
- El primario de 220 V queda **fuera** de la placa (en el transformador). Fusilar
  también el primario es buena práctica.

## 6. Archivos incluidos

| Archivo | Para qué sirve |
|---|---|
| `README.md` | Este documento (teoría, cálculos, cuidados). |
| `BOM.csv` | Lista de materiales completa (importable a EasyEDA/Excel). |
| `netlist.net` | Netlist: todos los nodos y conexiones (la "verdad" del diseño). |
| `simulacion.cir` | Deck SPICE simple del rectificador+filtro (reguladores como carga). |
| `simulacion-completa.cir` | Circuito completo con reguladores de comportamiento (fuentes B). |
| `simulacion-spice-completa.cir` | **Circuito completo con reguladores como SUBCIRCUITOS** (macromodelo: referencia + amp de error + transistor de paso + límite de corriente). **Verificado en ngspice.** Para LTspice. |
| `easyeda-guia.md` | Paso a paso para reproducir el esquemático y la PCB en EasyEDA. |
| `multisim-guia.md` | Paso a paso para simular en NI Multisim y generar el `.msm`. |
| `esquematico.png/.pdf/.svg` | **Esquemático para el informe** (imagen). PDF/SVG vectoriales para imprimir sin pixelar. |
| `esquematico_fuente.py` | Script (schemdraw) que genera el esquemático; editable para regenerarlo. |

**Resultados de simulación verificados** (`simulacion-spice-completa.cir`, carga ~0,5 A/riel):
`+12 V → +11,97 V` · `−12 V → −12,00 V` · `+5 V → +5,00 V` · rizado del riel
sin regular ≈ 1,8 Vpp (18,4–20,2 V). Límite de corriente de los reguladores ≈ 1,1 A.

> **Por qué no un `.json` de EasyEDA listo:** el formato fuente de EasyEDA codifica
> pines y geometría en cadenas internas no documentadas; un archivo hecho "a mano"
> suele importar roto. La vía confiable es la guía de §`easyeda-guia.md` + el `netlist.net`
> (se arma en ~30 min). El `.cir` SPICE sí es texto estándar e importa/simula directo.
