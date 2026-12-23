# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'EOF'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n))); F=lambda x:float(x) if x else None
C={(r['country'],int(r['year'])):r for r in L('countries.csv')}; W={int(r['year']):r for r in L('regions.csv') if r['region']=='World'}; S=L('summary.csv')
oil=lambda c,y:F(C[c,y]['palm_oil_tonnes']); w=lambda y,k='palm_oil_tonnes':F(W[y][k]); Y=[y for y in W if w(y)]; a,z=min(Y),max(Y); sh=lambda c,y:F(C[c,y]['share_of_world_percent'])
print(len(S),'countries; oil',a,'to',z,'; fruit and area to',max(W))
print('world, million tonnes',{y:round(w(y)/1e6,2) for y in (a,2009,2019,z)},'; times',round(w(z)/w(a),1),'; ten years to 2019',round((w(2019)-w(2009))/1e6,1))
for c in ('Nigeria','Indonesia','Malaysia'): print(c,{y:(oil(c,y),sh(c,y),C[c,y]['oil_palm_area_ha'],C[c,y]['palm_oil_tonnes_per_ha']) for y in (a,z)},'; output times',round(oil(c,z)/oil(c,a),2))
print('Indonesia + Malaysia',z,round((oil('Indonesia',z)+oil('Malaysia',z))/1e6,1),'million tonnes,',round(sh('Indonesia',z)+sh('Malaysia',z),1),'%')
lead={y:max((oil(c,y) or 0,c) for c,q in C if q==y)[1] for y in Y}; print('leader changes',[(y,lead[y]) for y in Y if y==a or lead[y]!=lead[y-1]])
print('Malaysia over half in',[y for y in Y if sh('Malaysia',y)>50],'; Indonesia 2005-06',oil('Indonesia',2005),oil('Indonesia',2006),round(100*(oil('Indonesia',2006)/oil('Indonesia',2005)-1),1),'%')
A='oil_palm_area_ha'; print('world area, million ha',[round(w(y,A)/1e6,2) for y in (a,z)],'times',round(w(z,A)/w(a,A),2),'; tonnes of oil per ha',[W[y]['palm_oil_tonnes_per_ha'] for y in (a,z)])
print('Nigeria against Indonesia',z,': area',round(100*F(C['Nigeria',z][A])/F(C['Indonesia',z][A]),1),'%, oil',round(100*oil('Nigeria',z)/oil('Indonesia',z),1),'%')
print('Nigeria status since 2017 (oil, area)',{y:(C['Nigeria',y]['palm_oil_tonnes_status'],C['Nigeria',y][A+'_status']) for y in range(2017,z+1)})
print('eleven largest: tonnes per ha, status of oil and area, oil as % of fruit weight')
for r in S[:11]:
    c=C[r['country'],z]; print(' ',r['country'],c['palm_oil_tonnes_per_ha'],c['palm_oil_tonnes_status'],c[A+'_status'],round(100*F(c['palm_oil_tonnes'])/F(c['oil_palm_fruit_tonnes']),1))
print('Nigeria area imputed in',[y for y in sorted(W) if C['Nigeria',y][A+'_status']=='imputed'])
EOF
```

Printed on 23 December 2026:

```
45 countries; oil 1961 to 2023 ; fruit and area to 2024
world, million tonnes {1961: 1.48, 2009: 43.87, 2019: 79.21, 2023: 79.57} ; times 53.8 ; ten years to 2019 35.3
Nigeria {1961: (669000.0, 45.24, '2700000', '0.248'), 2023: (1460000.0, 1.83, '4512131', '0.324')} ; output times 2.18
Indonesia {1961: (145700.0, 9.85, '70000', '2.081'), 2023: (47084299.0, 59.18, '14170000', '3.323')} ; output times 323.16
Malaysia {1961: (94846.0, 6.41, '43302', '2.19'), 2023: (18551950.0, 23.32, '5130172', '3.616')} ; output times 195.6
Indonesia + Malaysia 2023 65.6 million tonnes, 82.5 %
leader changes [(1961, 'Nigeria'), (1971, 'Malaysia'), (2006, 'Indonesia'), (2008, 'Malaysia'), (2009, 'Indonesia')]
Malaysia over half in [1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1993, 1999] ; Indonesia 2005-06 11861615.0 17350848.0 46.3 %
world area, million ha [3.62, 28.96] times 8.0 ; tonnes of oil per ha ['0.408', '2.747']
Nigeria against Indonesia 2023 : area 31.8 %, oil 3.1 %
Nigeria status since 2017 (oil, area) {2017: ('official', 'imputed'), 2018: ('official', 'imputed'), 2019: ('external', 'imputed'), 2020: ('external', 'imputed'), 2021: ('external', 'imputed'), 2022: ('external', 'imputed'), 2023: ('external', 'imputed')}
eleven largest: tonnes per ha, status of oil and area, oil as % of fruit weight
  Indonesia 3.323 official external 19.6
  Malaysia 3.616 official official 19.5
  Thailand 3.344 external official 18.2
  Colombia 3.665 official official 22.1
  Nigeria 0.324 external imputed 12.6
  Guatemala 4.245 official external 23.0
  Papua New Guinea 2.698 external imputed 21.5
  Honduras 2.911 external external 33.0
  Brazil 3.167 official official 22.0
  Côte d'Ivoire 1.333 official imputed 21.6
  Ecuador 3.593 official official 24.1
Nigeria area imputed in [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
```

- Outside the CSVs: Italy is about 30.2 million hectares. "The Wild Grove accounts for about 80% of total FFB harvested for processing" (the section is headed Semi Wild/Wild Groves), "less than 600,000ha of cultivated plantations", and smallholders on "a maximum of 3 million hectares": RSPO community baseline study, Edo State, January 2023, sections 2.2 and 2.3 (read on 23 December 2026). It is a local study citing older work. It gives 1.5 tonnes of fruit per hectare for the groves, against FAO's 2.6 for the whole country.
- FAO's update date (31 December 2025) is in its [list of datasets](https://bulks-faostat.fao.org/production/datasets_E.json), code QCL.
