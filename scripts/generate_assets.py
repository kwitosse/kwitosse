import random, math, sys, html
out = sys.argv[1]
T = {
 'dark': dict(bg1='#0d1117',bg2='#161b22',card='#161b22',cardb='#30363d',fg='#e6edf3',mut='#8b949e',edge='#30363d',a1='#8b5cf6',a2='#22d3ee',a3='#f472b6',ok='#3fb950',pill='#21262d'),
 'light':dict(bg1='#ffffff',bg2='#f6f8fa',card='#ffffff',cardb='#d0d7de',fg='#1f2328',mut='#59636e',edge='#d0d7de',a1='#6d28d9',a2='#0891b2',a3='#db2777',ok='#1a7f37',pill='#eff2f5'),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
e = html.escape

def defs(t):
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="-0.5 0;0.5 0;-0.5 0" dur="8s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="gs" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1000" y2="0"><stop offset="0" stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{t['a2']}" stop-opacity=".30"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow2"><stop offset="0" stop-color="{t['a1']}" stop-opacity=".22"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
</defs>'''

def graph(seed, n, x0, x1, y0, y1, mind, t, flow=True):
    random.seed(seed); nodes=[]; tries=0
    while len(nodes)<n and tries<5000:
        tries+=1
        x=random.uniform(x0,x1); y=random.uniform(y0,y1)
        if all(math.hypot(x-a,y-b)>mind for a,b in nodes): nodes.append((x,y))
    edges=set()
    for i,(x,y) in enumerate(nodes):
        for j in sorted(range(len(nodes)),key=lambda j:math.hypot(nodes[j][0]-x,nodes[j][1]-y))[1:3]:
            edges.add(tuple(sorted((i,j))))
    edges=sorted(edges); s=[]
    for i,j in edges:
        (a,b),(c,d)=nodes[i],nodes[j]; s.append(f'<line class="e" x1="{a:.0f}" y1="{b:.0f}" x2="{c:.0f}" y2="{d:.0f}"/>')
    if flow:
        for k,(i,j) in enumerate(edges[::3]):
            (a,b),(c,d)=nodes[i],nodes[j]; s.append(f'<line class="p" x1="{a:.0f}" y1="{b:.0f}" x2="{c:.0f}" y2="{d:.0f}" style="animation-delay:-{k*0.7:.1f}s"/>')
    cols=[t['a1'],t['a2'],t['a3']]
    for k,(x,y) in enumerate(nodes):
        s.append(f'<circle class="n" cx="{x:.0f}" cy="{y:.0f}" r="{2.5+(k%4)}" fill="{cols[k%3]}" style="animation-delay:-{(k*0.37)%3.2:.2f}s"/>')
    return '\n'.join(s)

BASECSS = lambda t: f'''.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
.e{{stroke:{t['edge']};stroke-width:1.2}}
.p{{stroke:url(#gs);stroke-width:2;fill:none;stroke-dasharray:6 200;animation:flow 6s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-206}}}}
.n{{animation:pulse 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.45)}}}}
.in{{animation:in .9s ease-out both}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}'''
RM = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'

# ---------- header ----------
def header(t):
    W,H=1000,300
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Hi, I'm Konstantin. Agentic Engineer.">
{defs(t)}<style>{BASECSS(t)}
.h{{font-size:48px;font-weight:800;letter-spacing:-1.6px;fill:{t['fg']}}}
.s{{font-size:20px;font-weight:600;fill:{t['fg']}}}
.s2{{font-size:16px;fill:{t['mut']}}}
.m{{font-size:14px;fill:{t['a2']}}}
.chip{{fill:{t['pill']};stroke:{t['cardb']}}}
.ct{{font-size:12.5px;font-weight:600;fill:{t['mut']}}}
{RM}</style>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
<circle cx="790" cy="150" r="230" fill="url(#glow)"/><circle cx="640" cy="40" r="160" fill="url(#glow2)"/>
{graph(7,34,570,980,22,280,42,t)}
<g class="sans">
<text x="56" y="76" class="mono m in" style="animation-delay:.1s">~/kwitosse $ whoami<tspan class="cur">▍</tspan></text>
<text x="56" y="136" class="h in" style="animation-delay:.3s">Hi, I'm <tspan fill="url(#g)">Konstantin</tspan></text>
<text x="56" y="176" class="s in" style="animation-delay:.55s">Agentic Engineer — I build <tspan fill="url(#g)">with</tspan> agents, and agents <tspan fill="url(#g)">that</tspan> build.</text>
<text x="56" y="206" class="s2 in" style="animation-delay:.75s">LLMs · graph platforms · developer tooling</text>
<g class="in" style="animation-delay:.95s">
<rect class="chip" x="56" y="232" width="118" height="28" rx="14"/><circle cx="74" cy="246" r="4" fill="{t['ok']}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle><text x="85" y="250.5" class="ct">agents online</text>
<rect class="chip" x="184" y="232" width="176" height="28" rx="14"/><text x="200" y="250.5" class="ct">6 sessions in parallel</text>
<rect class="chip" x="370" y="232" width="150" height="28" rx="14"/><text x="386" y="250.5" class="ct">humans own outcomes</text>
</g></g></svg>'''

# ---------- agent terminal ----------
def terminal(t):
    W,H=1000,350
    lines=[
     ('prompt', '❯', 'agent', '"add streaming export to the graph viewer"', ''),
     ('step','◇','context ','repo map · 214 files · AGENTS.md · 6 skills',''),
     ('step','◇','plan    ','4 steps  spec → tests → impl → review',''),
     ('step','◇','edit    ','src/export/stream.ts','+128 −17'),
     ('step','◇','test    ','57 passed · 0 failed · typecheck clean',''),
     ('step','◇','review  ','2 subagents · 0 blocking findings',''),
     ('done','✓','shipped ','PR ready for human review','7m 48s'),
    ]
    cyc=16; css=[]; body=[]
    y0=104; dy=33
    for i,(kind,icon,label,text,right) in enumerate(lines):
        start = 4 + i*9  # percent
        css.append(f'@keyframes l{i}{{0%,{start}%{{opacity:0;transform:translateX(-6px)}}{start+3}%,93%{{opacity:1;transform:none}}100%{{opacity:0}}}}.l{i}{{animation:l{i} {cyc}s ease-out infinite}}')
        y=y0+i*dy
        if kind=='prompt':
            body.append(f'<g class="l{i}"><text x="40" y="{y}" class="mono t1"><tspan fill="{t["a3"]}">{icon}</tspan> <tspan fill="{t["a2"]}" font-weight="700">{label}</tspan> <tspan fill="{t["fg"]}">{e(text)}</tspan></text></g>')
        else:
            col = t['ok'] if kind=='done' else t['a1']
            spin = '' if kind=='done' else ''
            r = f'<text x="960" y="{y}" text-anchor="end" class="mono t2" fill="{t["ok"] if kind=="done" else t["mut"]}">{e(right)}</text>' if right else ''
            if label.strip()=='edit':
                r = f'<text x="960" y="{y}" text-anchor="end" class="mono t2"><tspan fill="{t["ok"]}">+128</tspan> <tspan fill="{t["a3"]}">−17</tspan></text>'
            body.append(f'<g class="l{i}"><text x="62" y="{y}" class="mono t2" fill="{col}" font-weight="700">{icon}</text><text x="88" y="{y}" class="mono t2" fill="{t["fg"] if kind=="done" else t["mut"]}" font-weight="{700 if kind=="done" else 500}">{label.strip()}</text><text x="190" y="{y}" class="mono t2" fill="{t["fg"]}">{e(text).replace("  ", " · ")}</text>{r}</g>')
    # progress bar
    css.append(f'@keyframes bar{{0%,4%{{width:0}}62%,93%{{width:920px}}100%{{width:920px;opacity:0}}}}.bar{{animation:bar {cyc}s ease-in-out infinite}}')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Agent session: context, plan, edit, test, review, shipped for human review.">
{defs(t)}<style>{BASECSS(t)}
.t1{{font-size:16px}}.t2{{font-size:15px}}
.tt{{font-size:13px;fill:{t['mut']}}}
{''.join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.bar{{width:920px}}}}</style>
<rect width="{W}" height="{H}" rx="16" fill="url(#bg)" stroke="{t['cardb']}"/>
<circle cx="860" cy="300" r="220" fill="url(#glow2)"/>
<path d="M16 0h968a16 16 0 0 1 16 16v28H0V16A16 16 0 0 1 16 0z" fill="{t['pill']}"/>
<line x1="0" y1="44" x2="{W}" y2="44" stroke="{t['cardb']}"/>
<circle cx="26" cy="22" r="6" fill="#ff5f57"/><circle cx="46" cy="22" r="6" fill="#febc2e"/><circle cx="66" cy="22" r="6" fill="#28c840"/>
<text x="500" y="27" text-anchor="middle" class="sans tt">agent session — ~/side-project</text>
<rect x="40" y="62" width="920" height="3" rx="1.5" fill="{t['pill']}"/>
<rect class="bar" x="40" y="62" width="920" height="3" rx="1.5" fill="url(#gs)"/>
{chr(10).join(body)}
</svg>'''

# ---------- work cards ----------
def lock(x,y,c):
    return f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><rect x="0" y="8" width="16" height="12" rx="3" fill="{c}" fill-opacity=".15"/><path d="M3.5 8V5.5a4.5 4.5 0 0 1 9 0V8"/></g>'
def work(t):
    W,H=1000,420
    cards=[
     ('Agentic document extraction','Agents that read engineering drawings (CAD & PDF)','and turn them into structured, verifiable data.',['Python','LLM tool loops','evals'], t['a1']),
     ('Graph exploration platform','Config-driven platform to explore, visualize and','analyse large infrastructure networks.',['TypeScript','React','graph DB'], t['a2']),
     ('Network intelligence','LLM-assisted analysis on network topologies —','ask a question, get paths, impact and answers.',['LLMs','graph algorithms','APIs'], t['a3']),
     ('Agentic dev workflows','Skills, subagents and guardrails that let a team','ship with coding agents — safely and repeatably.',['Claude Code','Codex','MCP'], t['ok']),
    ]
    s=[]
    for k,(title,l1,l2,tags,acc) in enumerate(cards):
        cx = 0 if k%2==0 else 510; cy = 0 if k<2 else 215
        g=[f'<g transform="translate({cx},{cy})"><g class="card in" style="animation-delay:{.15+k*.15:.2f}s">',
           f'<rect x=".5" y=".5" width="489" height="204" rx="14" fill="{t["card"]}" stroke="{t["cardb"]}"/>',
           f'<rect x="20" y="0" width="450" height="3" rx="1.5" fill="{acc}"/>',
           lock(24,26,acc),
           f'<text x="52" y="44" class="sans ti">{e(title)}</text>',
           f'<text x="24" y="86" class="sans d">{e(l1)}</text>',
           f'<text x="24" y="110" class="sans d">{e(l2)}</text>']
        px=24
        for tg in tags:
            w=len(tg)*7.6+24
            g.append(f'<rect x="{px}" y="150" width="{w:.0f}" height="28" rx="14" fill="{t["pill"]}" stroke="{t["cardb"]}"/><text x="{px+w/2:.0f}" y="168.5" text-anchor="middle" class="mono tg">{e(tg)}</text>')
            px+=w+8
        g.append(f'<text x="466" y="44" text-anchor="end" class="mono pv">private</text></g></g>')
        s.append(''.join(g))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Professional projects (private): agentic document extraction, graph exploration platform, network intelligence, agentic dev workflows.">
{defs(t)}<style>{BASECSS(t)}
.ti{{font-size:20px;font-weight:700;fill:{t['fg']};letter-spacing:-.3px}}
.d{{font-size:15.5px;fill:{t['mut']}}}
.tg{{font-size:12.5px;fill:{t['fg']}}}
.pv{{font-size:12px;fill:{t['mut']}}}
{RM}</style>
{''.join(s)}
</svg>'''

# ---------- avatar ----------
def avatar():
    t=T['dark']; S=512
    # K as a graph: spine + two arms
    pts={'a':(180,110),'b':(180,256),'c':(180,402),'d':(350,110),'e':(265,183),'f':(265,329),'g':(350,402)}
    ed=[('a','b'),('b','c'),('b','e'),('e','d'),('b','f'),('f','g')]
    cols={'a':t['a1'],'b':t['a2'],'c':t['a1'],'d':t['a3'],'e':t['a2'],'f':t['a2'],'g':t['a3']}
    random.seed(3); bg=[]
    for _ in range(22):
        x=random.uniform(20,492); y=random.uniform(20,492)
        if 140<x<390 and 80<y<432: continue
        bg.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1.5,3.5):.1f}" fill="{random.choice([t["a1"],t["a2"],t["a3"]])}" opacity=".45"/>')
    lines=''.join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="url(#ga)" stroke-width="22" stroke-linecap="round"/>' for a,b in ed)
    nodes=''.join(f'<circle cx="{x}" cy="{y}" r="24" fill="{t["bg1"]}" stroke="{cols[k]}" stroke-width="9"/>' for k,(x,y) in pts.items())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">
{defs(t)}<defs><linearGradient id="ga" gradientUnits="userSpaceOnUse" x1="150" y1="110" x2="380" y2="402"><stop offset="0" stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient></defs><rect width="{S}" height="{S}" fill="url(#bg)"/><circle cx="256" cy="256" r="260" fill="url(#glow)"/><circle cx="380" cy="120" r="200" fill="url(#glow2)"/>
{''.join(bg)}{lines}{nodes}</svg>'''


# ---------- orchestrator board ----------
def board(t):
    W,H=1000,392
    rows=[
     ('run','map-perf','own worktree · checking it in the real browser','running'),
     ('run','extraction-eval','overnight loop · checkpoint 3 of 5','running'),
     ('ask','storage-design','agent is grilling me · 3 open questions','needs me'),
     ('ok?','review-deck','built with my slides skill · waiting for my go','waiting'),
     ('done','fix-flaky-test','MR merged · worktree cleaned up','archived'),
     ('done','vpn-reconnect','skill run · 14 s','done'),
    ]
    cyc=14; css=[]; body=[]; y0=118; dy=38
    for i,(st,name,desc,badge) in enumerate(rows):
        y=y0+i*dy; start=3+i*7
        css.append(f'@keyframes r{i}{{0%,{start}%{{opacity:0;transform:translateX(-6px)}}{start+3}%,95%{{opacity:1;transform:none}}100%{{opacity:0}}}}.r{i}{{animation:r{i} {cyc}s ease-out infinite}}')
        if st=='run':
            ic=f'<circle cx="52" cy="{y-5}" r="5" fill="{t["a2"]}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" repeatCount="indefinite"/></circle>'
            bc=t['a2']
        elif st=='ask':
            ic=f'<circle cx="52" cy="{y-5}" r="5" fill="none" stroke="{t["a3"]}" stroke-width="2"/><circle cx="52" cy="{y-5}" r="2" fill="{t["a3"]}"/>'; bc=t['a3']
        elif st=='ok?':
            ic=f'<circle cx="52" cy="{y-5}" r="5" fill="none" stroke="{t["a1"]}" stroke-width="2"/>'; bc=t['a1']
        else:
            ic=f'<path d="M47 {y-5}l3.5 3.5 6.5-7" fill="none" stroke="{t["ok"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'; bc=t['ok']
        bw=len(badge)*8+22
        body.append(f'<g class="r{i}">{ic}<text x="72" y="{y}" class="mono nm">{e(name)}</text><text x="252" y="{y}" class="mono ds">{e(desc)}</text>'
                    f'<rect x="{960-bw}" y="{y-19}" width="{bw}" height="24" rx="12" fill="{bc}" fill-opacity=".14" stroke="{bc}" stroke-opacity=".5"/><text x="{960-bw/2:.0f}" y="{y-2.5}" text-anchor="middle" class="mono bd" fill="{bc}">{e(badge)}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Orchestrator view: six agent sessions in parallel. Two running, one asking me questions, one waiting for my approval, two done and archived.">
{defs(t)}<style>{BASECSS(t)}
.nm{{font-size:15px;font-weight:700;fill:{t['fg']}}}.ds{{font-size:14px;fill:{t['mut']}}}.bd{{font-size:12.5px;font-weight:600}}
.tt{{font-size:13px;fill:{t['mut']}}}.pr{{font-size:15px;fill:{t['fg']}}}.ft{{font-size:13px;fill:{t['mut']}}}
{''.join(css)}{RM}</style>
<rect width="{W}" height="{H}" rx="16" fill="url(#bg)" stroke="{t['cardb']}"/>
<circle cx="880" cy="330" r="220" fill="url(#glow2)"/>
<path d="M16 0h968a16 16 0 0 1 16 16v28H0V16A16 16 0 0 1 16 0z" fill="{t['pill']}"/>
<line x1="0" y1="44" x2="{W}" y2="44" stroke="{t['cardb']}"/>
<circle cx="26" cy="22" r="6" fill="#ff5f57"/><circle cx="46" cy="22" r="6" fill="#febc2e"/><circle cx="66" cy="22" r="6" fill="#28c840"/>
<text x="500" y="27" text-anchor="middle" class="sans tt">orchestrator · 6 sessions in flight</text>
<text x="40" y="80" class="mono pr"><tspan fill="{t['a3']}">❯</tspan> <tspan fill="{t['a2']}" font-weight="700">me</tspan> "make the map view faster, check it in the real app, and ping me if you need a decision"</text>
{chr(10).join(body)}
<line x1="40" y1="{y0+6*dy-14}" x2="960" y2="{y0+6*dy-14}" stroke="{t['cardb']}"/>
<text x="40" y="{y0+6*dy+12}" class="sans ft">reversible steps run on their own · merges, paid runs &amp; anything outward-facing wait for my OK</text>
</svg>"""

# ---------- KPIs ----------
def kpis(t):
    W,H=1000,392
    tiles=[('7,142','commits','4,118 day job · 3,024 side projects'),
           ('915','MRs &amp; PRs merged','516 at work · 399 on GitHub'),
           ('1,500+','agent sessions','Claude Code &amp; Codex'),
           ('2.9 h','median MR','from opened to merged')]
    s=[]
    for k,(big,lab,sub) in enumerate(tiles):
        x=k*250
        s.append(f'<g transform="translate({x},0)"><g class="in" style="animation-delay:{.1+k*.12:.2f}s"><rect x=".5" y=".5" width="{239}" height="128" rx="14" fill="{t["card"]}" stroke="{t["cardb"]}"/>'
                 f'<text x="20" y="62" class="sans big">{big}</text><text x="20" y="90" class="sans lab">{lab}</text><text x="20" y="112" class="sans sub">{sub}</text></g></g>')
    months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    vals=[7,9,4,7,19,46,16,3,79,118,145,63]
    cx0,cy0,cw,ch=40,190,920,170   # plot area: top=cy0, baseline=cy0+ch
    base=cy0+ch; vmax=150; bw=cw/12
    grid=''.join(f'<line x1="{cx0}" y1="{base-v/vmax*ch:.1f}" x2="{cx0+cw}" y2="{base-v/vmax*ch:.1f}" class="gr"/><text x="{cx0-8}" y="{base-v/vmax*ch+4:.1f}" text-anchor="end" class="ax">{v}</text>' for v in (50,100,150))
    bars=[]
    for i,(m,v) in enumerate(zip(months,vals)):
        h=v/vmax*ch; x=cx0+i*bw+bw*0.22; w=bw*0.56; y=base-h; r=min(4,h)
        bars.append(f'<path class="bar" style="animation-delay:{.3+i*.06:.2f}s" d="M{x:.1f} {base}V{y+r:.1f}a{r} {r} 0 0 1 {r} {-r}h{w-2*r:.1f}a{r} {r} 0 0 1 {r} {r}V{base}Z" fill="{t["a1"]}"/>'
                    f'<text x="{x+w/2:.1f}" y="{base+20}" text-anchor="middle" class="ax">{m}</text>')
    # direct labels only on Jan and peak
    xj=cx0+bw*0.5; xn=cx0+10*bw+bw*0.5
    ann=(f'<text x="{xj:.1f}" y="{base-7/vmax*ch-8:.1f}" text-anchor="middle" class="val">7</text>'
         f'<text x="{xn:.1f}" y="{base-145/vmax*ch-8:.1f}" text-anchor="middle" class="val">145</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="2026 in numbers: 7,142 commits, 915 merged MRs and PRs, over 1,500 agent sessions, 2.9 hours median MR time. Merged MRs at work per month grew from 7 in January to 145 in November.">
{defs(t)}<style>{BASECSS(t)}
.big{{font-size:38px;font-weight:800;letter-spacing:-1px;fill:{t['fg']}}}
.lab{{font-size:15px;font-weight:600;fill:{t['fg']}}}.sub{{font-size:12.5px;fill:{t['mut']}}}
.ttl{{font-size:15px;font-weight:700;fill:{t['fg']}}}.ttl2{{font-size:13px;fill:{t['mut']}}}
.gr{{stroke:{t['edge']};stroke-width:1;stroke-dasharray:2 4}}.ax{{font-size:12px;fill:{t['mut']};font-family:{SANS}}}
.val{{font-size:13px;font-weight:700;fill:{t['fg']};font-family:{SANS}}}
.bar{{transform-box:fill-box;transform-origin:bottom;animation:grow .8s cubic-bezier(.2,.8,.2,1) both}}
@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
{RM}</style>
{''.join(s)}
<text x="0" y="170" class="sans ttl">Merged MRs per month at work</text><text x="236" y="170" class="sans ttl2">· 20× from January to November, since agents took over the typing</text>
<line x1="{cx0}" y1="{base}" x2="{cx0+cw}" y2="{base}" stroke="{t['cardb']}"/>
{grid}{''.join(bars)}{ann}
</svg>"""

for name,t in T.items():
    open(f'{out}/assets/header-{name}.svg','w').write(header(t))
    open(f'{out}/assets/agent-{name}.svg','w').write(board(t))
    open(f'{out}/assets/work-{name}.svg','w').write(work(t))
    open(f'{out}/assets/kpis-{name}.svg','w').write(kpis(t))
print('ok')
