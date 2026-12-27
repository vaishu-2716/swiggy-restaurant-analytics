import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ['Mumbai','Delhi','Bengaluru','Hyderabad','Chennai','Kolkata','Pune','Ahmedabad']

def city_name(s):
    s = s.strip().lower()
    return {'bangalore':'Bengaluru','new delhi':'Delhi','bombay':'Mumbai',
            'calcutta':'Kolkata','madras':'Chennai'}.get(s, s.title())

def cuisine_name(s):
    return s.strip().lower().replace('-', ' ').replace('fastfood','fast food').title()

def chain_flag(s):
    return int(s.strip().lower() in ('yes','y'))

def price_tier(p):
    if p < 300: return 'Budget'
    if p < 600: return 'Mid'
    if p < 1000: return 'Premium'
    return 'Luxe'

def clean():
    raw = load_csv('data/restaurants_raw.csv')
    df = drop_exact_duplicates(raw).copy()
    r = {'raw_rows':len(raw), 'duplicate_rows':len(raw)-len(df), 'rows_after_dedupe':len(df),
         'blank_rating':int(df.rating.isna().sum()), 'impossible_rating':int((df.rating>5).sum()),
         'impossible_price':int((df.price_for_two>3000).sum()), 'negative_orders':int((df.monthly_orders<0).sum()),
         'distinct_city_spellings_before':count_distinct(df.city),
         'distinct_cuisine_spellings_before':count_distinct(df.cuisine)}
    # Extra diagnostic for the data dictionary, not an extra results key.
    chain_defects = int((~df.is_chain.isin(['Yes','No'])).sum())
    df['city'] = df.city.map(city_name)
    df['cuisine'] = df.cuisine.map(cuisine_name)
    df['is_chain'] = df.is_chain.map(chain_flag)
    r['distinct_city_after'] = count_distinct(df.city)
    r['distinct_cuisine_after'] = count_distinct(df.cuisine)
    mr = df.loc[df.rating<=5,'rating'].median()
    mp = df.loc[df.price_for_two<=3000,'price_for_two'].median()
    mo = df.loc[df.monthly_orders>=0,'monthly_orders'].median()
    r.update(median_valid_rating=mr, median_valid_price=mp, median_valid_orders=mo)
    df.loc[df.rating>5,'rating'] = mr
    df.loc[df.price_for_two>3000,'price_for_two'] = mp
    df.loc[df.monthly_orders<0,'monthly_orders'] = mo
    mean = df.rating.mean()
    r['mean_rating_observed'] = mean
    df['rating'] = df.rating.fillna(mean)
    t = df[df.city.isin(TIER1)].copy()
    r['tier1_rows'] = len(t)
    r['tier2_rows_excluded'] = len(df)-len(t)
    t['price_tier'] = t.price_for_two.map(price_tier)
    r['chain_restaurants'] = int(t.is_chain.sum())
    for tier in ['Budget','Mid','Premium','Luxe']:
        r['tier_'+tier] = int((t.price_tier==tier).sum())
    r['total_monthly_orders'] = int(t.monthly_orders.sum())
    r['mean_monthly_orders'] = t.monthly_orders.mean()
    r['mean_rating_clean'] = t.rating.mean()
    return t, r, chain_defects

def main():
    raw = load_csv('data/restaurants_raw.csv')
    fp = (f'restaurants_raw.csv rows = {len(raw)}\n'
          f'sum of monthly_orders = {int(raw.monthly_orders.sum())}\n'
          f'sum of price_for_two = {int(raw.price_for_two.sum())}\n')
    Path('outputs').mkdir(exist_ok=True)
    Path('outputs/fingerprint.txt').write_text(fp)
    print(fp, end='')
    _, r, chain_defects = clean()
    Path('outputs/chain_diagnostic.txt').write_text(f'nonstandard_is_chain = {chain_defects}\n')
    Path('outputs/part_a_results.txt').write_text(''.join(f'{k} = {fmt(v)}\n' for k,v in r.items()))

if __name__ == '__main__':
    main()
