# -*- coding: utf-8 -*-
"""Bīdes ausu (fin plate) nestspējas tabula nodaļai 09-terauds/04-savienojumi.md.

Viena vertikāla M20 8.8 skrūvju rinda, S355 (f_y = 355, f_u = 490 MPa), auss t = 10 mm,
sija bez izgriezuma. Pārbaudes: LVS EN 1993-1-8 3.4. tabula un 3.10.2(3), skrūvju grupas
ekscentricitāte, auss bīde un liece pēc SCI P358 5.5. sadaļas (Check 2-4).
Palaist: python tools/auss_savienojums.py
"""
from math import sqrt

FY, FU, FUB = 355.0, 490.0, 800.0
G0, G2 = 1.0, 1.25
D, D0, AS = 20.0, 22.0, 245.0
TP, E2, E2B, GAP = 10.0, 40.0, 40.0, 10.0
Z = E2B + GAP                       # no balsta virsmas līdz skrūvju asij
FV = 0.6 * FUB * AS / G2 / 1e3      # viena bīdes plakne caur vītni

# profils: h, b, tw, tf, r
PROFILI = {
    'IPE 180': (180, 91, 5.3, 8.0, 9), 'IPE 200': (200, 100, 5.6, 8.5, 12),
    'IPE 220': (220, 110, 5.9, 9.2, 12), 'IPE 240': (240, 120, 6.2, 9.8, 15),
    'IPE 270': (270, 135, 6.6, 10.2, 15), 'IPE 300': (300, 150, 7.1, 10.7, 15),
    'IPE 330': (330, 160, 7.5, 11.5, 18), 'IPE 360': (360, 170, 8.0, 12.7, 18),
    'IPE 400': (400, 180, 8.6, 13.5, 21), 'IPE 450': (450, 190, 9.4, 14.6, 21),
    'IPE 500': (500, 200, 10.2, 16.0, 21),
    'HEA 160': (152, 160, 6.0, 9.0, 15), 'HEA 180': (171, 180, 6.0, 9.5, 15),
    'HEA 200': (190, 200, 6.5, 10.0, 18), 'HEA 220': (210, 220, 7.0, 11.0, 18),
    'HEA 240': (230, 240, 7.5, 12.0, 21), 'HEA 260': (250, 260, 7.5, 12.5, 24),
    'HEA 280': (270, 280, 8.0, 13.0, 24), 'HEA 300': (290, 300, 8.5, 14.0, 27),
}
# ausis: n, e1, p1; pēdējā (solis 50 mm) ir tikai salīdzinājumam, jo p < 2,4·d0
AUSIS = [(5, 40, 70), (4, 40, 70), (3, 40, 70), (2, 50, 80), (2, 40, 70), (2, 30, 70), (2, 30, 60), (2, 35, 50)]


def bearing(e_par, e_perp, p_par, p_perp, t):
    """F_b,Rd (kN); p_* = None, ja šajā virzienā ir tikai viena skrūve."""
    k1 = min(2.8 * e_perp / D0 - 1.7, 2.5)
    if p_perp:
        k1 = min(k1, 1.4 * p_perp / D0 - 1.7)
    ab = min(e_par / (3 * D0), FUB / FU, 1.0)
    if p_par:
        ab = min(ab, p_par / (3 * D0) - 0.25)
    return k1 * ab * FU * D * t / G2 / 1e3


def nestspeja(prof, auss):
    h, b, tw, tf, r = PROFILI[prof]
    n, e1, p1 = auss
    hp = 2 * e1 + (n - 1) * p1
    beta = 6 * Z / (n * (n + 1) * p1)            # horizontālā daļa uz 1 kN griezes spēka
    grupa = lambda fver, fhor: 1 / sqrt((1 / n / fver) ** 2 + (beta / fhor) ** 2)
    v = {'skrūves': grupa(FV, FV)}
    v['auss spiede'] = grupa(bearing(e1, E2, p1, None, TP), bearing(E2, e1, None, p1, TP))
    e1b = h / 2 - (n - 1) * p1 / 2               # auss pa vidu sijas augstumam
    v['sieniņas spiede'] = grupa(bearing(e1b, E2B, p1, None, tw), bearing(E2B, e1b, None, p1, tw))
    s3 = sqrt(3)
    v['auss bīde bruto'] = hp * TP * FY / (1.27 * s3 * G0) / 1e3
    v['auss bīde neto'] = TP * (hp - n * D0) * FU / (s3 * G2) / 1e3
    v['auss bloks'] = (0.5 * FU * TP * (E2 - D0 / 2) / G2
                       + FY * TP * (hp - e1 - (n - 0.5) * D0) / (s3 * G0)) / 1e3
    if hp < 2.73 * Z:
        v['auss liece'] = TP * hp ** 2 / 6 * FY / Z / G0 / 1e3
    A = 2 * b * tf + (h - 2 * tf) * tw + (4 - 3.141592654) * r * r
    av = max(A - 2 * b * tf + (tw + 2 * r) * tf, (h - 2 * tf) * tw)
    v['sieniņas bīde bruto'] = av * FY / s3 / G0 / 1e3
    v['sieniņas bīde neto'] = (av - n * D0 * tw) * FU / s3 / G2 / 1e3
    v['sieniņas bloks'] = (0.5 * FU * tw * (E2B - D0 / 2) / G2
                           + FY * tw * (e1b + (n - 1) * p1 - (n - 0.5) * D0) / (s3 * G0)) / 1e3
    kur = min(v, key=v.get)
    return hp, v[kur], kur, v


if __name__ == '__main__':
    for prof, (h, b, tw, tf, r) in PROFILI.items():
        d = h - 2 * tf - 2 * r
        print(f'\n{prof}: d = {d:.0f}, 0,6h = {0.6 * h:.0f}, tw = {tw}')
        for a in AUSIS:
            if 2 * a[1] + (a[0] - 1) * a[2] <= d - 10:
                hp, vrd, kur, v = nestspeja(prof, a)
                print(f'  {a[0]}xM20 {a[1]}/{a[2]} H={hp} {"OK " if hp >= 0.6 * h else "<0,6h"}'
                      f' V={vrd:.0f} kN ({kur}) skrūves {v["skrūves"]:.0f}')
