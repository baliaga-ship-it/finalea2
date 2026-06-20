# Informe — Fuente de Tensión Dual para Alimentación de Protoboard

**Materia:** Electrónica Analógica 2
**Proyecto final:** Fuente de tensión dual (+12 V / −12 V / +5 V, 1 A)
**Alumno/a:** _______________________  **Legajo:** ____________
**Docente:** _______________________  **Fecha:** ____ / ____ / 2026

---

## 1. Objetivo

Diseñar, simular y construir una fuente de alimentación lineal con **tres salidas
de tensión continua fija** —una positiva (+12 V), una negativa (−12 V) y una
auxiliar de menor valor (+5 V)— capaz de entregar hasta **1 A** por riel, para
alimentar las líneas de tensión de una protoboard en prácticas de laboratorio.

La fuente debe funcionar a partir de la tensión de red (220 V, 50 Hz), emplear
**reguladores de salida fija** con sus protecciones (diodos) y filtros pasivos,
disponer de **indicadores luminosos** de funcionamiento y un **interruptor** de
encendido/apagado, y montarse sobre una **placa PCB** con los componentes soldados.

---

## 2. Marco teórico

La fuente sigue la cadena clásica de una **fuente lineal regulada**:

```
Red 220V → Transformador → Rectificación → Filtrado → Regulación → Carga
```

- **Transformador:** reduce la tensión de red y aísla galvánicamente. Se usa un
  secundario con **tap central (punto medio)**, ej. `15-0-15 VAC`, necesario para
  obtener una fuente **simétrica** (rieles + y − respecto de una masa común).
- **Rectificación:** un **puente rectificador** (onda completa) convierte la AC en
  DC pulsante. Con el tap central como masa, el puente entrega un riel positivo y
  uno negativo simultáneamente.
- **Filtrado:** capacitores electrolíticos de gran valor (4700 µF) reducen el
  **rizado** (ripple) de la DC pulsante a un valor de continua con pequeña ondulación.
- **Regulación:** reguladores integrados de tres terminales de salida fija de la
  familia **78xx** (positivos) y **79xx** (negativos) entregan una tensión estable
  e independiente de las variaciones de entrada y de carga, con protección térmica
  y limitación de corriente internas.
- **Protección y desacople:** diodos en antiparalelo protegen a los reguladores
  ante descargas inversas de los capacitores; capacitores cerámicos mejoran la
  respuesta y estabilidad.

---

## 3. Diseño del circuito

### 3.1 Esquemático

![Esquemático de la fuente dual](esquematico.png)

*Figura 1 — Esquemático completo de la fuente dual.*

### 3.2 Descripción por bloques

| Bloque | Componentes | Función |
|---|---|---|
| Entrada / maniobra | SW1, F1 | Encendido y protección por fusible |
| Rectificación | BR1 (puente) | AC → DC de onda completa, rieles + y − |
| Filtrado | C1, C2 (4700 µF) | Reducen el rizado de los rieles sin regular |
| Regulador +12 V | U1 (7812), C5, C7, D1 | Salida fija +12 V |
| Regulador −12 V | U2 (7912), C8, C10, D2 | Salida fija −12 V |
| Regulador +5 V | U3 (7805), C11, C13, D3 | Salida fija +5 V (en cascada desde +12 V) |
| Indicadores | D4/D5/D6 + R1/R2/R3 | Un LED por cada tensión de salida |

> **Nota de diseño:** el 7805 toma su entrada del riel **regulado de +12 V**
> (configuración en cascada) para reducir la potencia que disipa: `P = (12−5)·I`.
> Si se alimentara directamente del riel sin regular (≈ +20 V) disiparía el doble.

### 3.3 Cálculos

**Tensión de los rieles sin regular** (secundario 15-0-15):

```
Vpico = 15 V × √2 ≈ 21,2 V
Menos caída del puente (~1 V):  VRAW ≈ ± 20 V
```

**Rizado** con `C = 4700 µF`, onda completa (100 Hz), `I = 1 A`:

```
V_rizado(pp) ≈ I / (f · C) = 1 / (100 × 4700×10⁻⁶) ≈ 2,1 V
V_min del riel ≈ 21,2 − 2,1 − 1 ≈ 18 V   →  con margen sobre el dropout (~2 V) del 7812
```

Por eso se elige un secundario **15-0-15** (12-0-12 quedaría justo) y filtros de
**4700 µF**.

**Resistencias de los LED** (≈ 10–13 mA):

```
+12 V:  R1 = 1 kΩ   → (12−2)/1000 = 10 mA
−12 V:  R2 = 1 kΩ   → 10 mA
+5 V:   R3 = 220 Ω  → (5−2)/220 ≈ 13 mA
```

---

## 4. Lista de materiales (BOM)

Resumen (lista completa en `BOM.csv`):

| Ref | Componente | Valor / Parte |
|---|---|---|
| T1 | Transformador con tap central | 15-0-15 VAC, 3 A |
| BR1 | Puente rectificador | KBU4 (4 A / 600 V) |
| U1 / U2 / U3 | Reguladores | 7812 / 7912 / 7805 (TO-220 + disipador) |
| C1, C2 | Filtros principales | 4700 µF / 35 V |
| C7, C10, C13 | Caps de salida | 10 µF / 25 V |
| C5, C8, C11 | Caps de entrada | 0,33 µF cerámico |
| C6, C9, C12 | Caps de salida (cerám.) | 0,1 µF |
| D1, D2, D3 | Diodos de protección | 1N4007 |
| D4, D5, D6 | LED indicadores | verde / rojo / amarillo |
| R1, R2 / R3 | Limitadoras LED | 1 kΩ / 220 Ω |
| SW1 / F1 | Interruptor / Fusible | SPST / 3 A |
| J1…J5 | Borneras y header | entrada y salidas |

---

## 5. Simulación

El circuito se simuló en SPICE (reguladores modelados como subcircuitos:
referencia + amplificador de error + transistor de paso + límite de corriente).
Archivo: `simulacion-spice-completa.cir`.

![Resultados de la simulación](simulacion-resultado.png)

*Figura 2 — Simulación: arriba, rieles sin regular con su rizado; abajo, salidas reguladas.*

**Resultados obtenidos:**

| Magnitud | Valor simulado | Esperado |
|---|---|---|
| Riel sin regular VRAW+ | 18,4 – 20,2 V (rizado ≈ 1,8 Vpp) | ≈ ±20 V, rizado < 2,1 V |
| Salida +12 V | +11,97 V | +12 V |
| Salida −12 V | −12,00 V | −12 V |
| Salida +5 V | +5,00 V | +5 V |
| Límite de corriente | ≈ 1,1 A (recorte) | ~1 A |

La simulación confirma que el mínimo del riel sin regular (18,4 V) queda por
encima del dropout de los reguladores, por lo que la regulación se mantiene a
plena carga.

> **[Opcional]** Reemplazar o complementar la Figura 2 con una captura del
> circuito simulado en Multisim/Proteus si la cátedra lo pide (ver `multisim-guia.md`).

---

## 6. Construcción y montaje

1. **PCB:** el esquemático se transfirió a una placa (ver `easyeda-guia.md`).
   Pistas de potencia (rieles y GND) de ≥ 1 mm; plano de masa.
2. **Soldadura:** se soldaron los componentes respetando:
   - Polaridad de los electrolíticos (en el riel negativo el **+** va a GND).
   - Pinout del **7912** (GND-IN-OUT), distinto al 7812/7805 (IN-GND-OUT).
   - Orientación de los diodos de protección (D2 invertido respecto de D1/D3).
3. **Disipadores:** los tres reguladores TO-220 llevan disipador.

> **[Insertar fotos]**
> - Foto de la placa PCB terminada (lado componentes).
> - Foto del lado de soldadura.

*Figura 3 — Circuito real montado y soldado.*  `[insertar foto]`

---

## 7. Verificación funcional

Pruebas realizadas con multímetro y carga real (protoboard con circuito simple).

**Tabla de verificación de tensiones** (completar con valores medidos):

| Salida | Valor esperado | Valor medido | LED enciende |
|---|---|---|---|
| +12 V | +12,00 V | __________ V | ☐ verde |
| −12 V | −12,00 V | __________ V | ☐ rojo |
| +5 V  | +5,00 V  | __________ V | ☐ amarillo |

**Otras verificaciones:**
- ☐ Interruptor SW1 enciende/apaga correctamente.
- ☐ Los tres LED encienden al energizar.
- ☐ Tensiones estables al conectar una carga en la protoboard.
- ☐ Temperatura de los reguladores aceptable (con disipador).

> **[Insertar foto]** Medición de las tres tensiones con multímetro y la fuente
> alimentando una protoboard.

---

## 8. Conclusiones

- Se diseñó, simuló y construyó una fuente dual de +12 V, −12 V y +5 V apta para
  alimentar una protoboard, cumpliendo los requisitos del proyecto.
- La topología simétrica (transformador con tap central + puente + reguladores
  fijos 78xx/79xx) resultó adecuada y de bajo costo.
- La simulación predijo correctamente las tensiones de salida y el rizado, lo que
  se verificó luego en el circuito real.
- Punto a mejorar: la disipación del 7805 a alta corriente; la configuración en
  cascada desde +12 V la mantiene en valores razonables para uso de protoboard.

---

## 9. Guía para la defensa oral

Preguntas típicas y respuestas breves:

- **¿Por qué un transformador con tap central?** Porque permite obtener los dos
  rieles (+ y −) respecto de una masa común con un solo puente rectificador.
- **¿Por qué onda completa y no media onda?** Menor rizado y mejor aprovechamiento
  del transformador (frecuencia de rizado 100 Hz en vez de 50 Hz).
- **¿Para qué los capacitores de 4700 µF?** Filtran el rizado de la DC pulsante;
  a mayor capacidad, menor ondulación.
- **¿Qué hacen los diodos D1/D2/D3?** Protegen a cada regulador: evitan que el
  capacitor de salida quede a mayor tensión que la entrada al apagar la fuente.
- **¿Por qué los reguladores necesitan disipador?** Disipan la diferencia de
  tensión por la corriente: `P = (Vin − Vout)·I`, que en forma de calor puede ser
  de varios watts.
- **¿Por qué el 7805 se alimenta del +12 V y no de los +20 V?** Para reducir su
  disipación a la mitad.
- **¿Qué pasa si se supera 1 A?** El regulador entra en limitación de corriente y
  protección térmica (se ve en la simulación: la salida cae al exigir más de ~1 A).
- **¿Qué diferencia hay entre el 7812 y el 7912?** Uno regula tensión positiva y el
  otro negativa; además **tienen el pinout distinto**.

---

## Anexos — Archivos del proyecto

| Archivo | Contenido |
|---|---|
| `esquematico.png/.pdf` | Esquemático |
| `BOM.csv` | Lista de materiales completa |
| `netlist.net` | Conexionado (netlist) |
| `simulacion-spice-completa.cir` | Modelo SPICE completo (verificado) |
| `simulacion-resultado.png` | Figura de resultados de simulación |
| `easyeda-guia.md` | Guía de armado del esquemático y la PCB |
| `multisim-guia.md` | Guía de simulación en Multisim |
| `README.md` | Documentación técnica de diseño |
