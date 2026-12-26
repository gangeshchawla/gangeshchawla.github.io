"""Essay charts in the site style (two indigos, Mukta). Writes HTML to scripts/charts/html/.
Then run shoot.py to render 1600x1200 webp files into assets/essays/. See DESIGN.md."""
import pathlib
D=pathlib.Path(__file__).resolve().parent / 'html'
D.mkdir(exist_ok=True)
DK,LT,INK,BODY,MUTED,LINE,TINT,OUT,PINK='#3B1F4A','#C8B5D4','#1D1623','#4E4654','#6A6270','#E3E0E6','#F3F2F4','#E2DAE8','#D6336C'
CSS=f'''@font-face{{font-family:M;src:url(../../../assets/fonts/mukta-400.woff2);font-weight:400}}@font-face{{font-family:M;src:url(../../../assets/fonts/mukta-500.woff2);font-weight:500}}
@font-face{{font-family:M;src:url(../../../assets/fonts/mukta-600.woff2);font-weight:600}}@font-face{{font-family:M;src:url(../../../assets/fonts/mukta-700.woff2);font-weight:700}}
*{{box-sizing:border-box;margin:0}}html,body{{width:800px;height:600px;background:#fff}}
body{{font-family:M,sans-serif;color:{INK};display:flex;flex-direction:column}}
.hd{{background:{DK};color:#fff;padding:28px 40px 22px}}.hd .sub{{color:#DCD7DE}}
.bd{{flex:1;display:flex;flex-direction:column;padding:2px 40px 0}}
h1{{font-size:32px;font-weight:600;letter-spacing:-.01em;line-height:1.15}}
.sub{{font-size:18px;color:{BODY};margin-top:4px}}
.main{{flex:1;display:flex;flex-direction:column;justify-content:center;padding:14px 0}}
.foot{{border-top:1px solid {LINE};display:flex;justify-content:space-between;font-size:14.5px;color:{MUTED};padding:14px 0 22px}}
.legend{{display:flex;gap:4px 26px;font-size:21px;line-height:1.3;font-weight:500;color:{INK};margin-top:14px;flex-wrap:wrap}}.legend em{{font-style:normal;font-weight:400;color:{BODY}}}
.legend span{{display:inline-flex;align-items:center;gap:8px}}.legend i{{width:20px;height:20px;flex:none;border-radius:3px;display:inline-block}}
.lab{{font-size:18px;font-weight:600}}.muted{{color:{MUTED}}}'''
def page(name,title,sub,main,legend=None,note='Indicative figures, rounded'):
    if not legend: raise ValueError(f'{name}: every chart and table needs a legend')
    lg='<div class="legend">'+''.join(f'<span><i style="background:{c}"></i>{t}</span>' if c else f'<span><em>{t}</em></span>' for c,t in legend)+'</div>'
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><header class="hd"><h1>{title}</h1><div class="sub">{sub}</div></header><div class="bd">{lg}<div class="main">{main}</div><div class="foot"><span>{note}</span><span>gangeshchawla.com</span></div></div></body></html>'
    (D/f'{name}.html').write_text(html)

# 1 Occupancy
x=lambda v:(v-50)/50*100
page('hospital-bed-occupancy-benchmark-india','Best in class is around 80%','Bed occupancy, with 75–85% as the healthy zone',f'''
<div style="position:relative;height:150px">
 <div style="position:absolute;left:{x(80)}%;transform:translateX(-50%);top:0;text-align:center"><div style="font-size:40px;font-weight:500;line-height:1">~80%</div><div class="lab" style="font-size:16px">Best in class</div></div>
 <div style="position:absolute;top:80px;left:0;right:0;height:38px;display:flex;font-size:17px;color:{BODY}">
  <div style="width:{x(75)}%;background:{OUT};border-radius:4px 0 0 4px;padding:7px 14px">Room to grow</div>
  <div style="width:{x(85)-x(75)}%;background:{DK}"></div>
  <div style="flex:1;background:{OUT};border-radius:0 4px 4px 0;padding:7px 14px">Headroom</div></div>
 <div style="position:absolute;left:{x(80)}%;top:72px;width:3px;height:54px;background:{PINK}"></div>
 <div style="position:absolute;top:126px;left:0;right:0;font-size:15px;color:{MUTED}">
  <span style="position:absolute;left:0">50%</span><span style="position:absolute;left:{x(75)}%;transform:translateX(-50%)">75%</span><span style="position:absolute;left:{x(85)}%;transform:translateX(-50%)">85%</span><span style="position:absolute;right:0">100%</span></div>
</div><div style="font-size:17px;color:{BODY};margin-top:22px">Spare beds help place emergencies in the right ward.</div>''',
 legend=[(DK,'Healthy zone, 75–85%'),(OUT,'Outside the healthy zone')])

# helper range bars
def ranges(rows,lo,hi,ticks,fmt,labw=190):
    sc=lambda v:(v-lo)/(hi-lo)*100
    grid=''.join(f'<div style="position:absolute;left:{sc(t)}%;top:0;bottom:0;width:1px;background:{LINE}"></div><div style="position:absolute;left:{sc(t)}%;bottom:-26px;transform:translateX(-50%);font-size:15px;color:{MUTED}">{fmt(t)}</div>' for t in ticks)
    rh=''.join(f'<div style="position:relative;height:{int(260/len(rows))}px"><div style="position:absolute;left:{sc(a)}%;width:{sc(b)-sc(a)}%;top:50%;transform:translateY(-50%);height:24px;background:{DK};border-radius:3px"></div><div style="position:absolute;left:calc({sc(b)}% + 10px);top:50%;transform:translateY(-50%);font-size:18px;font-weight:600;white-space:nowrap">{l2}</div></div>' for (l,a,b,l2) in rows)
    labs=''.join(f'<div class="lab" style="height:{int(260/len(rows))}px;display:flex;align-items:center">{l}</div>' for (l,a,b,l2) in rows)
    return f'<div style="display:flex;margin-bottom:26px"><div style="width:{labw}px">{labs}</div><div style="flex:1;position:relative;margin-right:105px">{grid}{rh}</div></div>'
page('hospital-arpob-benchmark-metro-tier-2-india','A healthy ARPOB depends on the city','Revenue per occupied bed, per day, for a complex case mix',
 ranges([('Metro, tier 1',65,75,'₹65–75K'),('Tier 2',40,45,'₹40–45K')],30,75,[30,45,60,75],lambda t:f'₹{t}K')+f'<div style="font-size:17px;color:{BODY};margin-top:14px">Transplant and cancer centres can run higher.</div>',
 legend=[(DK,'Typical range')])
page('most-expensive-hospital-machines-price-india','The five most expensive machines','Price of one new high-end unit in India, ₹ crore',
 ranges([('Linear accelerator',20,30,'20–30'),('PET-CT',15,20,'15–20'),('3T MRI',15,20,'15–20'),('Surgical robot',13,18,'13–18'),('Biplane cath lab',9,12,'9–12')],0,40,[0,10,20,30,40],str),
 legend=[(DK,'Price range, ₹ crore')])

# Stay
page('average-length-of-stay-elective-surgery','Most of the work is done in 48 hours','A typical elective surgery stay',f'''
<div style="display:grid;grid-template-columns:1.3fr 1fr 1.7fr;gap:6px">
 {''.join(f'<div><div style="background:{bg};color:{fg};border-radius:4px;padding:6px 14px;font-weight:600;font-size:18px">{c}</div><div style="font-size:22px;font-weight:600;margin-top:10px">{t}</div><div style="font-size:16px;color:{BODY};line-height:1.35;margin-top:2px">{d}</div></div>' for bg,fg,c,t,d in [(DK,'#fff','D–1','Day before','Admission, tests and clearance'),(DK,'#fff','D0','Surgery','The procedure itself'),(LT,INK,'D+1 onwards','Recovery','Medical management, rest and discharge')])}
</div>
<div style="background:{TINT};border-radius:6px;padding:16px 22px;margin-top:24px;display:flex;align-items:center;gap:20px"><div style="font-size:38px;font-weight:500;white-space:nowrap">3–3.5 days</div><div style="font-size:17px;color:{BODY}">Healthy average for a super-specialty hospital</div></div>''',
 legend=[(DK,'First 48 hours'),(LT,'Recovery')])

# Equipment share
page('hospital-building-cost-vs-equipment-cost-india','Equipment is just under a third','Share of total investment, high-end multispecialty hospital',f'''
<div style="display:flex;gap:4px;height:46px"><div style="width:30%;background:{DK};border-radius:4px 0 0 4px"></div><div style="flex:1;background:{LT};border-radius:0 4px 4px 0"></div></div>
<div style="display:grid;grid-template-columns:30% 1fr;gap:4px;margin-top:18px">
 <div style="padding-right:16px"><div style="font-size:52px;font-weight:500;line-height:1">~30%</div><div class="lab" style="margin-top:12px">Medical equipment</div><div style="font-size:16px;color:{BODY}">Scanners, theatres, robots and monitors</div></div>
 <div style="padding-left:24px"><div style="font-size:52px;font-weight:500;line-height:1">~70%</div><div class="lab" style="margin-top:12px">The building</div><div style="font-size:16px;color:{BODY}">Land, construction, engineering services, interiors and IT</div></div>
</div>''', legend=[(DK,'Medical equipment'),(LT,'The building')])

# Waterfall
rows=[('Radiology',24,DK),('Radiation oncology',20,DK),('Operating theatres',18,LT),('Nuclear medicine',11,LT),('Cardiology',9,LT),('OPD and laboratory',7,LT),('ICU and emergency',7,LT),('Beds and furniture',4,LT)]
acc=0; R=''
for l,v,c in rows:
    lab_out = acc+v < 80
    R+=f'<div style="display:flex;align-items:center;height:30px"><div class="lab" style="width:220px;font-size:17px">{l}</div><div style="flex:1;position:relative;height:100%"><div style="position:absolute;left:{acc}%;width:{v}%;top:5px;bottom:5px;background:{c};border-radius:2px"></div><div style="position:absolute;{"left:calc(%s%% + 8px)"%(acc+v) if lab_out else "right:calc(%s%% + 8px)"%(100-acc)};top:4px;font-size:16px;font-weight:600">~{v}%</div></div></div>'
    acc+=v
R+=f'<div style="display:flex;align-items:center;height:34px;margin-top:4px"><div class="lab" style="width:220px;font-size:17px">Total equipment</div><div style="flex:1;position:relative;height:100%"><div style="position:absolute;left:0;right:0;top:5px;bottom:5px;background:{INK};border-radius:2px;color:#fff;font-size:15px;font-weight:600;text-align:right;padding:2px 8px">100%</div></div></div>'
page('hospital-medical-equipment-cost-breakdown','Imaging and radiation lead the budget','Illustrative model from public prices, 500 beds',R,
 legend=[(DK,'Two largest: radiology and radiation oncology'),(LT,'Other departments'),(INK,'Total')])

# Workflow
MID='#8E6FA3'
steps=[('1','Order','Doctor orders in the HIS',DK),('2','Connect','Connector passes it on',MID),('3','Scan','Details appear on the scanner',MID),('4','Store','Images go to the PACS',LT),('5','Allocate','A person or a RIS assigns it',PINK),('6','Report','Filed back in the HIS',DK)]
page('radiology-workflow-his-ris-pacs-steps','How a scan becomes a report','The radiology workflow in six steps','<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px">'+''.join(f'<div style="background:{TINT};border-radius:6px;padding:14px 18px;border-top:8px solid {c}"><div style="font-size:15px;color:{DK};font-weight:700">Step {n}</div><div style="font-size:24px;font-weight:600;margin-top:2px">{t}</div><div style="font-size:16px;color:{BODY};line-height:1.35">{d}</div></div>' for n,t,d,c in steps)+'</div>',note='Simplified view',legend=[(DK,'HIS'),(MID,'Connector and scanner'),(LT,'PACS'),(PINK,'Person or RIS')])
# PACS vs vis
def card(k,t,d,items,c=DK): return f'<div style="background:{TINT};border-radius:6px;padding:16px 22px;border-top:8px solid {c}"><div class="lab" style="font-size:16px;color:{DK}">{k}</div><div style="font-size:30px;font-weight:600;line-height:1.2">{t}</div><div style="font-size:16px;color:{BODY};padding-bottom:10px;border-bottom:1px solid #D9D2DE">{d}</div>'+''.join(f'<div style="font-size:17px;padding:9px 0;border-bottom:1px solid #D9D2DE">{i}</div>' for i in items[:-1])+f'<div style="font-size:17px;padding:9px 0 0">{items[-1]}</div></div>'
page('pacs-vs-advanced-visualisation-storage','PACS and visualisation server','What each system is used for','<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">'+card('PACS','Storage','Storing, viewing, comparing',['Every type of scan','Thicker slices, X-rays','Kept for years'])+card('Visualisation server','Analysis','3D views, measuring, planning',['CT, MRI, PET-CT, mammo','Thin, detailed slices','Kept for months'],LT)+'</div>',note='Simplified view',legend=[(DK,'PACS'),(LT,'Visualisation server')])
# checklist: the count of lines is shown so "eleven" adds up on the chart itself (5 cost types x 2 systems + 1 connector)
tick=f'<span style="display:inline-flex;width:22px;height:22px;border-radius:4px;background:{DK};color:#fff;align-items:center;justify-content:center;font-size:15px;font-weight:700">✓</span>'
G='display:grid;grid-template-columns:1fr 130px 130px 90px;align-items:center'
rows=''.join(f'<div style="{G};height:36px;border-top:1px solid {LINE}"><div class="lab">{r}</div><div style="text-align:center">{tick}</div><div style="text-align:center">{tick}</div><div style="text-align:center;font-size:18px;font-weight:600">2</div></div>' for r in ['Licences','Hardware','Software','Database','Maintenance'])
page('radiology-it-cost-checklist','Eleven lines on the IT budget','5 cost types for each of 2 systems, plus 1 connector',
 f'<div style="{G};font-size:15px;color:{MUTED};padding-bottom:6px"><div></div><div style="text-align:center">Visualisation</div><div style="text-align:center">PACS</div><div style="text-align:center">Lines</div></div>{rows}'
 f'<div style="{G};height:40px;border-top:1px solid {LINE}"><div class="lab">Connector</div><div style="grid-column:2 / span 2;text-align:center;font-size:16px;color:{BODY}">One, between HIS and scanners</div><div style="text-align:center;font-size:18px;font-weight:600">1</div></div>'
 f'<div style="{G};height:44px;border-top:2px solid {INK}"><div class="lab" style="font-weight:700">Total</div><div></div><div style="text-align:right;font-size:15px;color:{BODY};padding-right:8px">10 + 1 =</div><div style="text-align:center;font-size:22px;font-weight:700;color:{DK}">11</div></div>',
 legend=[(DK,'Included in the budget')],note='Simplified view')

# KPI table
kp=[('Occupancy','Daily','75–85%'),('ARPOB','Weekly','₹65–75K metro<br>₹40–45K tier 2'),('Length of stay','Weekly','3–3.5 days'),('OPD per specialist','Daily','30–40 a day<br>4+ days a week')]
page('hospital-kpi-benchmarks-india','Benchmarks for the four numbers','For a multispecialty hospital',f'<div style="display:grid;grid-template-columns:230px 130px 1fr;font-size:15px;color:{MUTED};padding-bottom:6px"><div>Number</div><div>Track it</div><div>Healthy range</div></div>'+''.join(f'<div style="display:grid;grid-template-columns:230px 130px 1fr;align-items:center;min-height:58px;border-top:1px solid {LINE};padding:6px 0"><div class="lab">{a}</div><div style="font-size:16px;color:{BODY}">{b}</div><div style="font-size:20px;font-weight:500;line-height:1.3">{c}</div></div>' for a,b,c in kp),legend=[(None,'Healthy range: a good level for a multispecialty hospital in India')])
