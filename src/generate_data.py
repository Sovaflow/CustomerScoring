"""Generate fully artificial benchmark rows; never derived from real customers."""
import csv
import random
from pathlib import Path


def generate(path='data/synthetic_customers.csv', n=240, seed=42):
    rng = random.Random(seed)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    columns = ['customer_id', 'purchase_count_12m', 'revenue_12m', 'days_since_purchase',
               'subscription_active', 'subscription_months', 'emails_sent_90d',
               'emails_opened_90d', 'emails_clicked_90d', 'churned']
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for i in range(n):
            purchases = rng.choices([0,1,2,4,8,14], [20,22,24,17,12,5])[0]
            sent = rng.choice([0,0,0,4,8,12,20])
            opens = rng.randint(0,sent) if sent else 0
            clicks = rng.randint(0,opens) if opens else 0
            months = rng.choice([0,0,0,3,8,18,36])
            writer.writerow({'customer_id': f'C{i+1:04d}', 'purchase_count_12m': purchases,
                             'revenue_12m': round(sum(rng.uniform(20,250) for _ in range(purchases)), 2),
                             'days_since_purchase': rng.randint(1,1500) if purchases else 9999,
                             'subscription_active': int(months>0 and rng.random()>.25),
                             'subscription_months': months, 'emails_sent_90d': sent,
                             'emails_opened_90d': opens, 'emails_clicked_90d': clicks,
                             'churned': int(rng.random()<.08)})


if __name__ == '__main__':
    generate()
