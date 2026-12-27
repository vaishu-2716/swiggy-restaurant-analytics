import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import fmt
from part_a import clean
from part_b import cuisine_table

def main():
    t, _, _ = clean()
    c = cuisine_table(t)
    z = c[['mean_orders','mean_rating','restaurants']].copy()
    for col in z.columns:
        z[col] = (z[col]-z[col].mean()) / z[col].std()
    z.columns = ['z_mean_orders','z_mean_rating','z_restaurants']
    z['score'] = .50*z.z_mean_orders + .30*z.z_mean_rating - .20*z.z_restaurants
    z = z.sort_values('score',ascending=False)
    z.to_csv('outputs/part_c_scores.csv',index_label='cuisine',float_format='%.4f')
    picks = list(z.index[:3])
    r = {f'pick_{i+1}':v for i,v in enumerate(picks)}
    for i in range(3): r[f'pick_{i+1}_score'] = z.iloc[i].score
    alternatives = []
    for name, (a,b,d) in {'demand':(.70,.20,-.10),'quality':(.30,.50,-.20),'headroom':(.40,.20,-.40)}.items():
        s = a*z.z_mean_orders + b*z.z_mean_rating + d*z.z_restaurants
        top = list(s.sort_values(ascending=False).index[:3])
        alternatives.append(top)
        r['top3_'+name] = '; '.join(top)
    stable = [p for p in picks if all(p in alt for alt in alternatives)]
    r['stable_in_all_four'] = '; '.join(stable) if stable else 'none'
    r['count_stable_in_all_four'] = len(stable)
    Path('outputs/part_c_results.txt').write_text(''.join(f'{k} = {fmt(v)}\n' for k,v in r.items()))

if __name__ == '__main__':
    main()
