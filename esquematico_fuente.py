import schemdraw
import schemdraw.elements as elm
from schemdraw.elements import IcPin

schemdraw.use('matplotlib')


def reg_box(d, x, y, ref, model):
    """Caja de regulador 3 terminales dibujada a mano. Devuelve (IN, OUT, GND)."""
    w, h = 2.6, 2.4
    x1, x2 = x, x + w
    y1, y2 = y - h / 2, y + h / 2
    cx = (x1 + x2) / 2
    for p, q in [((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)),
                 ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))]:
        d += elm.Line().at(p).to(q)
    d += elm.Label().at((cx, y + 0.65)).label(ref, fontsize=12)
    d += elm.Label().at((cx, y + 0.25)).label(model, fontsize=12)
    d += elm.Label().at((x1 + 0.55, y - 0.15)).label('IN', fontsize=9)
    d += elm.Label().at((x2 - 0.65, y - 0.15)).label('OUT', fontsize=9)
    d += elm.Label().at((cx, y1 + 0.28)).label('GND', fontsize=9)
    return (x1, y), (x2, y), (cx, y1)


def reg_stage(d, x, y, ref, model, in_lbl, out_lbl, prot, cin, cel, ledref, rref, rval, neg=False):
    IN, OUT, GND = reg_box(d, x, y, ref, model)

    # ----- Entrada -----
    d += elm.Line().at(IN).tox(x - 3.0)
    d += elm.Tag().at((x - 3.0, y)).label(in_lbl).left()
    d += elm.Dot().at((x - 1.7, y))
    d += elm.Capacitor().at((x - 1.7, y)).down().length(1.4).label(cin, loc='bottom', fontsize=8.5)
    d += elm.Ground()

    # ----- GND del regulador -----
    d += elm.Line().at(GND).down().length(1.3)
    d += elm.Ground()

    # ----- Diodo de proteccion (OUT->IN por arriba) -----
    ytop = y + 2.6
    d += elm.Line().at(OUT).up().toy(ytop)
    if not neg:
        d += elm.Diode().at((OUT[0], ytop)).tox(IN[0]).reverse().label(prot, fontsize=9, loc='top')
    else:
        d += elm.Diode().at((OUT[0], ytop)).tox(IN[0]).label(prot, fontsize=9, loc='top')
    d += elm.Line().at((IN[0], ytop)).down().toy(y)

    # ----- Salida -----
    ox = OUT[0]
    jcap, jled, jtag = ox + 1.6, ox + 3.7, ox + 5.3
    d += elm.Line().at(OUT).tox(jtag)
    d += elm.Tag().at((jtag, y)).label(out_lbl).right()

    d += elm.Dot().at((jcap, y))
    cap = elm.Capacitor2(polar=True).at((jcap, y)).down().length(1.6).label(cel, loc='bottom', fontsize=8.5)
    if neg:
        cap = cap.reverse()
    d += cap
    d += elm.Ground()

    d += elm.Dot().at((jled, y))
    if not neg:
        d += elm.Resistor().at((jled, y)).down().length(1.5).label(f'{rref} {rval}', fontsize=8.5, loc='bottom')
        d += elm.LED().down().length(1.5).label(ledref, fontsize=9)
        d += elm.Ground()
    else:
        d += elm.LED().at((jled, y)).down().length(1.5).reverse().label(ledref, fontsize=9)
        d += elm.Resistor().down().length(1.5).label(f'{rref} {rval}', fontsize=8.5, loc='bottom')
        d += elm.Ground()


with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=11, unit=2.0)

    d += elm.Label().at((11, 14)).label(
        'FUENTE DE TENSION DUAL   +12V / -12V / +5V   (1 A)', fontsize=18)

    # ================= ENTRADA + RECTIFICACION =================
    d += elm.Label().at((-5.6, 5.7)).label('Del secundario\ncon tap central\n15-0-15 VAC', fontsize=10)
    src1 = elm.SourceSin().at((-4.8, 3.5)).up().length(2.0).label('V1', fontsize=10)
    d += src1
    d += elm.Ground().at(src1.start)
    src2 = elm.SourceSin().at(src1.start).down().length(2.0).label('V2', fontsize=10, loc='bottom')
    d += src2

    d += elm.Switch().at(src1.end).right().length(1.6).label('SW1', fontsize=10)
    d += elm.Fuse().right().length(1.6).label('F1', fontsize=10)
    d += elm.Line().right().length(0.6)
    ac1_end = d.here
    d += elm.Line().at(src2.end).right().length(0.6)
    ac2_end = d.here

    br = elm.Ic(pins=[IcPin('~1', side='left', slot='3/4'),
                      IcPin('~2', side='left', slot='1/4'),
                      IcPin('Vp', side='right', slot='3/4'),
                      IcPin('Vn', side='right', slot='1/4')],
                size=(2.2, 3.4), label='BR1\nPUENTE', plblsize=11)
    br = br.at((1.2, 3.0)).anchor('~1')
    d += br
    d += elm.Wire('-|').at(ac1_end).to(br.absanchors['~1'])
    d += elm.Wire('-|').at(ac2_end).to(br.absanchors['~2'])

    d += elm.Line().at(br.absanchors['Vp']).right().length(0.9)
    vpj = d.here
    d += elm.Dot()
    d += elm.Capacitor2(polar=True).at(vpj).down().length(1.6).label('C1\n4700u', loc='bottom', fontsize=8.5)
    d += elm.Ground()
    d += elm.Line().at(vpj).right().length(1.2)
    d += elm.Tag().label('VRAW+').right()

    d += elm.Line().at(br.absanchors['Vn']).right().length(2.7)
    vnj = d.here
    d += elm.Dot()
    d += elm.Capacitor2(polar=True).at(vnj).down().length(1.6).reverse().label('C2\n4700u', loc='bottom', fontsize=8.5)
    d += elm.Ground()
    d += elm.Line().at(vnj).right().length(1.2)
    d += elm.Tag().label('VRAW-').right()

    # ================= REGULADORES =================
    reg_stage(d, 8.5, 9.5, 'U1', '7812', 'VRAW+', '+12V', 'D1', 'C5\n0.33u', 'C7\n10u',
              'D4 verde', 'R1', '1k')
    reg_stage(d, 16, 0.0, 'U2', '7912', 'VRAW-', '-12V', 'D2', 'C8\n0.33u', 'C10\n10u',
              'D5 rojo', 'R2', '1k', neg=True)
    reg_stage(d, 26, 9.5, 'U3', '7805', '+12V', '+5V', 'D3', 'C11\n0.33u', 'C13\n10u',
              'D6 amar', 'R3', '220')

    d += elm.Label().at((27, 5.0)).label(
        'U3 (+5V) toma su entrada\ndel riel +12V (cascada)', fontsize=10)

    out = '/root/baliaga/ea2/fuente-dual-pcb/esquematico'
    d.save(out + '.png', dpi=150)
    d.save(out + '.pdf')
    d.save(out + '.svg')
    d.save('/tmp/esquematico.png', dpi=120)

print("OK guardado en fuente-dual-pcb/esquematico.{png,pdf,svg}")
