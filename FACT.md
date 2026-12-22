# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv,statistics as st
from collections import Counter
L=lambda n:list(csv.DictReader(open('data/'+n)))
s=L('summary.csv'); live=[r for r in s if r['last_year']>='2024']
print(len(s),'places;',len(live),'with a 2024 figure; hottest year:',sorted(Counter(r['hottest_year'] for r in live).items()))
u=[r for r in live if r['un_member']=='true']; print('UN members:',len(u),'of which hottest in 2024:',sum(r['hottest_year']=='2024' for r in u))
print('no 2025 figure:',[r['country'] for r in s if r['last_year']<'2025'])
t=sorted(((float(r['latest_ten_year_change']),r['country'],r['iso3']) for r in s if r['latest_ten_year_change']),reverse=True); print('top',t[:7],'bottom',t[-4:])
G='ARG AUS BRA CAN CHN FRA DEU IND IDN ITA JPN MEX RUS SAU ZAF KOR TUR GBR USA'.split(); print('G20',[x[:2] for x in t if x[2] in G])
R={(r['region'],int(r['year'])):float(r['temperature_change']) for r in L('regions.csv') if r['temperature_change']}
for n in ('World','European Union (27)','Europe'): print(n,'2016-25',round(st.mean(R[n,y] for y in range(2016,2026)),3),'hottest',max((R[n,y],y) for y in range(1961,2026)))
c=[r for r in L('countries.csv') if r['temperature_change']]
for y in range(2020,2026): v=[float(r['temperature_change']) for r in c if r['year']==str(y)]; print(y,len(v),'places, below average:',sum(x<0 for x in v),'lowest',min(v))
E
```

- Hottest year 2024: 125 of 224 (56%); UN members alone 109 of 186. Then 2023: 16, 2025: 14. Earliest 2003 (Iceland).
- Below their 1951-1980 average: 2 in 2021 (Botswana, Antarctica), 0 in 2022, 2023, 2024 and 2025 (lowest 0.005 in 2024, South Georgia).
- 2016-2025 averages: Svalbard and Jan Mayen 3.529, Belarus 2.411, Russia 2.408, Lithuania 2.346, Estonia 2.341, Latvia 2.334; Germany 2.231, France 2.132, India 0.953, Argentina 0.875; World 1.605; EU 2.070.
- World hottest 2024 at 2.107; EU hottest 2024 at 2.636.
- 15 places have no 2025 figure. Antigua and Barbuda, Montserrat, and Saint Kitts and Nevis share the same figures; so do Hong Kong and Macao.
- Cross-checks (23 Dec 2026): the Met Office UK series (HadUK-Grid), same baseline and December to November year, gives 1.38 for 2016-2025 (FAO 1.373) and 1.49 for 2024 (FAO 1.485). NASA's own land series gives 1.89 for calendar 2024 and 1.73 for 2025, against FAO's 2.107 and 1.879. The likely reasons, not tested: FAO smooths over 250 km, not 1,200 km, and weights by country area.
