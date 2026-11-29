"""Logo Frida & Mina redesenhado em vetor: casquinha de três bolas com o & cursivo vazado e a assinatura fina."""
SCOOP = "M50 4a19 19 0 0 1 18.4 23.8A16.5 16.5 0 0 1 77 60H23a16.5 16.5 0 0 1 8.6-32.2A19 19 0 0 1 50 4z"
CONE = "M24 58h52L50 138z"
AMP = "M67 106C55 90 41 72 43 51C44 37 59 37 58 50C57 63 38 72 38 89C38 105 56 109 66 89"
def icone(cor="#111", fundo="#fff", vb=True):
    return (f'<path d="{SCOOP}" style="fill:{cor}"/><path d="{CONE}" style="fill:{cor}"/>'
            f'<path d="{AMP}" fill="none" style="stroke:{fundo}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
L = {
 "F": ("M0 0.5V40M0 0.5H11M0 18H9", 11),
 "R": ("M0 40V0.5H5C12.5 0.5 12.5 19 5 19H0M5.5 19L12 40", 12),
 "I": ("M-3.5 0.5H3.5M0 0.5V40M-3.5 40H3.5", 0),
 "D": ("M0 0.5V40H3C15.5 40 15.5 0.5 3 0.5Z", 12.5),
 "A": ("M0 40L6.5 0.5L13 40M2.3 26H10.7", 13),
 "M": ("M0 40V0.5L7.5 26L15 0.5V40", 15),
 "N": ("M0 40V0.5L12 40V0.5", 12),
}
def palavra(txt, x0, gap=7):
    out=[]; x=x0
    for ch in txt:
        d,w=L[ch]
        if ch=="I": x+=3.5
        out.append(f'<path transform="translate({x:.1f} 0)" d="{d}"/>')
        x+=w+gap+(3.5 if ch=="I" else 0)
    return "".join(out), x-gap
def logo(cor="#111", fundo="#fff"):
    a,xa=palavra("FRIDA",0)
    ix=xa+3  # casquinha
    b,xb=palavra("MINA",ix+49)
    ic=f'<g transform="translate({ix:.1f} -4) scale(.5)">{icone(cor,fundo)}</g>'
    return (f'<svg viewBox="-4 -6 {xb+8:.0f} 74" role="img" aria-label="Frida &amp; Mina">'
            f'<g fill="none" style="stroke:{cor}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{a}{b}</g>{ic}</svg>')
