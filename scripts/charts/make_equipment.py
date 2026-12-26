"""Charts for the CT and MRI essay and the robotic surgery essay, in the same style as make.py.
Run this, then shoot.py. Tables can be taller than 600 px: shoot.py reads the height from the page."""
import make
from make import page as _page, D, DK, LT, INK, BODY, MUTED, LINE, TINT
MID='#8E6FA3'; SOFT='#E2DAE8'
def page(name,*a,h=600,**k):
    _page(name,*a,**k)
    if k['legend'][0][0] is None or len(k['legend'])>3: h+=20
    f=D/f'{name}.html'; f.write_text(f.read_text().replace('height:600px',f'height:{h}px'))
def bars(rows,mx,labw=190,val=70,h=34,gap=14,big=22):
    return ''.join(f'<div style="display:flex;align-items:center;margin:{gap}px 0"><div class="lab" style="width:{labw}px;line-height:1.25">{l}{f"<div style=font-size:15px;font-weight:400;color:{MUTED}>{s}</div>" if s else ""}</div><div style="flex:1;display:flex;align-items:center;gap:12px;margin-right:{val}px"><div style="width:{v/mx*100}%;height:{h}px;background:{c};border-radius:3px;flex:none"></div><div style="font-size:{big}px;font-weight:600;white-space:nowrap">{t}</div></div></div>' for l,s,v,t,c in rows)
def table(cols,head,rows,fs=17,pad=9,center=()):
    g=f'display:grid;grid-template-columns:{cols};column-gap:18px;align-items:center'
    return f'<div style="{g};font-size:15px;color:{MUTED};padding-bottom:7px;line-height:1.25">'+''.join(f'<div>{x}</div>' for x in head)+'</div>'+''.join(f'<div style="{g};border-top:1px solid {LINE};padding:{pad}px 0;font-size:{fs}px;line-height:1.3">'+''.join(f'<div class="{"lab" if i==0 else ""}">{x}</div>' for i,x in enumerate(r))+'</div>' for r in rows)
sub=lambda a,b:f'{a}<div style="font-size:14.5px;font-weight:400;color:{MUTED}">{b}</div>'

# ---- CT and MRI ----
page('mri-total-cost-of-ownership-10-years-india','Ten-year cost of a 1.5 Tesla MRI','Fixed costs, ₹ crore, busy machine',
 bars([('Staff','',7.2,'7.2',LT),('Machine','',7.0,'7.0',DK),('Maintenance','',4.2,'4.2',LT),('Power','',2.5,'2.5',LT),('Room','',1.2,'1.2',LT)],7.2,150,80,30,11)+f'<div style="display:flex;justify-content:space-between;align-items:center;border-top:2px solid {INK};padding-top:8px;margin-top:8px"><span class="lab">Total</span><span style="font-size:24px;font-weight:700">About 22</span></div>',
 legend=[(DK,'Machine price'),(LT,'Other fixed costs')],note='Illustrative example',h=640)
def pay(l,a,at,b,bt):
    r=lambda v,t,c:f'<div style="display:flex;align-items:center;gap:12px;margin:4px 0"><div style="width:{v/10.8*78}%;height:26px;background:{c};border-radius:3px"></div><div style="font-size:19px;font-weight:600;white-space:nowrap">{t}</div></div>'
    return f'<div style="display:flex;align-items:center;border-top:1px solid {LINE};padding:11px 0"><div class="lab" style="width:170px">{l}</div><div style="flex:1">{r(a,at,LT)}{r(b,bt,DK)}</div></div>'
def split(l,a,b):
    u=100/37
    return f'<div style="margin:12px 0"><div style="display:flex;justify-content:space-between;margin-bottom:6px"><span class="lab">{l}</span><span style="font-size:17px;color:{BODY}">{a+b} minutes per patient</span></div><div style="display:flex;gap:4px"><div style="width:{a*u}%;height:52px;background:{DK};color:#fff;border-radius:4px;font-size:22px;font-weight:600;line-height:52px;text-align:center">{a}</div><div style="width:{b*u}%;height:52px;background:{LT};border-radius:4px;font-size:22px;font-weight:600;line-height:52px;text-align:center">{b}</div></div></div>'
page('ct-mri-scan-time-vs-changeover-time','Where machine time goes','Minutes per patient, routine scan',split('CT',8,5)+split('MRI',30,5),legend=[(DK,'Scan'),(LT,'Changeover')],note='Illustrative example')
page('mri-scans-per-machine-per-day-india','MRI scans on one machine','Average per day, India',
 bars([('Teaching hospital','Sikkim',5,'5',LT),('Delhi average','All centres, 2013',17,'17',LT),('AIIMS Delhi','Open 24 hours',30,'30',DK)],30,200,60,44,20,26),
 legend=[(DK,'Open 24 hours'),(LT,'Other published figures')],note='Published figures, rounded')


dot=lambda c,x:f'<span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{c};margin-right:9px"></span>{x}'
page('1-5t-vs-3t-mri-by-patient','1.5 Tesla or 3 Tesla MRI','What each one suits',
 table('270px 1fr 1fr',['Patients','1.5 Tesla','3 Tesla'],[(n,dot(DK if x=='Strong fit' else LT,x),dot(DK if y=='Strong fit' else LT,y)) for n,x,y in [('Epilepsy, brain tumours','Suitable','Strong fit'),('Prostate, small joints','Suitable','Strong fit'),('Routine spine and joints','Strong fit','Strong fit'),('Heart','Strong fit','Suitable'),('Patients with implants','Strong fit','Suits fewer devices')]],19,13),legend=[(DK,'Strong fit'),(LT,'Suitable')],note='A general guide, varies by patient',h=620)
page('ct-slices-by-clinical-work','CT scanners and the work they suit','By number of slices',
 table('200px 1fr 210px',['CT','Suits','Heart scans'],[(n,w,dot(c,x)) for n,w,x,c in [('32-slice','Brain, chest, abdomen, basic trauma','Not suitable',SOFT),('64-slice','Blood vessels, general hospital work','Slow heart rate',LT),('128-slice','Busy hospital, trauma, stroke','Slow heart rate',LT),('256-slice or dual source','Large heart, stroke and trauma load','Most heart rates',DK)]],18,14),legend=[(DK,'Most heart rates'),(LT,'Slow heart rate only'),(SOFT,'Not for heart')],note='A general guide, varies by model',h=620)
yr=lambda y,s:f'<b style="font-weight:600;font-size:20px">{y}</b><div style="font-size:15px;color:{MUTED}">{s} scans a day</div>'
page('ct-mri-payback-by-machine-india','How long each machine takes to pay back','Example for a private hospital in India',
 table('220px 130px 1fr 1fr',['Machine','Investment, ₹ crore',dot(LT,'Steady, 12 hours'),dot(DK,'Busy, 24 hours')],[('CT, 32-slice','3.1',yr('3.5 years',25),yr('2 years',40)),('CT, 128-slice','6.3',yr('3.5 years',35),yr('2 years',55)),('CT, 256-slice or dual source','12.0',yr('4 years',45),yr('2.5 years',65)),('MRI, 1.5 Tesla','8.2',yr('5.5 years',18),yr('3 years',30)),('MRI, 3 Tesla','16.8',yr('Over 10 years',18),yr('6 years',30))],19,8),legend=[(LT,'Steady, open 12 hours'),(DK,'Busy, open 24 hours')],note='Machine and room, before interest and tax',h=690)
page('faster-cardiac-ct-extra-cost-payback','Earning back ₹3 crore extra on a CT','By number of extra heart scans a day',
 bars([('5 more a day','',50,'50 months',DK),('10 more a day','',22,'22 months',DK),('20 more a day','',10.5,'10 months',DK)],50,170,130,44,22,24),legend=[(DK,'Months to earn back the extra cost')],note='Example: ₹8,000 per heart scan, 25 days a month')
page('ct-mri-utilisation-calculation-example','How to calculate utilisation','One machine, open 12 hours a day',
 table('1fr 150px 150px',['Step',dot(DK,'CT'),dot(LT,'MRI')],[('Scans per day','42','16'),('Minutes per patient','× 13','× 35'),('Hours used','9.1','9.3'),('Hours open','÷ 12','÷ 12'),('<b style="font-weight:700">Utilisation</b>','<b style="font-size:24px">76%</b>','<b style="font-size:24px">78%</b>')],20,11),legend=[(DK,'CT'),(LT,'MRI')],note='Illustrative example, no downtime',h=620)
def two(t,a,b):return f'<div style="border-top:1px solid {LINE};padding:12px 0"><div class="lab" style="margin-bottom:4px">{t}</div>'+bars([('CT','',a,f'+{a}%',DK),('MRI','',b,f'+{b}%',LT)],21,60,80,30,7,21)+'</div>'
page('ct-mri-improve-changeover-or-scan-time','What improves output the most','Extra scans from one change',two('Changeover is 2 minutes shorter',18,6)+two('Each scan is 20% faster',14,21),legend=[(DK,'CT'),(LT,'MRI')],note='Based on the example above')
page('ct-mri-monthly-review-levels','Four numbers for the monthly review','Suggested starting levels',
 table('1fr 190px 190px',['Number',dot(DK,'CT'),dot(LT,'MRI')],[('Utilisation','70–80%','75–85%'),('Changeover time','Under 5 minutes','Under 5 minutes'),('Days to get a scan, outpatient','Same day','1–2 days'),('Time to report, outpatient','24 hours','24 hours')],19,15),legend=[(DK,'CT'),(LT,'MRI')],note='My suggestion. Adjust to your own patients')

# ---- Robotic surgery ----
seg=[('da Vinci','Soft tissue',275,'275',DK),('SSi Mantra','Soft tissue',225,'225',MID),('Meril: MISSO, CUVIS','Joint replacement',240,'About 240',LT),('Other joint robots','CORI, VELYS, Mako, ROSA',175,'About 175',SOFT)]
page('surgical-robots-in-india-total','More than 900 surgical robots in India','Installed robots, main brands',
 '<div style="display:flex;gap:4px;margin-bottom:16px">'+''.join(f'<div style="flex:{s[2]};height:52px;background:{s[4]};border-radius:4px"></div>' for s in seg)+'</div>'+''.join(f'<div style="display:flex;align-items:center;gap:12px;border-top:1px solid {LINE};padding:9px 0"><i style="width:16px;height:16px;border-radius:3px;background:{s[4]}"></i><span class="lab">{s[0]}</span><span style="font-size:17px;color:{MUTED};flex:1">{s[1]}</span><span style="font-size:22px;font-weight:600">{s[3]}</span></div>' for s in seg),
 legend=[(s[4],s[0]) for s in seg],note='Latest public figures, 2024 to 2026')
hd=lambda a,b='':f'<div style="display:flex;justify-content:space-between;font-size:16px;font-weight:700;color:{DK};padding:16px 0 6px"><span>{a}</span><span style="font-weight:400;color:{MUTED}">{b}</span></div>'
ln=lambda a,b,c='':f'<div style="display:grid;grid-template-columns:230px 1fr 90px;border-top:1px solid {LINE};padding:7px 0;align-items:center"><span class="lab">{a}</span><span style="font-size:17px;color:{BODY}">{b}</span><span style="text-align:right;font-size:18px;font-weight:600">{c}</span></div>'
pr=lambda rows:''.join(f'<div style="display:grid;grid-template-columns:1fr 1fr;border-top:1px solid {LINE};padding:7px 0;font-size:17px;color:{BODY}">'+''.join(f'<span><b style="color:{INK};font-weight:600">{a}</b> {b}</span>' for a,b in r)+'</div>' for r in rows)
R=[sub('da Vinci Si','3rd generation'),sub('da Vinci X, Xi','4th generation'),sub('da Vinci 5','5th generation'),sub('SSi Mantra 3','SS Innovations'),sub('Mizzo Endo 4000','Meril')]
page('da-vinci-5-xi-si-ssi-mantra-mizzo-features-compared','Five soft tissue robots: features','What the surgeon and team will notice',
 table('170px 130px 90px 1fr 130px',['Robot','Arms','Console','Sense of touch','Table moves with robot'],[(R[0],'4 on one cart','Closed','No','No'),(R[1],'4 on one cart','Closed','No','Xi only'),(R[2],'4 on one cart','Closed','Yes','Yes'),(R[3],'3 to 5, separate','Open','Not reported','Not reported'),(R[4],'4 on one cart','Open','Not reported','Not reported')]),legend=[(None,'Not reported: no reliable public information found')],note='Company and published information',h=620)
page('da-vinci-5-xi-si-ssi-mantra-mizzo-price-india','Five soft tissue robots: market and price','Position in India, December 2026',
 table('165px 120px 1fr 110px 100px',['Robot','Remote surgery','Stage in India','US and Europe','Price, ₹ crore'],[(R[0],'Not offered','Older, not sold new','Approved','Used only'),(R[1],'Not offered','Most widely used','Approved','13–18'),(R[2],'Not offered','New, launched Sep 2026','Approved','20–30'),(R[3],'Approved in India','Over 200 installed','Under review','4–6'),(R[4],'Built for it','New, launched 2025','Not reported','Not published')]),legend=[(None,'Approved: has US and European approval')],note='Indicative. da Vinci 5 is an estimate',h=640)
gr=lambda a,b:f'<div style="flex:1;background:{TINT};border-radius:6px;padding:12px 18px;display:flex;align-items:center;gap:14px"><span style="font-size:30px;font-weight:600">{a}</span><span style="font-size:16px;color:{BODY}">{b}</span></div>'
page('surgical-robots-india-vs-us-europe','India compared with the US and Europe','Da Vinci robots installed',
 bars([('US','',6807,'6,807',LT),('Europe','',2168,'2,168',LT),('India','',275,'275',DK)],6807,110,95,40,12,24)+f'<div style="display:flex;gap:14px;margin-top:16px">{gr("42%","growth in surgeries, India")}{gr("14%","growth in surgeries, world")}</div>',
 legend=[(DK,'India'),(LT,'US and Europe')],note='2026. Europe: end of 2025')
page('robotic-surgery-benefits-vs-open-laparoscopic','What changes for the patient','Robotic surgery compared with two alternatives',
 table('200px 1fr 1fr',['','Compared with open surgery','Compared with keyhole surgery'],[('Blood loss','About 290 ml less','Similar'),('Hospital stay','About 2 days less','Half a day less'),('Complications','Clearly fewer','Slightly fewer'),('Wound infection','3.3% vs 6.7%','3.3% vs 3.6%'),('Operating time','40 min longer','18 min longer')],19,12),legend=[(None,'Each figure: robotic surgery against the method at the top')],note='Cancer surgery studies. Infection: bowel')
def rng(rows,mx,labw=190):
    return ''.join(f'<div style="display:flex;align-items:center;border-top:1px solid {LINE};padding:15px 0"><div class="lab" style="width:{labw}px;line-height:1.25">{l}<div style="font-size:15px;font-weight:400;color:{MUTED}">{s}</div></div><div style="flex:1;position:relative;height:44px;margin-right:110px"><div style="position:absolute;left:0;width:{b/mx*100}%;height:44px;background:{LT};border-radius:4px"></div><div style="position:absolute;left:0;width:{a/mx*100}%;height:44px;background:{DK};border-radius:4px"></div><div style="position:absolute;left:calc({b/mx*100}% + 14px);line-height:44px;font-size:23px;font-weight:600;white-space:nowrap">{t}</div></div></div>' for l,s,a,b,t in rows)
low=[(DK,'Lowest price'),(LT,'Up to the highest price')]
page('joint-replacement-robots-compared-mako-rosa-cori-misso','Joint replacement robots compared','What differs from one robot to another',
 table('140px 130px 1fr 130px',['Robot','Scan before surgery','Who cuts the bone','US and Europe'],[('MISSO','CT','Robot, with the surgeon in charge','Pending'),('CUVIS-joint','CT','Robot, with the surgeon in charge','Approved'),('Mako','CT','Surgeon, robot arm sets the limits','Approved'),('ROSA Knee','X-ray or none','Surgeon, robot holds the guide','Approved'),('CORI','None','Surgeon, handheld robotic tool','Approved'),('VELYS','None','Surgeon, robot holds the saw level','Approved')],17,11),legend=[(None,'Approved: has US and European approval')],note='All six are sold in India. December 2026')
page('surgical-robot-lease-vs-buy','Leasing or buying a surgical robot','What each model suits','<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">'+make.card('Opex','Lease','Pay as you use',['New programme','Fixed rent or fee per surgery','No large upfront payment','Easier to upgrade'])+make.card('Capex','Buy','Pay upfront',['Established programme','Full price upfront','Lower cost at high volume','EPCG on imported robots'],LT)+'</div>',legend=[(DK,'Lease'),(LT,'Buy')],note='Simplified view')
page('surgical-robot-price-india','What a surgical robot costs','Approximate price in India, ₹ crore',rng([('da Vinci 5','Soft tissue, estimate',20,30,'20–30'),('da Vinci X, Xi','Soft tissue',13,18,'13–18'),('SSi Mantra','Soft tissue, made in India',4,6,'4–6'),('Imported joint robots','Hard tissue',4,8,'4–8'),('MISSO','Hard tissue, made in India',2,2,'About 2')],30,220),legend=low,note='Indicative, varies by model',h=700)
