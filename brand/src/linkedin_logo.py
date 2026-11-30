"""Build the Clarusac LinkedIn logo (colour) from scratch: python3 src/linkedin_logo.py [out.svg].
Approved steps (2026-11-30): Open C turned 45°, sand ground #E6DFBF with teal washes and a sheen (as the banner),
ring #3C7B90 lit as a tube from the bright point, soft shadow cast away from it, tips bitten by a circle around the dot,
tip corners rounded a touch, fine sand grain on the ring, white point with glow, streaks and ghost rings."""
import sys
R, SW = 44, 14                 # ring radius and width, in the mark's local frame (ring centre 58,66)
DX, DY, DOT, BITE = 102, 66, 11, 27   # the bright point sits on the ring path; the bite circle around it cuts the tips
ROUND = 0.85                   # how much the tip corners are softened (blur radius before the alpha threshold)
ring = f"M{58-R} 66 a{R} {R} 0 1 0 {2*R} 0 a{R} {R} 0 1 0 {-2*R} 0"
X, Y = 271.6, 128.4            # the bright point on the 400 canvas (mark scaled 2.3, turned -45°)
defs = f"""
<linearGradient id='sw' x1='0' y1='0' x2='1' y2='1'><stop offset='.3' stop-color='#fff' stop-opacity='0'/><stop offset='.5' stop-color='#fff' stop-opacity='.18'/><stop offset='.7' stop-color='#fff' stop-opacity='0'/></linearGradient>
<radialGradient id='tw1' cx='0' cy='400' r='380' gradientUnits='userSpaceOnUse'><stop offset='0' stop-color='#3C7B90' stop-opacity='.5'/><stop offset='.45' stop-color='#69AABF' stop-opacity='.2'/><stop offset='1' stop-color='#69AABF' stop-opacity='0'/></radialGradient>
<radialGradient id='tw2' cx='400' cy='0' r='300' gradientUnits='userSpaceOnUse'><stop offset='0' stop-color='#69AABF' stop-opacity='.28'/><stop offset='1' stop-color='#69AABF' stop-opacity='0'/></radialGradient>
<radialGradient id='g' cx='89.11' cy='34.89' r='64' gradientUnits='userSpaceOnUse'><stop offset='0' stop-color='#FFFFFF' stop-opacity='.95'/><stop offset='.3' stop-color='#FFFFFF' stop-opacity='.38'/><stop offset='1' stop-color='#FFFFFF' stop-opacity='0'/></radialGradient>
<radialGradient id='ray' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#fff' stop-opacity='.95'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></radialGradient>
<radialGradient id='ghost' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#fff' stop-opacity='0'/><stop offset='.7' stop-color='#fff' stop-opacity='.22'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></radialGradient>
<linearGradient id='tube' gradientUnits='userSpaceOnUse' x1='108' y1='66' x2='8' y2='66'><stop offset='0' stop-color='#5E9FB3'/><stop offset='.45' stop-color='#3C7B90'/><stop offset='1' stop-color='#25586A'/></linearGradient>
<linearGradient id='hl' gradientUnits='userSpaceOnUse' x1='108' y1='66' x2='30' y2='66'><stop offset='0' stop-color='#fff' stop-opacity='.7'/><stop offset='.5' stop-color='#fff' stop-opacity='.22'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>
<linearGradient id='core' gradientUnits='userSpaceOnUse' x1='8' y1='66' x2='108' y2='66'><stop offset='0' stop-color='#0F2E38' stop-opacity='.4'/><stop offset='.6' stop-color='#0F2E38' stop-opacity='0'/></linearGradient>
<filter id='soft' x='-30%' y='-30%' width='160%' height='160%'><feGaussianBlur stdDeviation='3.2'/></filter>
<filter id='coreb' x='-20%' y='-20%' width='140%' height='140%'><feGaussianBlur stdDeviation='1.6'/></filter>
<filter id='hlb' x='-20%' y='-20%' width='140%' height='140%'><feGaussianBlur stdDeviation='.6'/></filter>
<filter id='round' x='-10%' y='-10%' width='120%' height='120%' color-interpolation-filters='sRGB'><feGaussianBlur in='SourceAlpha' stdDeviation='{ROUND}' result='b'/><feComponentTransfer in='b' result='a'><feFuncA type='linear' slope='5' intercept='-1.9'/></feComponentTransfer><feComposite in='SourceGraphic' in2='a' operator='in'/></filter>
<filter id='specks' x='-10%' y='-10%' width='120%' height='120%' color-interpolation-filters='sRGB'><feTurbulence type='fractalNoise' baseFrequency='3.2' numOctaves='2' seed='11' result='n'/><feColorMatrix in='n' type='matrix' values='0 0 0 0 0.93  0 0 0 0 0.89  0 0 0 0 0.75  1.1 0 0 0 -0.62' result='light'/><feColorMatrix in='n' type='matrix' values='0 0 0 0 0.10  0 0 0 0 0.20  0 0 0 0 0.22  0 1.0 0 0 -0.6' result='dark'/><feMerge result='m'><feMergeNode in='dark'/><feMergeNode in='light'/></feMerge><feComposite in='m' in2='SourceAlpha' operator='in'/></filter>
<mask id='bite' maskUnits='userSpaceOnUse' x='-20' y='-20' width='160' height='170'><rect x='-20' y='-20' width='160' height='170' fill='#fff'/><circle cx='{DX}' cy='{DY}' r='{BITE}' fill='#000'/></mask>"""
P = lambda stroke, w, extra='': f"<path d='{ring}' fill='none' stroke='{stroke}' stroke-width='{w}' {extra}/>"
cut = lambda inner: f"<g filter='url(#round)'><g mask='url(#bite)'>{inner}</g></g>"
shadow = f"<g opacity='.22' filter='url(#soft)' transform='translate(-5 7)'><g transform='rotate(-45 58 66)'>{cut(P('#2E4A3E', SW))}</g></g>"
glow = "<circle cx='89.11' cy='34.89' r='64' fill='url(#g)'/>"
mark = ("<g transform='rotate(-45 58 66)'>"
        + cut(P('url(#tube)', SW) + P('url(#core)', 6, "filter='url(#coreb)' transform='translate(-2 0)'") + P('url(#hl)', 3, "filter='url(#hlb)' transform='translate(2.2 0)'"))
        + f"<g mask='url(#bite)'><g filter='url(#specks)'>{P('#000', SW - 0.6)}</g></g>"   # grain under the mask only: the round filter's threshold would erase sparse specks
        + f"<circle cx='{DX}' cy='{DY}' r='{DOT}' fill='#FFFFFF'/></g>")
ghosts = ''.join(f"<circle cx='{X+(200-X)*t:.1f}' cy='{Y+(200-Y)*t:.1f}' r='{r}' fill='url(#ghost)' opacity='{o}'/>" for t, r, o in [(.55, 10, .9), (1.05, 22, .8), (1.45, 9, .9), (1.8, 34, .6)])
rays = (f"<g style='mix-blend-mode:screen'><ellipse cx='{X}' cy='{Y}' rx='150' ry='2.2' fill='url(#ray)'/><ellipse cx='{X}' cy='{Y}' rx='2.2' ry='110' fill='url(#ray)'/>"
        f"<ellipse cx='{X}' cy='{Y}' rx='70' ry='1.4' fill='url(#ray)' transform='rotate(45 {X} {Y})'/><ellipse cx='{X}' cy='{Y}' rx='70' ry='1.4' fill='url(#ray)' transform='rotate(-45 {X} {Y})'/></g>")
svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 400' width='800' height='800'><defs>{defs}</defs>"
       "<rect width='400' height='400' fill='#E6DFBF'/><rect width='400' height='400' fill='url(#tw1)'/><rect width='400' height='400' fill='url(#tw2)'/><rect width='400' height='400' fill='url(#sw)'/>"
       f"<g transform='translate(200 200) scale(2.3) translate(-58 -66)'>{shadow}{glow}{mark}</g>{ghosts}{rays}</svg>")
open(sys.argv[1] if len(sys.argv) > 1 else 'li-texture.svg', 'w').write(svg)
