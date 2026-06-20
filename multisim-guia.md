# Guía para simular la fuente dual en NI Multisim (.msm)

> **Sobre el `.msm`:** es el formato binario propietario de Multisim. No se puede
> generar válido fuera del programa. Con esta guía armás el circuito en Multisim y,
> al hacer `File > Save`, **Multisim crea el `.msm`** (o `.ms14` en versiones nuevas).
> Atajo: probá `File > Open` con `simulacion-completa.cir` para importar la netlist
> SPICE; si tu versión no la convierte bien, armalo a mano con estos pasos.

## 1. Componentes (desde `Place > Component`, base de datos *Master*)

| Componente Multisim | Grupo / Familia | Ref | Cant |
|---|---|---|---|
| **TS_AUDIO** o **TRANSFORMER** con tap central (CT) | Basic → TRANSFORMER | T1 | 1 |
| **LM7812CT** | Power → VOLTAGE_REGULATOR | U1 | 1 |
| **LM7912CT** | Power → VOLTAGE_REGULATOR | U2 | 1 |
| **LM7805CT** | Power → VOLTAGE_REGULATOR | U3 | 1 |
| **1N4007** (×4 puente + 3 protección) | Diodes → DIODE | D1..D7 | 7 |
| **LED** verde / rojo / amarillo | Diodes → LED | — | 3 |
| **CAP_ELECTROLIT** 4700µF | Basic → CAP_ELECTROLIT | C1,C2 | 2 |
| **CAP_ELECTROLIT** 10µF | Basic → CAP_ELECTROLIT | C7,C10,C13 | 3 |
| **CAPACITOR** 0.1µF / 0.33µF | Basic → CAPACITOR | varios | 8 |
| **RESISTOR** 1k / 220 / 10k | Basic → RESISTOR | R1..R5 | 5 |
| **AC_POWER** o **AC_VOLTAGE** | Sources → POWER_SOURCES | V1 | 1 |
| **SPST / SPDT switch** | Basic → SWITCH | SW1 | 1 |
| **FUSE** | Basic → FUSE | F1 | 1 |
| **GROUND** | Sources → POWER_SOURCES | — | varios |

> **Truco para el secundario con tap central:** si no encontrás un trafo con CT,
> usá **dos fuentes AC en serie** (`AC_VOLTAGE` 15 Vrms cada una) y el nodo del medio
> como **GND** (un símbolo GROUND). Es lo que hace `simulacion-completa.cir` con V1 y V2.

## 2. Conexionado
Cableá exactamente según `netlist.net` (mismo circuito que la PCB). Recordá:
- **Tap central / nodo medio del secundario = GROUND.** El puente toma solo las dos ramas AC.
- **LM7912** tiene el pin **GND a la izquierda** (pinout distinto al 7812).
- Diodos de protección: D(7812) y D(7805) ánodo→OUT, cátodo→IN; **D(7912) invertido** (ánodo→IN, cátodo→OUT).
- Electrolíticos del riel negativo: terminal **+** hacia GND.
- El **7805 se alimenta de la salida de +12 V** (cascada).

## 3. Instrumentos de medición
- **Multímetros / Probes** en `+12V`, `-12V`, `+5V` (DC).
- **Osciloscopio** (`Simulate > Instruments > Oscilloscope`) en `VRAW+` para ver el
  **rizado** y en una salida regulada para ver que queda plana.

## 4. Análisis a correr
1. **Transient Analysis** (`Simulate > Analyses > Transient`):
   - Start: `0 s` · Stop: `0.2 s` (10 ciclos de 50 Hz) · Max step: `1e-4`.
   - Output variables: `V(+12V)`, `V(-12V)`, `V(+5V)`, `V(VRAW+)`.
2. **Resultado esperado:** rieles regulados estables en +12, −12 y +5 V; en `VRAW+`
   se ve el rizado de ~2 Vpp sobre ~20 V.
3. Probá distintas cargas (resistencias en las salidas) para verificar regulación a 1 A.

## 5. Guardar el `.msm`
`File > Save As` → elegí ubicación y nombre (ej. `fuente-dual.msm`).
Multisim genera el archivo binario nativo. Ese es el que entregás para la simulación.

---
### Si preferís ir directo
Abrí `simulacion-completa.cir` en **LTspice** o **ngspice** (gratuitos) y corré la
simulación sin armar nada: ya trae el circuito completo con reguladores modelados y
las gráficas indicadas al final del archivo.
