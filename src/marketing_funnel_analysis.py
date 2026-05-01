import io, json, zipfile
from pathlib import Path
import pandas as pd
import numpy as np

# Re-run summary calculations for the Bank Marketing Campaign dataset.
ROOT = Path(__file__).resolve().parents[1]
raw_zip = ROOT / 'data' / 'raw' / 'bank+marketing.zip'

with zipfile.ZipFile(raw_zip) as z:
    data = z.read('bank.zip')
with zipfile.ZipFile(io.BytesIO(data)) as inner:
    df = pd.read_csv(inner.open('bank-full.csv'), sep=';')

month_order = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
month_map = {m:i+1 for i,m in enumerate(month_order)}

df['converted'] = (df['y'] == 'yes').astype(int)
df['month_num'] = df['month'].map(month_map)
df['engaged_120'] = (df['duration'] >= 120).astype(int)
df['high_intent_300'] = (df['duration'] >= 300).astype(int)
df['campaign_band'] = pd.cut(df['campaign'], bins=[0,1,2,3,5,100], labels=['1 contact','2 contacts','3 contacts','4-5 contacts','6+ contacts'], include_lowest=True)

summary = {
    'records_analyzed': int(len(df)),
    'conversions': int(df['converted'].sum()),
    'overall_conversion_rate': float(df['converted'].mean()),
    'engaged_leads': int(df['engaged_120'].sum()),
    'engagement_rate': float(df['engaged_120'].mean()),
    'high_intent_leads': int(df['high_intent_300'].sum()),
    'high_intent_rate': float(df['high_intent_300'].mean())
}

analysis_dir = ROOT / 'analysis'
analysis_dir.mkdir(exist_ok=True)
(analysis_dir / 'analysis_summary_from_script.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
print('Analysis summary written to', analysis_dir / 'analysis_summary_from_script.json')
