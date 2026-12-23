# Wave 3 specs: (slug,name,category,icon,hue,tagline,fields,engine_js,tests,note)
# field = (key,label,type,default,extra) extra: options list for select, else step
APPS=[]
def A(*a): APPS.append(a)
N=lambda k,l,d,s=1:(k,l,'number',d,s)
T=lambda k,l,d:(k,l,'text',d,'')
S=lambda k,l,d,o:(k,l,'select',d,o)

A('civic-steps','Civic Steps','Society & Rights','§',210,'Turn an administrative procedure into dated, checkable steps with business-day deadlines.',
[N('docsHave','Documents already gathered',3),N('docsNeed','Documents required',5),N('businessDays','Official processing time (business days)',15),N('daysWaited','Days already waited',4),S('channel','Submission channel','online',['online','post','in-person'])],
"""const pct=x.docsNeed?100*x.docsHave/x.docsNeed:100;const post=x.channel==='post'?4:x.channel==='in-person'?0:1;const total=x.businessDays+post;const cal=Math.ceil(total*7/5);return{readinessPct:r1(clamp(pct,0,100)),missingDocs:Math.max(0,x.docsNeed-x.docsHave),estimatedCalendarDays:cal,remainingDays:Math.max(0,cal-x.daysWaited),verdict:pct>=100?'Ready to submit — keep dated proof of submission.':'Gather the missing documents first; incomplete files are the top cause of delay.'}""",
[({'docsHave':5,'docsNeed':5,'businessDays':10,'daysWaited':0,'channel':'online'},'readinessPct',100),({'docsHave':1,'docsNeed':4,'businessDays':5,'daysWaited':20,'channel':'post'},'missingDocs',3)],
'Educational planner only. Verify the current procedure and deadline on the official service-public.fr page for your situation.')

A('aid-navigator','Aid Navigator','Society & Rights','◍',150,'Screen possible social aids with transparent, editable rules — then verify on official simulators.',
[N('household','People in household',3),N('monthlyIncome','Net monthly household income (€)',1600,50),N('rent','Monthly rent (€)',650,10),N('children','Children',1),S('status','Main status','employed',['employed','unemployed','student','retired','disabled'])],
"""const per=x.monthlyIncome/Math.max(1,x.household);const rentBurden=x.monthlyIncome?100*x.rent/x.monthlyIncome:100;let score=0;const hits=[];if(per<900){score+=35;hits.push('low income per person')}if(rentBurden>35){score+=25;hits.push('high rent burden')}if(x.children>0&&per<1200){score+=20;hits.push('family support to check')}if(['unemployed','student','disabled'].includes(x.status)){score+=20;hits.push('status-based aid to check')}return{incomePerPerson:r0(per),rentBurdenPct:r1(rentBurden),screeningScore:clamp(score,0,100),signalsFound:hits.length,verdict:hits.length?'Worth checking officially: '+hits.join(', ')+'.':'No strong signal here — still verify if your situation changed recently.'}""",
[({'household':2,'monthlyIncome':1000,'rent':600,'children':1,'status':'unemployed'},'screeningScore',100),({'household':1,'monthlyIncome':4000,'rent':800,'children':0,'status':'employed'},'signalsFound',0)],
'Screening simulation, not an entitlement decision. Confirm with official simulators (e.g. mesdroitssociaux.gouv.fr) and your local services.')

A('housing-evidence','Housing Evidence','Society & Rights','⌂',25,'Build a dated, exportable evidence dossier for housing problems and follow-ups.',
[N('severity','Severity (1 minor – 5 unsafe)',4),N('daysOpen','Days since first reported',45),N('reminders','Written reminders sent',2),N('photos','Dated photos / proofs',6),S('landlordReply','Landlord reply','none',['none','promised','partial','fixed'])],
"""const reply={none:25,promised:12,partial:6,fixed:-40}[x.landlordReply];const urgency=clamp(x.severity*14+Math.min(30,x.daysOpen/3)+reply,0,100);const dossier=clamp(x.photos*10+x.reminders*15+(x.daysOpen>0?10:0),0,100);return{urgencyScore:r0(urgency),dossierStrengthPct:r0(dossier),escalationDue:x.daysOpen>=30&&x.landlordReply==='none'?1:0,verdict:urgency>70?'Strong case to escalate in writing (registered letter) and seek local advice (ADIL / association).':urgency>40?'Keep dated proof, send a written reminder with a clear deadline.':'Document and monitor; keep every exchange dated.'}""",
[({'severity':5,'daysOpen':90,'reminders':3,'photos':8,'landlordReply':'none'},'urgencyScore',100),({'severity':1,'daysOpen':2,'reminders':0,'photos':0,'landlordReply':'fixed'},'escalationDue',0)],
'Organisation tool, not legal advice. Local ADIL offices and tenant associations give free guidance in France.')

A('energy-label','Energy Label Lab','Environment','A',95,'Decode a home energy rating: class, yearly cost and CO₂ from kWh/m².',
[N('kwhM2','Energy use (kWh/m²/year)',180,5),N('area','Living area (m²)',70,1),N('priceKwh','Energy price (€/kWh)',0.25,0.01),S('heating','Main heating','gas',['gas','electric','oil','heat-pump','wood'])],
"""const cls=x.kwhM2<=70?'A':x.kwhM2<=110?'B':x.kwhM2<=180?'C':x.kwhM2<=250?'D':x.kwhM2<=330?'E':x.kwhM2<=420?'F':'G';const co2f={gas:.227,electric:.052,oil:.324,'heat-pump':.017,wood:.03}[x.heating];const kwh=x.kwhM2*x.area;return{energyClass:cls,annualKwh:r0(kwh),annualCostEur:r0(kwh*x.priceKwh),annualCo2Kg:r0(kwh*co2f),verdict:'Class '+cls+'. '+(x.kwhM2>330?'Very poor rating — renovation and rental-rule checks are urgent.':x.kwhM2>180?'Below-average efficiency; insulation usually pays first.':'Reasonable efficiency; fine-tune heating and ventilation.')}""",
[({'kwhM2':50,'area':100,'priceKwh':0.2,'heating':'electric'},'annualCostEur',1000),({'kwhM2':500,'area':50,'priceKwh':0.3,'heating':'oil'},'energyClass','G')],
'Simplified educational model with stated emission factors; an official DPE diagnostic is the reference document.')

A('retrofit-planner','Retrofit Planner','Environment','⬢',130,'Prioritise home retrofit works by savings, payback and comfort — without sponsored advice.',
[N('budget','Budget (€)',12000,500),N('insulationCost','Insulation cost (€)',6000,100),N('insulationSave','Insulation saving (€/yr)',700,10),N('heatingCost','Heating upgrade cost (€)',9000,100),N('heatingSave','Heating saving (€/yr)',900,10),N('windowsCost','Windows cost (€)',5000,100),N('windowsSave','Windows saving (€/yr)',250,10)],
"""const items=[['Insulation',x.insulationCost,x.insulationSave],['Heating',x.heatingCost,x.heatingSave],['Windows',x.windowsCost,x.windowsSave]].map(i=>({n:i[0],c:i[1],s:i[2],pay:i[2]?i[1]/i[2]:99})).sort((a,b)=>a.pay-b.pay);let spent=0,save=0;const picked=[];for(const i of items){if(spent+i.c<=x.budget){spent+=i.c;save+=i.s;picked.push(i.n)}}return{bestFirstPaybackYears:r1(items[0].pay),planCostEur:spent,planSavingEurYr:save,planPaybackYears:save?r1(spent/save):0,verdict:'Order by payback: '+items.map(i=>i.n+' ('+r1(i.pay)+' yr)').join(' → ')+'. Within budget: '+(picked.join(', ')||'none')+'. Check current aid rules before signing quotes.'}""",
[({'budget':6000,'insulationCost':6000,'insulationSave':600,'heatingCost':9000,'heatingSave':900,'windowsCost':5000,'windowsSave':250},'bestFirstPaybackYears',10),({'budget':20000,'insulationCost':6000,'insulationSave':600,'heatingCost':9000,'heatingSave':900,'windowsCost':5000,'windowsSave':250},'planSavingEurYr',1750)],
'Estimates only; aid schemes change — verify on france-renov.gouv.fr and get several quotes.')

A('carbon-ledger','Carbon Ledger','Environment','◐',160,'A transparent personal carbon ledger with visible factors and reduction scenarios.',
[N('carKm','Car km / year',8000,100),N('carL100','Car consumption (L/100km)',6.5,0.1),N('flightsKm','Flight km / year',2000,100),N('meatMeals','Meat meals / week',5),N('homeKwh','Home energy kWh / year',9000,100)],
"""const car=x.carKm*x.carL100/100*2.31,fly=x.flightsKm*0.255,food=x.meatMeals*52*3.3,home=x.homeKwh*0.12;const total=car+fly+food+home;const cut=car*0.3+fly*0.5+food*0.4+home*0.2;return{carKg:r0(car),flightsKg:r0(fly),foodKg:r0(food),homeKg:r0(home),totalTonnes:r2(total/1000),scenarioSavingKg:r0(cut),verdict:'Biggest lever here: '+[['car',car],['flights',fly],['food',food],['home',home]].sort((a,b)=>b[1]-a[1])[0][0]+'. Scenario cuts about '+r0(100*cut/total)+'%. Factors are shown in the note.'}""",
[({'carKm':10000,'carL100':10,'flightsKm':0,'meatMeals':0,'homeKwh':0},'carKg',2310),({'carKm':0,'carL100':6,'flightsKm':1000,'meatMeals':0,'homeKwh':0},'flightsKg',255)],
'Factors: petrol 2.31 kgCO₂/L, flight 0.255 kg/km, meat meal 3.3 kg, home energy 0.12 kg/kWh (mixed). Educational orders of magnitude, cf. ADEME Base Carbone.')

A('biodiversity-log','Biodiversity Log','Environment','❀',140,'Log species counts and compute diversity (Shannon, richness, evenness) for a place over time.',
[T('counts','Counts per species (comma list)','12,8,5,3,1,1'),N('visits','Observation visits',4),N('areaM2','Area surveyed (m²)',200,10)],
"""const c=String(x.counts).split(',').map(v=>Math.max(0,+v||0)).filter(v=>v>0);const tot=c.reduce((a,b)=>a+b,0);const H=tot?-c.reduce((a,v)=>{const p=v/tot;return a+p*Math.log(p)},0):0;return{speciesRichness:c.length,individuals:tot,shannonIndex:r2(H),evenness:c.length>1?r2(H/Math.log(c.length)):0,densityPer100m2:x.areaM2?r1(100*tot/x.areaM2):0,verdict:H>1.5?'Fairly diverse sample.':H>0.8?'Moderate diversity — more visits and seasons will tell.':'Low diversity in this sample; check habitat variety and sampling effort.'}""",
[({'counts':'10,10','visits':1,'areaM2':100},'shannonIndex',0.69),({'counts':'5','visits':1,'areaM2':50},'speciesRichness',1)],
'Citizen-science helper. Identify species carefully; share via established local schemes if you wish.')

A('river-watch','River Watch','Environment','≈',200,'Score a simple river water sample and track trends — an educational index, not a lab result.',
[N('ph','pH',7.4,0.1),N('turbidity','Turbidity (NTU)',8,1),N('nitrate','Nitrate (mg/L)',12,1),N('oxygen','Dissolved oxygen (mg/L)',8.5,0.1),N('temp','Water temperature (°C)',16,0.5)],
"""let s=100;s-=Math.min(30,Math.abs(x.ph-7.5)*18);s-=Math.min(25,x.turbidity*0.8);s-=Math.min(25,Math.max(0,x.nitrate-10)*0.7);s-=Math.min(25,Math.max(0,8-x.oxygen)*8);s-=Math.min(10,Math.max(0,x.temp-22)*1.5);s=clamp(s,0,100);return{qualityIndex:r0(s),phDeviation:r1(Math.abs(x.ph-7.5)),verdict:s>=75?'Good-looking sample on these five measures.':s>=50?'Mixed signals — repeat sampling and compare upstream/downstream.':'Poor signals — do not drink/swim on this basis; alert local services if pollution is visible.'}""",
[({'ph':7.5,'turbidity':0,'nitrate':5,'oxygen':9,'temp':15},'qualityIndex',100),({'ph':7.5,'turbidity':50,'nitrate':10,'oxygen':8,'temp':15},'qualityIndex',75)],
'Educational index only. Official water quality comes from accredited labs and public agencies.')

A('air-diary','Air Diary','Environment','☁',190,'Convert PM2.5 / PM10 / NO₂ readings into an AQI-style band and a personal exposure diary.',
[N('pm25','PM2.5 (µg/m³)',18,1),N('pm10','PM10 (µg/m³)',30,1),N('no2','NO₂ (µg/m³)',35,1),N('hoursOut','Hours outdoors today',3,0.5)],
"""function sub(v,bp){for(let i=0;i<bp.length;i++){if(v<=bp[i][0]){const lo=i?bp[i-1]:[0,0];return lo[1]+(bp[i][1]-lo[1])*(v-lo[0])/(bp[i][0]-lo[0])}}return 500}const a=sub(x.pm25,[[12,50],[35.4,100],[55.4,150],[150.4,200],[250.4,300],[500,500]]);const b=sub(x.pm10,[[54,50],[154,100],[254,150],[354,200],[424,300],[604,500]]);const c=sub(x.no2,[[100,50],[200,100],[400,150],[650,200],[1250,300],[2049,500]]);const aqi=Math.max(a,b,c);const band=aqi<=50?'Good':aqi<=100?'Moderate':aqi<=150?'Sensitive groups':aqi<=200?'Unhealthy':'Very unhealthy';return{aqi:r0(aqi),pm25Sub:r0(a),pm10Sub:r0(b),no2Sub:r0(c),exposureIndex:r0(aqi*x.hoursOut),verdict:band+'. '+(aqi>100?'Consider reducing intense outdoor effort and ventilating when air improves.':'Normal outdoor activity is fine for most people on this index.')}""",
[({'pm25':12,'pm10':10,'no2':10,'hoursOut':2},'aqi',50),({'pm25':35.4,'pm10':10,'no2':10,'hoursOut':1},'aqi',100)],
'US-EPA-style breakpoints for education. Local official indices (e.g. ATMO in France) may differ; this is not medical advice.')

A('heat-safety','Heat Safety Planner','Environment','☀',35,'Heat index, shade/water planning and a check-in routine for hot days.',
[N('temp','Air temperature (°C)',34,0.5),N('humidity','Relative humidity (%)',45,1),N('hoursOut','Hours outdoors',3,0.5),S('effort','Effort level','moderate',['light','moderate','intense'])],
"""const T=x.temp*9/5+32,R=x.humidity;let hi=-42.379+2.04901523*T+10.14333127*R-0.22475541*T*R-0.00683783*T*T-0.05481717*R*R+0.00122874*T*T*R+0.00085282*T*R*R-0.00000199*T*T*R*R;if(T<80)hi=T;const hiC=(hi-32)*5/9;const rate={light:.5,moderate:.75,intense:1.1}[x.effort];const risk=hiC>=41?'danger':hiC>=33?'high caution':hiC>=27?'caution':'low';return{heatIndexC:r1(hiC),waterLitres:r1(rate*x.hoursOut),shadeBreaks:Math.ceil(x.hoursOut*2),verdict:'Risk band: '+risk+'. Plan shade, water, loose clothing, and check on vulnerable neighbours. Seek medical help for confusion, fainting or stopped sweating.'}""",
[({'temp':30,'humidity':70,'hoursOut':2,'effort':'moderate'},'waterLitres',1.5),({'temp':20,'humidity':40,'hoursOut':1,'effort':'light'},'heatIndexC',20)],
'General prevention information, not medical advice. Follow official heatwave guidance.')

A('flood-ready','Flood Ready','Environment','≋',205,'Estimate flood exposure at home and score your household readiness checklist.',
[N('depthCm','Possible water depth indoors (cm)',20,1),N('floorArea','Ground-floor area (m²)',55,1),N('readinessItems','Readiness items done (of 12)',7),N('distanceRiverM','Distance to watercourse (m)',300,10)],
"""const vol=x.depthCm/100*x.floorArea;const readiness=100*x.readinessItems/12;const exposure=clamp(x.depthCm*1.6+Math.max(0,40-x.distanceRiverM/25),0,100);return{waterVolumeM3:r1(vol),readinessPct:r0(readiness),exposureScore:r0(exposure),verdict:readiness<50?'Priorities: documents upstairs/waterproof, cut-off points known, valuables raised, alert apps on.':'Good base — rehearse the plan and check insurance wording. Never drive or walk through floodwater.'}""",
[({'depthCm':100,'floorArea':50,'readinessItems':12,'distanceRiverM':1000},'waterVolumeM3',50),({'depthCm':0,'floorArea':50,'readinessItems':6,'distanceRiverM':1000},'readinessPct',50)],
'Preparedness helper. Official flood maps and alerts (e.g. Vigicrues, Géorisques in France) are the reference.')

A('vote-planner','Vote Planner','Society & Rights','✓',260,'A non-partisan voting-day planner: registration checks, documents and time budget.',
[N('daysToElection','Days until election',30),N('travelMin','Travel to polling place (min)',15),N('queueMin','Expected queue (min)',10),S('registered','Registration checked?','no',['no','yes','unsure']),S('proxy','Voting by proxy?','no',['no','yes'])],
"""const urgent=x.registered!=='yes'&&x.daysToElection<30;const total=x.travelMin*2+x.queueMin+5;return{timeBudgetMin:total,registrationUrgent:urgent?1:0,checklistItems:x.proxy==='yes'?6:5,verdict:urgent?'Check your registration status now on the official electoral service — deadlines are strict.':x.proxy==='yes'?'Arrange the proxy early through the official channel and confirm it is recorded.':'You look organised: ID, polling place, and time budget are set.'}""",
[({'daysToElection':10,'travelMin':10,'queueMin':5,'registered':'no','proxy':'no'},'registrationUrgent',1),({'daysToElection':60,'travelMin':20,'queueMin':10,'registered':'yes','proxy':'no'},'timeBudgetMin',55)],
'Non-partisan logistics only. Rules and deadlines: official electoral information for your country/commune.')

A('public-budget','Public Budget Explorer','Society & Rights','◫',230,'Allocate a public budget, see per-person amounts and compare priorities transparently.',
[N('totalBn','Total budget (billion €)',300,10),N('populationM','Population (millions)',68,1),N('healthPct','Health %',25,1),N('educationPct','Education %',18,1),N('climatePct','Climate & transport %',12,1),N('defencePct','Defence %',8,1)],
"""const named=x.healthPct+x.educationPct+x.climatePct+x.defencePct;const per=x.totalBn*1e9/(x.populationM*1e6);return{perPersonEur:r0(per),namedPct:named,otherPct:100-named,healthPerPersonEur:r0(per*x.healthPct/100),climatePerPersonEur:r0(per*x.climatePct/100),verdict:named>100?'Your named shares exceed 100% — trim something.':'Remaining '+(100-named)+'% covers everything else (justice, culture, debt interest, local grants…).'}""",
[({'totalBn':68,'populationM':68,'healthPct':50,'educationPct':0,'climatePct':0,'defencePct':0},'perPersonEur',1000),({'totalBn':100,'populationM':50,'healthPct':10,'educationPct':10,'climatePct':10,'defencePct':10},'otherPct',60)],
'Educational sandbox with your own figures; use official budget documents for real numbers.')

A('civic-report','Civic Report Desk','Society & Rights','⚑',15,'Draft and prioritise neighbourhood reports (potholes, lighting, dumping) with follow-up dates.',
[S('issue','Issue type','pothole',['pothole','lighting','dumping','water-leak','dangerous-tree','other']),N('danger','Danger to people (1–5)',3),N('peopleAffected','People affected daily',50,10),N('daysOpen','Days since reported',6)],
"""const base={pothole:40,lighting:35,dumping:30,'water-leak':65,'dangerous-tree':70,other:25}[x.issue];const priority=clamp(base+x.danger*8+Math.min(15,x.peopleAffected/20),0,100);const sla=x.danger>=4?2:priority>60?7:21;return{priorityScore:r0(priority),targetResponseDays:sla,overdue:x.daysOpen>sla?1:0,verdict:x.daysOpen>sla?'Past the target window: send a polite written follow-up quoting your report reference and date.':'Within target window — keep the reference number and a dated photo.'}""",
[({'issue':'water-leak','danger':5,'peopleAffected':100,'daysOpen':1},'priorityScore',100),({'issue':'other','danger':1,'peopleAffected':0,'daysOpen':30},'overdue',1)],
'Use your municipality official reporting channel; this app only helps you organise and follow up.')

A('mutual-aid','Mutual Aid Matcher','Society & Rights','⇄',170,'Match neighbourhood needs and offers by category, distance and availability.',
[T('needs','Needs (comma list)','shopping,ladder,maths-help'),T('offers','Offers (comma list)','ladder,shopping,cooking'),N('distanceKm','Typical distance (km)',1.2,0.1),N('hoursWeek','Hours you can give / week',2,0.5)],
"""const norm=s=>String(s).toLowerCase().split(',').map(v=>v.trim()).filter(Boolean);const n=norm(x.needs),o=norm(x.offers);const match=n.filter(v=>o.includes(v));const score=clamp(match.length*30+Math.max(0,20-x.distanceKm*6)+Math.min(20,x.hoursWeek*5),0,100);return{matches:match.length,matchScore:r0(score),unmetNeeds:n.length-match.length,verdict:match.length?'Direct matches: '+match.join(', ')+'. Agree time, place and boundaries clearly.':'No direct match yet — widen categories or ask a local association.'}""",
[({'needs':'a,b','offers':'b,c','distanceKm':0,'hoursWeek':4},'matches',1),({'needs':'a','offers':'c','distanceKm':10,'hoursWeek':0},'matches',0)],
'Community organising helper. Meet safely, respect privacy, never share sensitive data.')

A('fact-check-lab','Fact-Check Lab','Society & Rights','?',275,'Slow down a viral claim: evidence quality, source diversity and what would change your mind.',
[N('primarySources','Primary sources found',1),N('independentSources','Independent corroborations',2),N('anonymousOnly','Only anonymous sources? (0/1)',0),N('emotionalHooks','Emotional hooks in the post (count)',2),S('dateKnown','Original date known?','yes',['yes','no'])],
"""let s=x.primarySources*25+x.independentSources*15-(x.anonymousOnly?25:0)-x.emotionalHooks*6+(x.dateKnown==='yes'?10:-10);s=clamp(s,0,100);return{evidenceScore:r0(s),verdict:s>=70?'Reasonably supported — still cite the primary source, not the viral post.':s>=40?'Unsettled: look for the original document, date and independent confirmation before sharing.':'Weak evidence: do not share as fact; search the claim in quotes and check fact-checkers.'}""",
[({'primarySources':2,'independentSources':2,'anonymousOnly':0,'emotionalHooks':0,'dateKnown':'yes'},'evidenceScore',90),({'primarySources':0,'independentSources':0,'anonymousOnly':1,'emotionalHooks':3,'dateKnown':'no'},'evidenceScore',0)],
'Method helper, not an oracle: it scores your evidence process, never declares absolute truth.')

A('worker-hours','Worker Hours Check','Society & Rights','◷',240,'Check worked hours, overtime and rest with configurable thresholds you set from your contract.',
[N('hoursWeek','Hours worked this week',42,0.5),N('contractHours','Contract hours / week',35,0.5),N('hourlyRate','Gross hourly rate (€)',13,0.1),N('overtimePremiumPct','Overtime premium (%)',25,1),N('restDays','Rest days this week',2)],
"""const ot=Math.max(0,x.hoursWeek-x.contractHours);const base=Math.min(x.hoursWeek,x.contractHours)*x.hourlyRate;const otPay=ot*x.hourlyRate*(1+x.overtimePremiumPct/100);return{overtimeHours:r1(ot),grossWeekEur:r2(base+otPay),overtimePayEur:r2(otPay),verdict:x.restDays<1?'No rest day recorded — check your contract and applicable rules urgently.':ot>8?'Substantial overtime: verify premium tiers and recovery rest in your agreement.':'Within a modest overtime range on these inputs; keep your own time records.'}""",
[({'hoursWeek':40,'contractHours':35,'hourlyRate':10,'overtimePremiumPct':50,'restDays':2},'grossWeekEur',425),({'hoursWeek':35,'contractHours':35,'hourlyRate':10,'overtimePremiumPct':25,'restDays':2},'overtimeHours',0)],
'Simulation with your own contract figures — not legal advice. Unions, labour inspectorate and official sites give authoritative rules.')

A('consumer-shield','Consumer Shield','Society & Rights','⛨',200,'Track purchase dates, warranty windows and cooling-off countdowns with letter-ready summaries.',
[N('daysSincePurchase','Days since purchase',40),N('warrantyMonths','Warranty (months)',24),N('coolingOffDays','Cooling-off window (days, if any)',14),N('price','Price paid (€)',299,1),S('bought','Bought','online',['online','in-store','doorstep'])],
"""const warrantyDays=x.warrantyMonths*30.44;const inCooling=x.bought!=='in-store'&&x.daysSincePurchase<=x.coolingOffDays;return{warrantyDaysLeft:r0(Math.max(0,warrantyDays-x.daysSincePurchase)),inCoolingOff:inCooling?1:0,coolingDaysLeft:inCooling?x.coolingOffDays-x.daysSincePurchase:0,verdict:inCooling?'Inside the cooling-off window on these inputs — act in writing before it closes.':x.daysSincePurchase<warrantyDays?'Inside warranty window: contact the seller first, keep proof of purchase and dated messages.':'Outside both windows on these inputs — check statutory guarantees and goodwill options.'}""",
[({'daysSincePurchase':5,'warrantyMonths':24,'coolingOffDays':14,'price':100,'bought':'online'},'coolingDaysLeft',9),({'daysSincePurchase':800,'warrantyMonths':24,'coolingOffDays':14,'price':100,'bought':'in-store'},'warrantyDaysLeft',0)],
'Organisation aid with configurable windows — consumer law varies; verify on official consumer guidance.')

A('city-access-audit','City Access Audit','Society & Rights','♿',215,'Audit a route or building for accessibility barriers with weighted scoring.',
[N('stepsNoRamp','Steps without ramp/lift',4),N('narrowDoors','Doors < 80 cm clear',1),N('noTactile','Missing tactile/visual cues (count)',2),N('poorLighting','Poorly lit zones',1),N('seating','Rest seats available',3)],
"""let s=100-x.stepsNoRamp*9-x.narrowDoors*12-x.noTactile*6-x.poorLighting*5+Math.min(10,x.seating*2);s=clamp(s,0,100);const grade=s>=85?'A':s>=70?'B':s>=50?'C':s>=30?'D':'E';return{accessScore:r0(s),grade:grade,barriersFound:x.stepsNoRamp+x.narrowDoors+x.noTactile+x.poorLighting,verdict:'Grade '+grade+'. Fix order: step-free access first, then door widths, then cues and lighting. Share the audit with the venue/municipality.'}""",
[({'stepsNoRamp':0,'narrowDoors':0,'noTactile':0,'poorLighting':0,'seating':5},'accessScore',100),({'stepsNoRamp':10,'narrowDoors':2,'noTactile':0,'poorLighting':0,'seating':0},'grade','E')],
'Citizen audit helper; official accessibility standards and diagnostics remain the reference.')

A('school-access-plan','School Access Plan','Society & Rights','✎',285,'Map learning barriers to supports and review dates for an inclusive school plan.',
[N('barriers','Barriers identified',4),N('supportsInPlace','Supports already in place',2),N('reviewWeeks','Weeks until review',6),N('meetingsHeld','Meetings held with school',1)],
"""const coverage=x.barriers?100*x.supportsInPlace/x.barriers:100;const overdue=x.reviewWeeks<=0;return{supportCoveragePct:r0(clamp(coverage,0,100)),unsupportedBarriers:Math.max(0,x.barriers-x.supportsInPlace),reviewOverdue:overdue?1:0,verdict:coverage>=100?'Every identified barrier has a support — now check they actually work in class.':'Name one support per unsupported barrier, an owner, and a review date; bring dated examples to the meeting.'}""",
[({'barriers':4,'supportsInPlace':4,'reviewWeeks':4,'meetingsHeld':2},'supportCoveragePct',100),({'barriers':5,'supportsInPlace':2,'reviewWeeks':0,'meetingsHeld':1},'unsupportedBarriers',3)],
'Planning helper for families/schools; formal plans follow official education procedures.')

A('multimodal-trip','Multimodal Trip Compare','Mobility & Travel','⇌',185,'Compare walk/bike/transit/car legs on time, cost and CO₂ with a Pareto-style ranking.',
[N('distanceKm','Distance (km)',12,0.5),N('transitMin','Transit time (min)',38),N('transitCost','Transit cost (€)',2.1,0.1),N('carMin','Car time (min)',28),N('carCost','Car cost incl. parking (€)',7,0.5),N('bikeMin','Bike time (min)',45)],
"""const opts=[['Transit',x.transitMin,x.transitCost,x.distanceKm*0.035],['Car',x.carMin,x.carCost,x.distanceKm*0.19],['Bike',x.bikeMin,0.3,x.distanceKm*0.005]];const scored=opts.map(o=>({n:o[0],score:o[1]+o[2]*6+o[3]*8,t:o[1],c:o[2],co2:o[3]})).sort((a,b)=>a.score-b.score);return{bestScore:r0(scored[0].score),transitCo2Kg:r2(x.distanceKm*0.035),carCo2Kg:r2(x.distanceKm*0.19),bikeCo2Kg:r2(x.distanceKm*0.005),verdict:'Balanced winner: '+scored[0].n+' ('+scored[0].t+' min, €'+r2(scored[0].c)+', '+r2(scored[0].co2)+' kgCO₂). Fastest: '+opts.slice().sort((a,b)=>a[1]-b[1])[0][0]+'.'}""",
[({'distanceKm':10,'transitMin':30,'transitCost':2,'carMin':20,'carCost':10,'bikeMin':40},'carCo2Kg',1.9),({'distanceKm':20,'transitMin':40,'transitCost':3,'carMin':35,'carCost':12,'bikeMin':70},'transitCo2Kg',0.7)],
'Emission factors are planning averages; local transit data remains authoritative for times.')

A('transit-headway','Transit Headway Lab','Mobility & Travel','≣',195,'Generate a timetable from headways and estimate waiting time and connection buffers.',
[N('headwayMin','Headway (minutes)',12),N('firstHour','First departure (hour)',6),N('lastHour','Last departure (hour)',23),N('rideMin','Ride time (min)',24),N('transferBufferMin','Transfer buffer needed (min)',6)],
"""const span=(x.lastHour-x.firstHour)*60;const deps=Math.floor(span/x.headwayMin)+1;const avgWait=x.headwayMin/2;const missRisk=clamp(100*(1-x.transferBufferMin/Math.max(1,x.headwayMin)),0,100);return{departures:deps,averageWaitMin:r1(avgWait),doorToDoorMin:r1(avgWait+x.rideMin),missedConnectionRiskPct:r0(missRisk),verdict:'Every '+x.headwayMin+' min → average wait '+r1(avgWait)+' min. A buffer under half the headway is fragile.'}""",
[({'headwayMin':10,'firstHour':6,'lastHour':22,'rideMin':20,'transferBufferMin':5},'departures',97),({'headwayMin':20,'firstHour':7,'lastHour':23,'rideMin':30,'transferBufferMin':10},'averageWaitMin',10)],
'Planning model from your inputs; check the operator timetable for real services.')

A('bike-route-safety','Bike Route Safety','Mobility & Travel','⚙',145,'Score a cycling route by protected lanes, traffic, junctions and climb.',
[N('distanceKm','Distance (km)',6,0.5),N('protectedPct','Protected lane (%)',60,5),N('busyJunctions','Busy junctions',5),N('climbM','Total climb (m)',40,5),N('avgSpeed','Your average speed (km/h)',16,0.5)],
"""const safety=clamp(20+x.protectedPct*0.7-x.busyJunctions*4-x.climbM*0.05,0,100);const time=60*x.distanceKm/Math.max(1,x.avgSpeed);return{safetyScore:r0(safety),rideMinutes:r0(time),junctionsPerKm:r2(x.busyJunctions/Math.max(.1,x.distanceKm)),verdict:safety>=70?'Comfortable route for most riders.':safety>=45?'Mixed route — consider a parallel quiet street for the worst junctions.':'Stressful route; look for protected alternatives even if slightly longer.'}""",
[({'distanceKm':10,'protectedPct':100,'busyJunctions':0,'climbM':0,'avgSpeed':20},'rideMinutes',30),({'distanceKm':5,'protectedPct':0,'busyJunctions':10,'climbM':200,'avgSpeed':15},'safetyScore',0)],
'Personal planning score, not an official safety rating. Ride defensively and follow local rules.')

A('parking-optimizer','Parking Optimizer','Mobility & Travel','P',225,'Hourly vs daily cap vs monthly pass: find the break-even point before you pay.',
[N('hours','Hours parked',5,0.5),N('hourly','Hourly rate (€)',2.4,0.1),N('dailyCap','Daily cap (€)',14,0.5),N('daysMonth','Days parked / month',12),N('monthlyPass','Monthly pass (€)',95,1)],
"""const perDay=Math.min(x.hours*x.hourly,x.dailyCap);const monthlyPayg=perDay*x.daysMonth;const breakEven=x.monthlyPass/Math.max(.01,perDay);return{costPerDayEur:r2(perDay),monthlyPayAsYouGoEur:r2(monthlyPayg),passSavingEur:r2(monthlyPayg-x.monthlyPass),breakEvenDays:r1(breakEven),verdict:monthlyPayg>x.monthlyPass?'The pass wins at '+x.daysMonth+' days/month (break-even ≈ '+r1(breakEven)+' days).':'Pay-as-you-go wins at this frequency; the cap already protects long days.'}""",
[({'hours':10,'hourly':2,'dailyCap':15,'daysMonth':10,'monthlyPass':100},'costPerDayEur',15),({'hours':5,'hourly':2,'dailyCap':20,'daysMonth':10,'monthlyPass':80},'passSavingEur',20)],
'Uses tariffs you enter; verify current prices and restrictions on site.')

A('travel-budget-fx','Travel Budget FX','Mobility & Travel','¤',45,'Multi-currency trip budget with daily burn rate and end-of-trip forecast.',
[N('budgetEur','Total budget (€)',1200,50),N('spentEur','Spent so far (€)',430,10),N('daysElapsed','Days elapsed',4),N('daysTotal','Total trip days',10),N('fxRate','Local currency per €1',1.08,0.01)],
"""const remaining=x.budgetEur-x.spentEur;const burn=x.daysElapsed?x.spentEur/x.daysElapsed:0;const forecast=burn*x.daysTotal;const daysLeft=Math.max(0,x.daysTotal-x.daysElapsed);return{remainingEur:r0(remaining),dailyBurnEur:r0(burn),forecastTotalEur:r0(forecast),allowedPerDayEur:daysLeft?r0(remaining/daysLeft):0,remainingLocal:r0(remaining*x.fxRate),verdict:forecast>x.budgetEur?'On current pace you overshoot by €'+r0(forecast-x.budgetEur)+' — trim daily spend to the allowed rate.':'On pace with headroom; keep a buffer for transport surprises.'}""",
[({'budgetEur':1000,'spentEur':400,'daysElapsed':4,'daysTotal':10,'fxRate':1},'forecastTotalEur',1000),({'budgetEur':1000,'spentEur':200,'daysElapsed':2,'daysTotal':10,'fxRate':2},'remainingLocal',1600)],
'Enter your own exchange rate; card/bank rates and fees differ.')

A('itinerary-optimizer','Itinerary Optimizer','Mobility & Travel','⌖',175,'Order stops with nearest-neighbour + 2-opt on haversine distances.',
[T('stops','Stops as lat,lon;lat,lon;…','48.85,2.35;48.86,2.34;48.87,2.33;48.84,2.36'),N('speedKmh','Average speed (km/h)',18,1),N('visitMin','Minutes per stop',45,5)],
"""const pts=String(x.stops).split(';').map(s=>s.split(',').map(Number)).filter(p=>p.length===2&&isFinite(p[0])&&isFinite(p[1]));function hav(a,b){const R=6371,dLa=(b[0]-a[0])*Math.PI/180,dLo=(b[1]-a[1])*Math.PI/180;const h=Math.sin(dLa/2)**2+Math.cos(a[0]*Math.PI/180)*Math.cos(b[0]*Math.PI/180)*Math.sin(dLo/2)**2;return 2*R*Math.asin(Math.sqrt(h))}let order=pts.map((_,i)=>i);if(pts.length>2){order=[0];const left=new Set(pts.map((_,i)=>i).slice(1));while(left.size){const last=order[order.length-1];let best=null,bd=1e9;for(const i of left){const d=hav(pts[last],pts[i]);if(d<bd){bd=d;best=i}}order.push(best);left.delete(best)}let improved=true;const dist=o=>o.reduce((a,v,i)=>i?a+hav(pts[o[i-1]],pts[v]):0,0);while(improved){improved=false;for(let i=1;i<order.length-1;i++)for(let j=i+1;j<order.length;j++){const cand=order.slice(0,i).concat(order.slice(i,j+1).reverse(),order.slice(j+1));if(dist(cand)<dist(order)-1e-9){order=cand;improved=true}}}}const km=order.reduce((a,v,i)=>i?a+hav(pts[order[i-1]],pts[v]):0,0);return{stops:pts.length,routeKm:r2(km),travelMinutes:r0(60*km/Math.max(1,x.speedKmh)),totalMinutes:r0(60*km/Math.max(1,x.speedKmh)+pts.length*x.visitMin),verdict:'Visit order (1-based): '+order.map(i=>i+1).join(' → ')+'. Straight-line distances; real streets add roughly 20–40%.'}""",
[({'stops':'0,0;0,1','speedKmh':60,'visitMin':30},'routeKm',111.19),({'stops':'48.85,2.35','speedKmh':20,'visitMin':45},'totalMinutes',45)],
'Offline straight-line optimisation; check real routes, opening hours and accessibility before going.')

A('offline-map-pack','Offline Map Pack Planner','Mobility & Travel','▦',205,'Estimate map tile counts and storage for an offline area before you download anything.',
[N('widthKm','Area width (km)',20,1),N('heightKm','Area height (km)',15,1),N('maxZoom','Max zoom level',15),N('tileKb','Average tile size (KB)',18,1)],
"""let tiles=0;for(let z=10;z<=x.maxZoom;z++){const mpp=156543.03*Math.cos(48*Math.PI/180)/Math.pow(2,z);const tw=x.widthKm*1000/(mpp*256),th=x.heightKm*1000/(mpp*256);tiles+=Math.ceil(tw)*Math.ceil(th)}return{estimatedTiles:tiles,storageMb:r1(tiles*x.tileKb/1024),verdict:tiles>200000?'Very large pack — shrink the area or drop one zoom level (about 4× fewer tiles).':'Reasonable pack size. Respect the tile provider usage policy; bulk downloading from public OSM tiles is not allowed.'}""",
[({'widthKm':1,'heightKm':1,'maxZoom':10,'tileKb':10},'estimatedTiles',1),({'widthKm':10,'heightKm':10,'maxZoom':12,'tileKb':20},'storageMb',0.1)],
'Estimator only. OpenStreetMap data is ODbL; tile services have their own policies — use an app/provider that allows offline packs.')

A('hike-safety','Hike Safety Planner','Mobility & Travel','▲',120,'Naismith pace, water, energy and daylight margin for a day hike.',
[N('distanceKm','Distance (km)',14,0.5),N('ascentM','Total ascent (m)',650,10),N('daylightHours','Daylight available (h)',9,0.5),N('packKg','Pack weight (kg)',7,0.5),N('temp','Temperature (°C)',22,1)],
"""const hours=x.distanceKm/5+x.ascentM/600;const water=hours*(x.temp>25?0.8:x.temp>18?0.6:0.45);const kcal=hours*380+x.packKg*18;return{movingHours:r1(hours),withBreaksHours:r1(hours*1.2),waterLitres:r1(water),energyKcal:r0(kcal),daylightMarginHours:r1(x.daylightHours-hours*1.2),verdict:x.daylightHours-hours*1.2<1?'Tight daylight margin — start earlier, shorten, or carry a headlamp and tell someone your plan.':'Comfortable margin. Still check weather, water points and escape routes.'}""",
[({'distanceKm':10,'ascentM':600,'daylightHours':10,'packKg':0,'temp':15},'movingHours',3),({'distanceKm':5,'ascentM':0,'daylightHours':8,'packKg':10,'temp':15},'energyKcal',560)],
'Planning estimates, not a safety guarantee. Mountain weather and terrain change everything.')

A('ev-charge-planner','EV Charge Planner','Mobility & Travel','⚡',160,'Charging time with taper curve, cost and battery-friendly target charge.',
[N('batteryKwh','Battery size (kWh)',52,1),N('fromPct','Start charge (%)',20,1),N('toPct','Target charge (%)',80,1),N('chargerKw','Charger power (kW)',100,5),N('priceKwh','Price (€/kWh)',0.45,0.01)],
"""const energy=x.batteryKwh*Math.max(0,x.toPct-x.fromPct)/100;let minutes=0;for(let p=x.fromPct;p<x.toPct;p+=5){const step=Math.min(5,x.toPct-p);const taper=p<60?1:p<80?0.65:p<90?0.4:0.22;minutes+=60*(x.batteryKwh*step/100)/(x.chargerKw*taper)}return{energyKwh:r1(energy),chargeMinutes:r0(minutes),costEur:r2(energy*x.priceKwh),avgPowerKw:minutes?r0(60*energy/minutes):0,verdict:x.toPct>90?'Charging past 90% is slow on most cars — only if you truly need the range.':'Sensible target; the last percent are the slowest and priciest in time.'}""",
[({'batteryKwh':50,'fromPct':0,'toPct':60,'chargerKw':50,'priceKwh':0.4},'chargeMinutes',36),({'batteryKwh':100,'fromPct':20,'toPct':80,'chargerKw':100,'priceKwh':0.5},'costEur',30)],
'Generic taper model; your car and charger curves differ.')

A('carpool-match','Carpool Matcher','Mobility & Travel','◎',190,'Detour, seats and fair cost split for a shared ride.',
[N('directKm','Direct trip (km)',38,1),N('detourKm','Pickup detour (km)',6,0.5),N('passengers','Passengers',2),N('costPerKm','Running cost (€/km)',0.25,0.01),N('tolls','Tolls (€)',4,0.5)],
"""const total=(x.directKm+x.detourKm)*x.costPerKm+x.tolls;const people=x.passengers+1;return{totalCostEur:r2(total),perPersonEur:r2(total/people),detourPct:r0(100*x.detourKm/Math.max(1,x.directKm)),co2SavedKg:r1(x.passengers*x.directKm*0.19*0.8),verdict:x.detourKm>x.directKm*0.35?'Detour is large versus the trip — a meeting point may suit everyone better.':'Reasonable detour. Agree pickup time, luggage and payment before departure.'}""",
[({'directKm':100,'detourKm':0,'passengers':1,'costPerKm':0.3,'tolls':0},'perPersonEur',15),({'directKm':50,'detourKm':10,'passengers':3,'costPerKm':0.25,'tolls':5},'totalCostEur',20)],
'Cost-sharing helper; insurance and platform rules are your responsibility to check.')

A('timezone-planner','Timezone Meeting Planner','Mobility & Travel','◐',250,'Find humane meeting hours across time zones using your browser Intl data.',
[N('utcHour','Proposed start (UTC hour)',14,0.5),N('durationMin','Duration (min)',60,5),T('zones','Zones (comma IANA names)','Europe/Paris,America/New_York,Asia/Tokyo')],
"""const zones=String(x.zones).split(',').map(s=>s.trim()).filter(Boolean);const base=new Date(Date.UTC(2026,0,15,Math.floor(x.utcHour),Math.round((x.utcHour%1)*60)));let bad=0;const parts=zones.map(z=>{try{const h=+new Intl.DateTimeFormat('en-GB',{hour:'numeric',hour12:false,timeZone:z}).format(base);if(h<8||h>=19)bad++;return z.split('/').pop()+' '+String(h).padStart(2,'0')+':00'}catch(e){bad++;return z+' ?'}});return{zones:zones.length,outsideWorkHours:bad,verdict:parts.join(' · ')+(bad?' — '+bad+' zone(s) outside 08:00–19:00; rotate the pain fairly for recurring meetings.':' — humane for everyone on 15 Jan (check DST dates).')}""",
[({'utcHour':12,'durationMin':60,'zones':'UTC'},'outsideWorkHours',0),({'utcHour':2,'durationMin':60,'zones':'UTC'},'outsideWorkHours',1)],
'Uses built-in Intl timezone data, fully offline. DST transitions deserve a manual check.')

A('address-cleaner','Address Cleaner','Mobility & Travel','⌘',210,'Normalise a French-style address and score completeness before any official lookup.',
[T('address','Address line','12 rue des Lilas'),T('postcode','Postcode','59000'),T('city','City','Lille')],
"""const a=String(x.address).trim(),pc=String(x.postcode).trim(),city=String(x.city).trim();const norm=(a+' '+pc+' '+city).toUpperCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/\\s+/g,' ');let score=0;if(/^\\d+/.test(a))score+=30;if(a.length>8)score+=25;if(/^\\d{5}$/.test(pc))score+=30;if(city.length>1)score+=15;return{completenessPct:score,normalised:norm,verdict:score>=85?'Complete-looking address. Optional official check: Base Adresse Nationale (Licence Ouverte 2.0) — this app sends nothing.':'Missing pieces lower deliverability: number, street, 5-digit postcode and city are the essentials.'}""",
[({'address':'12 rue des Lilas','postcode':'59000','city':'Lille'},'completenessPct',100),({'address':'rue','postcode':'59','city':''},'completenessPct',0)],
'Local normalisation only. The optional BAN API (Licence Ouverte) is documented in the README; nothing is sent by this file.')

A('room-layout','Room Layout Planner','Home & Family','▭',30,'Check furniture fit, walkways and free floor area on a simple grid model.',
[N('roomW','Room width (m)',4.2,0.1),N('roomL','Room length (m)',5,0.1),N('furnitureM2','Furniture footprint (m²)',9,0.5),N('mainWalkwayCm','Narrowest main walkway (cm)',85,1)],
"""const area=x.roomW*x.roomL;const free=area-x.furnitureM2;const freePct=100*free/area;return{roomAreaM2:r1(area),freeAreaM2:r1(free),freePct:r0(freePct),walkwayOk:x.mainWalkwayCm>=80?1:0,verdict:x.mainWalkwayCm<70?'Walkway under 70 cm feels cramped and blocks accessibility — shift the largest piece.':freePct<35?'Very full room; removing one piece usually beats rearranging all.':'Workable layout with decent circulation.'}""",
[({'roomW':4,'roomL':5,'furnitureM2':10,'mainWalkwayCm':90},'freePct',50),({'roomW':3,'roomL':3,'furnitureM2':8,'mainWalkwayCm':60},'walkwayOk',0)],
'Planning model; measure doors, radiators and skirting before buying.')

A('solar-roof','Solar Roof Estimator','Home & Family','☼',45,'Panels, yearly yield and payback from roof area, orientation and local sun hours.',
[N('roofM2','Usable roof area (m²)',28,1),N('sunHours','Peak sun hours / year',1150,10),S('orientation','Orientation','south',['south','south-east','south-west','east-west','north']),N('priceKwh','Electricity price (€/kWh)',0.25,0.01),N('installCost','Install cost (€)',9000,100),N('selfUsePct','Self-consumption (%)',65,1)],
"""const factor={south:1,'south-east':.93,'south-west':.93,'east-west':.82,north:.55}[x.orientation];const kwp=x.roofM2*0.2;const yieldKwh=kwp*x.sunHours*factor*0.85;const saving=yieldKwh*(x.selfUsePct/100*x.priceKwh+(1-x.selfUsePct/100)*0.08);return{capacityKwp:r1(kwp),annualYieldKwh:r0(yieldKwh),annualSavingEur:r0(saving),paybackYears:saving?r1(x.installCost/saving):0,verdict:'Roughly '+r1(kwp)+' kWp. Self-consumption drives value — shift flexible loads to sunny hours. Get a shading study before signing.'}""",
[({'roofM2':25,'sunHours':1000,'orientation':'south','priceKwh':0.25,'installCost':8500,'selfUsePct':100},'annualYieldKwh',4250),({'roofM2':10,'sunHours':1000,'orientation':'north','priceKwh':0.2,'installCost':5000,'selfUsePct':50},'capacityKwp',2)],
'Order-of-magnitude estimator; installer studies, grid rules and aid schemes decide the real project.')

A('water-leak-lab','Water Leak Lab','Home & Family','💧',200,'Spot leaks from meter readings: night flow, daily use and cost of a drip.',
[N('readingStart','Meter start (m³)',412.5,0.01),N('readingEnd','Meter end (m³)',414.1,0.01),N('days','Days between readings',7,0.5),N('people','People at home',3),N('priceM3','Water price (€/m³)',4.2,0.1)],
"""const used=Math.max(0,x.readingEnd-x.readingStart);const perDay=used/Math.max(.1,x.days);const perPerson=perDay*1000/Math.max(1,x.people);return{usedM3:r2(used),litresPerPersonDay:r0(perPerson),costEur:r2(used*x.priceM3),verdict:perPerson>220?'Very high use — check toilets, softener, garden watering and a possible leak (meter still moving with everything off?).':perPerson>150?'Above typical household use; hunt the big consumers first.':'Within a typical range on these readings.'}""",
[({'readingStart':100,'readingEnd':101,'days':10,'people':2,'priceM3':5},'litresPerPersonDay',50),({'readingStart':0,'readingEnd':7,'days':7,'people':1,'priceM3':4},'costEur',28)],
'Meter arithmetic helper; a plumber confirms real leaks.')

A('waste-sort-lab','Waste Sort Lab','Home & Family','♻',135,'Learn sorting rules with a quiz engine and track your diversion rate.',
[N('correct','Quiz answers correct',8),N('questions','Quiz questions',10),N('recycledKg','Recycled / composted (kg/week)',6,0.5),N('landfillKg','Residual waste (kg/week)',4,0.5)],
"""const total=x.recycledKg+x.landfillKg;const diversion=total?100*x.recycledKg/total:0;const quiz=x.questions?100*x.correct/x.questions:0;return{quizPct:r0(quiz),diversionPct:r0(diversion),totalKgWeek:r1(total),verdict:diversion>=60?'Strong diversion. Next lever is usually food waste and packaging refusal.':'Biggest wins: separate food scraps, flatten packaging, and check local rules for glass/textiles. Rules vary by commune.'}""",
[({'correct':9,'questions':10,'recycledKg':7,'landfillKg':3},'diversionPct',70),({'correct':5,'questions':10,'recycledKg':1,'landfillKg':9},'quizPct',50)],
'Local sorting rules differ — your commune guide wins over any generic quiz.')

A('repair-cafe','Repair Café Decider','Home & Family','🔧',20,'Repair vs replace: cost, remaining life, parts availability and embodied carbon.',
[N('repairCost','Repair cost (€)',65,5),N('replaceCost','Replacement cost (€)',420,10),N('ageYears','Age of item (years)',6,0.5),N('expectedLife','Expected total life (years)',12,0.5),S('parts','Spare parts','available',['available','scarce','unavailable'])],
"""const remaining=Math.max(0,x.expectedLife-x.ageYears);const repairPerYear=remaining?x.repairCost/remaining:999;const replacePerYear=x.replaceCost/Math.max(1,x.expectedLife);const partsPenalty={available:0,scarce:25,unavailable:60}[x.parts];const score=clamp(70+(replacePerYear-repairPerYear)*1.2-partsPenalty,0,100);return{remainingLifeYears:r1(remaining),repairEurPerYear:r0(repairPerYear),replaceEurPerYear:r0(replacePerYear),repairScore:r0(score),verdict:score>=60?'Repair looks worthwhile — especially with a repair café or independent workshop.':score>=40?'Borderline: get a firm quote and check parts before deciding.':'Replacement may be rational; recycle the old item through proper channels.'}""",
[({'repairCost':60,'replaceCost':600,'ageYears':5,'expectedLife':10,'parts':'available'},'repairEurPerYear',12),({'repairCost':500,'replaceCost':400,'ageYears':11,'expectedLife':12,'parts':'unavailable'},'repairScore',0)],
'Decision helper; safety-critical repairs (gas, mains electrics) belong to qualified professionals.')

A('neighbour-lending','Neighbour Lending','Home & Family','⇄',165,'Lend tools and gear with due dates, condition notes and gentle overdue maths.',
[N('itemsOut','Items currently lent',4),N('overdue','Overdue items',1),N('avgValue','Average item value (€)',45,5),N('loansDone','Loans completed happily',18)],
"""const trust=x.loansDone+x.itemsOut?100*x.loansDone/(x.loansDone+x.itemsOut+x.overdue*2):100;return{valueOutEur:r0(x.itemsOut*x.avgValue),overduePct:x.itemsOut?r0(100*x.overdue/x.itemsOut):0,communityTrustPct:r0(clamp(trust,0,100)),verdict:x.overdue>0?'A friendly dated reminder usually beats silent resentment — agree the new return date in writing.':'All on track. A shared list prevents the classic “who has the ladder?”'}""",
[({'itemsOut':2,'overdue':1,'avgValue':50,'loansDone':8},'valueOutEur',100),({'itemsOut':0,'overdue':0,'avgValue':50,'loansDone':0},'communityTrustPct',100)],
'Trust-based helper; agree condition and return date at handover.')

A('family-tree','Family Tree Explorer','Home & Family','🌳',125,'Generations, ancestor counts and relationship distance on a simple pedigree model.',
[N('generations','Generations traced',5),N('knownAncestors','Ancestors identified',38),N('oldestYear','Oldest birth year found',1885,1),N('currentYear','Current year',2026,1)],
"""const slots=Math.pow(2,x.generations)-1;const completeness=slots?100*x.knownAncestors/slots:0;return{ancestorSlots:slots,completenessPct:r0(clamp(completeness,0,100)),yearsCovered:x.currentYear-x.oldestYear,avgGenerationYears:x.generations?r0((x.currentYear-x.oldestYear)/x.generations):0,verdict:completeness>80?'Remarkably complete tree — archive sources for every link.':'Gaps are normal; civil records and family interviews fill them generation by generation. Respect living people privacy.'}""",
[({'generations':3,'knownAncestors':7,'oldestYear':1926,'currentYear':2026},'completenessPct',100),({'generations':4,'knownAncestors':15,'oldestYear':1900,'currentYear':2026},'ancestorSlots',15)],
'Genealogy helper. Only publish information about living people with their consent.')

A('sunlight-rooms','Sunlight Rooms','Home & Family','◑',50,'Solar altitude, shadow length and daylight hours for a latitude and date.',
[N('latitude','Latitude (°)',48.85,0.1),N('dayOfYear','Day of year (1–365)',172,1),N('buildingHeightM','Facing building height (m)',12,0.5),N('distanceM','Distance to that building (m)',18,0.5)],
"""const decl=-23.44*Math.cos(2*Math.PI*(x.dayOfYear+10)/365);const noonAlt=90-Math.abs(x.latitude-decl);const cosH=clamp(-Math.tan(x.latitude*Math.PI/180)*Math.tan(decl*Math.PI/180),-1,1);const dayHours=2*Math.acos(cosH)*180/Math.PI/15;const shadow=noonAlt>0?x.buildingHeightM/Math.tan(noonAlt*Math.PI/180):999;return{solarDeclinationDeg:r1(decl),noonAltitudeDeg:r1(noonAlt),daylightHours:r1(dayHours),noonShadowM:r1(shadow),verdict:shadow>x.distanceM?'At solar noon the facing building shadow reaches you on this date.':'At solar noon you clear the facing building shadow on this date. Mornings/evenings differ.'}""",
[({'latitude':0,'dayOfYear':80,'buildingHeightM':10,'distanceM':20},'daylightHours',12),({'latitude':48.85,'dayOfYear':172,'buildingHeightM':12,'distanceM':18},'noonAltitudeDeg',64.6)],
'Astronomy approximation for planning visits; trees, balconies and weather matter too.')
