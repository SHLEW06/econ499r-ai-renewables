#!/usr/bin/env python3
"""build_f13_epoch_treatment.py: prompt 13, F13-E treatment dates (EXPERIMENTS.md 17.7; receipt data/receipts/f13_epoch_treatment.md).

Usage: python3 econ499r_starter/scripts/build_f13_epoch_treatment.py <raw_dir> <out_dir>
Rule: a state's first treatment year is the calendar year of the earliest timeline date at which any Epoch AI campus in the state
reports facility power >= 100 MW (data/raw/epoch/data_center_timelines.csv, column "Power (MW)"). State from the campus address.
Writes out_dir/f13_epoch_treatment.csv (state, first_year_100mw, campus, date, power_mw) and out_dir/f13_epoch_campuses.csv.
"""
import sys, re
import pandas as pd
RAW, OUT = sys.argv[1], sys.argv[2]
US = ["AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]
dc = pd.read_csv(f'{RAW}/epoch/data_centers.csv'); tl = pd.read_csv(f'{RAW}/epoch/data_center_timelines.csv')
dc = dc[dc.Country == 'United States'].copy()
def st(a):
    if not isinstance(a, str): return None
    hits = re.findall(r'\b([A-Z]{2})\b(?:\s+\d{5}(?:-\d{4})?)?\s*(?:,\s*(?:USA|United States))?\s*$', a.strip())
    if hits and hits[-1] in US: return hits[-1]
    hits = [h for h in re.findall(r'\b([A-Z]{2})\b', a) if h in US]
    return hits[-1] if hits else None
NAMES = {"Alabama":"AL","Arizona":"AZ","Georgia":"GA","Iowa":"IA","Indiana":"IN","Louisiana":"LA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS",
         "Nebraska":"NE","Nevada":"NV","New Jersey":"NJ","New Mexico":"NM","New York":"NY","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA",
         "Tennessee":"TN","Texas":"TX","Utah":"UT","Virginia":"VA","Wisconsin":"WI","Wyoming":"WY"}
def st_name(a):
    if not isinstance(a, str): return None
    hits = [v for k, v in NAMES.items() if re.search(r'\b' + k + r'\b', a)]
    return hits[-1] if len(hits) == 1 else None
# Campuses whose address is blank or has no state: the state is the place named in the campus name (hand-coded, listed in the receipt).
BYNAME = {"Google Mesa": "AZ", "Google Kansas City East": "MO", "AWS New Albany": "OH", "Google Storey County": "NV", "Stream Phoenix": "AZ",
          "OpenAI Stargate Michigan": "MI", "OpenAI Stargate Milam": "TX", "OpenAI Stargate New Mexico": "NM", "OpenAI Stargate Wisconsin": "WI"}
dc['state'] = dc.Address.map(st)
dc['state_source'] = 'address (2-letter code)'
m2 = dc.state.isna() & dc.Address.map(st_name).notna(); dc.loc[m2, 'state'] = dc.loc[m2, 'Address'].map(st_name); dc.loc[m2, 'state_source'] = 'address (state name)'
m3 = dc.state.isna() & dc.Name.isin(BYNAME); dc.loc[m3, 'state'] = dc.loc[m3, 'Name'].map(BYNAME); dc.loc[m3, 'state_source'] = 'campus name (hand-coded)'
dc.loc[dc.state.isna(), 'state_source'] = 'not determined'
dc[['Name', 'state', 'state_source', 'Address', 'Current power (MW)']].to_csv(f'{OUT}/f13_epoch_campuses.csv', index=False)
miss = dc[dc.state.isna()]
print('US campuses:', len(dc), '| state not parsed:', len(miss), list(miss.Name))
tl['Date'] = pd.to_datetime(tl.Date, errors='coerce')
m = tl.merge(dc[['Name', 'state']], left_on='Data center', right_on='Name')
f = m[m['Power (MW)'] >= 100].sort_values('Date').groupby('state').first().reset_index()
f = f[['state', 'Data center', 'Date', 'Power (MW)']].rename(columns={'Data center': 'campus', 'Date': 'date', 'Power (MW)': 'power_mw'})
f['first_year_100mw'] = f.date.dt.year
f.sort_values('date').to_csv(f'{OUT}/f13_epoch_treatment.csv', index=False)
print(f.sort_values('date').to_string(index=False))
