import math
def blob(cx,cy,r,n=60,ph=0.4):
    pts=[]
    for k in range(n):
        a=k/n*2*math.pi
        rr=r*(1+.13*math.sin(a*6+ph)+.05*math.sin(a*3-1))
        pts.append(f"{cx+math.cos(a)*rr:.1f},{cy+math.sin(a)*rr:.1f}")
    return "M"+" L".join(pts)+"Z"
stars="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff" opacity="{o}"/>' for x,y,r,o in [(160,180,4,.6),(250,560,3,.5),(900,220,5,.7),(760,330,3,.5),(980,420,4,.6),(140,760,3,.4),(330,880,4,.5),(700,140,3,.6),(420,250,3,.45),(860,480,3,.5)])
region="M470 1080 L470 700 L600 700 L600 560 L1080 560 L1080 1080Z"
line="M470 1080 L470 700 L600 700 L600 560 L1080 560"
trail="M600 560 L600 450 L478 450"
bg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
<defs>
<radialGradient id="night" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#16424a"/><stop offset=".55" stop-color="#0b2328"/><stop offset="1" stop-color="#040b0d"/></radialGradient>
<linearGradient id="sky" x1="0" y1="560" x2="0" y2="1080" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#1d5d6e"/><stop offset=".55" stop-color="#5b8f96"/><stop offset="1" stop-color="#f4a6a0"/></linearGradient>
<radialGradient id="moonglow"><stop offset="0" stop-color="#fff3c9" stop-opacity=".7"/><stop offset="1" stop-color="#fff3c9" stop-opacity="0"/></radialGradient>
<radialGradient id="body" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#6a33a0"/><stop offset=".6" stop-color="#2a1146"/><stop offset="1" stop-color="#0c0414"/></radialGradient>
<radialGradient id="aura"><stop offset="0" stop-color="#b056ff" stop-opacity=".55"/><stop offset="1" stop-color="#b056ff" stop-opacity="0"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<clipPath id="reg"><path d="{region}"/></clipPath>
</defs>
<rect width="1080" height="1080" fill="url(#night)"/>
{stars}
<g clip-path="url(#reg)">
 <rect x="0" y="560" width="1080" height="520" fill="url(#sky)"/>
 <circle cx="840" cy="680" r="190" fill="url(#moonglow)"/>
 <circle cx="840" cy="680" r="62" fill="#fff3c9"/>
 <path d="M440 900 C560 820 660 860 760 830 C860 800 960 840 1080 800 L1080 1080 L440 1080Z" fill="#1f4d4a"/>
 <path d="M440 960 C580 900 700 950 820 920 C920 895 1000 930 1080 910 L1080 1080 L440 1080Z" fill="#123635"/>
 <path d="M700 905 l18 -52 l18 52z M760 895 l14 -40 l14 40z M960 880 l16 -48 l16 48z" fill="#0f2b2b"/>
 <ellipse cx="660" cy="1010" rx="60" ry="16" fill="#2f7a55"/>
 <g transform="translate(660 1004)" fill="#ff8fb8">
  <ellipse rx="10" ry="26" transform="rotate(-40) translate(0 -18)"/><ellipse rx="10" ry="26" transform="rotate(40) translate(0 -18)"/>
  <ellipse rx="10" ry="28" fill="#ffd6e6" transform="translate(0 -20)"/><ellipse rx="9" ry="22" fill="#ffd6e6" transform="rotate(-75) translate(0 -14)"/><ellipse rx="9" ry="22" fill="#ffd6e6" transform="rotate(75) translate(0 -14)"/>
 </g>
</g>
<path d="{line}" fill="none" stroke="#e6ff6e" stroke-width="34" stroke-linejoin="round" stroke-linecap="round" opacity=".55" filter="url(#glow)"/>
<path d="{line}" fill="none" stroke="#f6ffc8" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>
<path d="{trail}" fill="none" stroke="#e6ff6e" stroke-width="40" stroke-linejoin="round" stroke-linecap="round" opacity=".6" filter="url(#glow)"/>
<path d="{trail}" fill="none" stroke="#fbffe0" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>
<g transform="translate(38 4) scale(.86)"><circle cx="300" cy="330" r="240" fill="url(#aura)"/>
<path d="{blob(300,330,135)}" fill="url(#body)"/>
<path d="M200 260 A120 120 0 0 1 300 205" fill="none" stroke="#e3c4ff" stroke-width="9" stroke-linecap="round" opacity=".45"/>
<g>
 <ellipse cx="258" cy="318" rx="30" ry="40" fill="#ffe9ff"/><ellipse cx="342" cy="318" rx="30" ry="40" fill="#ffe9ff"/>
 <circle cx="272" cy="332" r="17" fill="#8a4cff"/><circle cx="356" cy="332" r="17" fill="#8a4cff"/>
 <circle cx="274" cy="334" r="8" fill="#0a0310"/><circle cx="358" cy="334" r="8" fill="#0a0310"/>
 <circle cx="267" cy="326" r="5" fill="#fff"/><circle cx="351" cy="326" r="5" fill="#fff"/>
 <path d="M282 385 Q300 398 318 385" fill="none" stroke="#f5dcff" stroke-width="7" stroke-linecap="round"/>
</g></g>
</svg>'''
fx,fy=478,450
fg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
<defs>
<radialGradient id="halo"><stop offset="0" stop-color="#f8ffb0" stop-opacity=".95"/><stop offset=".3" stop-color="#e6ff6e" stop-opacity=".45"/><stop offset="1" stop-color="#e6ff6e" stop-opacity="0"/></radialGradient>
<radialGradient id="tail" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#f4ff9a"/><stop offset="1" stop-color="#d4f04a"/></radialGradient>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<circle cx="{fx}" cy="{fy}" r="300" fill="url(#halo)"/>
<g transform="translate({fx} {fy}) rotate(-90) scale(1.45)">
 <ellipse cx="-34" cy="-6" rx="30" ry="62" fill="#ffffff" opacity=".75" transform="rotate(-35 -34 -6)"/>
 <ellipse cx="34" cy="-6" rx="30" ry="62" fill="#ffffff" opacity=".75" transform="rotate(35 34 -6)"/>
 <ellipse cx="0" cy="-22" rx="24" ry="30" fill="#17251f"/>
 <circle cx="0" cy="-58" r="19" fill="#17251f"/>
 <path d="M-8 -72 Q-22 -100 -34 -104 M8 -72 Q22 -100 34 -104" stroke="#17251f" stroke-width="6" fill="none" stroke-linecap="round"/>
 <ellipse cx="0" cy="34" rx="38" ry="50" fill="#f4ff9a" filter="url(#soft)"/>
 <ellipse cx="0" cy="32" rx="34" ry="46" fill="url(#tail)"/>
</g>
</svg>'''
open('bg.svg','w').write(bg);open('fg.svg','w').write(fg)
full=bg.replace('</svg>','')+fg.split('</defs>',1)[1].replace('<defs>','')
# need fg defs too
fgdefs=fg.split('<defs>')[1].split('</defs>')[0]
full=bg.replace('</defs>',fgdefs+'</defs>').replace('</svg>',fg.split('</defs>',1)[1])
open('full.svg','w').write(full)
