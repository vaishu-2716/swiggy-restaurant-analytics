import sys
sys.path.insert(0, ".")
from pathlib import Path
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean

def cuisine_table(t):
    g = t.groupby('cuisine')
    return pd.DataFrame({'restaurants':g['monthly_orders'].count(),
                         'total_orders':g['monthly_orders'].sum(),
                         'mean_orders':g['monthly_orders'].mean(),
                         'mean_rating':g['rating'].mean()}).sort_values('total_orders', ascending=False)

def main():
    t, _, _ = clean()
    c = cuisine_table(t)
    g = t.groupby('price_tier')
    tiers = pd.DataFrame({'restaurants':g['monthly_orders'].count(), 'total_orders':g['monthly_orders'].sum(),
                          'mean_orders':g['monthly_orders'].mean()}).sort_values('mean_orders', ascending=False)
    t['cell'] = t.cuisine + ' | ' + t.price_tier
    g = t.groupby('cell')['monthly_orders']
    cells = pd.DataFrame({'restaurants':g.count(), 'mean_orders':g.mean()})
    cells = cells[cells.restaurants>=10].sort_values('mean_orders', ascending=False)
    c.to_csv('outputs/part_b_cuisine_table.csv', index_label='cuisine', float_format='%.4f')
    tiers.to_csv('outputs/part_b_tier_table.csv', index_label='price_tier', float_format='%.4f')
    cells.to_csv('outputs/part_b_cell_table.csv', index_label='cell', float_format='%.4f')
    cm = c.sort_values('mean_orders', ascending=False)
    r = {'top_cuisine_by_total_orders':c.index[0], 'top_cuisine_total_orders':int(c.iloc[0].total_orders),
         'top_cuisine_by_mean_orders':cm.index[0], 'top_cuisine_mean_orders':cm.iloc[0].mean_orders,
         'top_price_tier_by_mean_orders':tiers.index[0]}
    for tier in ['Budget','Mid','Premium','Luxe']:
        r['mean_orders_'+tier] = tiers.loc[tier,'mean_orders']
    r.update(cells_with_10_or_more=len(cells), best_cell=cells.index[0], best_cell_mean_orders=cells.iloc[0].mean_orders)
    for n, a, b in [(1,t[t.price_tier=='Premium'],t[t.price_tier=='Mid']),
                     (2,t[t.cuisine=='Pizza'],t[t.cuisine=='Mughlai'])]:
        ma,mb,stat,df,p = welch_test(a.monthly_orders,b.monthly_orders)
        for k,v in [('mean_a',ma),('mean_b',mb),('t',stat),('df',df),('p_one_tail',p),('reject_h0',p<0.05)]:
            r[f'test{n}_{k}'] = v
    Path('outputs/part_b_results.txt').write_text(''.join(f'{k} = {fmt(v)}\n' for k,v in r.items()))

if __name__ == '__main__':
    main()
