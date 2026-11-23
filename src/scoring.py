"""Standalone synthetic customer scoring demonstration; not production code."""
import csv
import json
from collections import Counter
from pathlib import Path


def level(score):
    return 'High' if score >= 7 else 'Medium' if score >= 4 else 'Low'


def clamp(value):
    return max(1, min(10, int(round(value))))


def score_customer(row):
    purchases = int(row['purchase_count_12m'])
    revenue = float(row['revenue_12m'])
    subscription_months = int(row['subscription_months'])
    active = int(row['subscription_active'])
    email_sent = int(row['emails_sent_90d'])
    email_open = int(row['emails_opened_90d'])
    email_click = int(row['emails_clicked_90d'])
    churned = int(row['churned'])
    purchase_recency = int(row['days_since_purchase'])

    # Illustrative portfolio rules, not original production thresholds.
    if purchases == 0 and email_sent == 0:
        status = 'No_Activity'
    elif purchases == 0:
        status = 'No_Purchase'
    elif email_sent == 0:
        status = 'No_Email'
    else:
        status = 'Full_Data'

    value_score = clamp(1 + min(4, revenue / 250) + min(3, purchases / 2) + min(2, subscription_months / 12))
    loyalty_score = clamp(1 + (3 if active else 0) + min(3, subscription_months / 12) + (2 if purchase_recency <= 180 else 0) - (3 if churned else 0))
    open_rate = email_open / email_sent if email_sent else None
    click_rate = email_click / email_sent if email_sent else None
    engagement_score = clamp(1 + 5 * (open_rate or 0) + 4 * (click_rate or 0)) if email_sent else None
    v, l, e = level(value_score), level(loyalty_score), level(engagement_score) if engagement_score is not None else None

    # Channel availability and no-purchase are distinguished from behavioral scoring.
    if churned:
        segment = 'Churned'
    elif status == 'No_Activity':
        segment = 'No_Activity'
    elif status == 'No_Purchase':
        segment = 'Prospect'
    elif status == 'No_Email':
        segment = 'No_Email_Reach'
    elif v == 'High' and l == 'Low':
        segment = 'High_Value_At_Risk'
    elif l == 'Low':
        segment = 'At_Risk_Low_Return'
    elif l == 'High' and e == 'Low':
        segment = 'Passive_Loyal'
    elif e == 'High' and l != 'Low' and v != 'High':
        segment = 'Growth_Potential'
    elif e == 'High' and l == 'High' and v == 'High':
        segment = 'Key_Growth'
    elif l == 'High' and v == 'High' and e == 'Medium':
        segment = 'Key_Growth'
    elif e == 'Low' and l == 'Medium':
        segment = 'Low_Priority'
    elif v == 'Low' and e == 'Medium' and l == 'Medium':
        segment = 'Low_Priority'
    else:
        segment = 'Stable'
    return {**row, 'data_status': status, 'value_score': value_score,
            'loyalty_score': loyalty_score, 'engagement_score': engagement_score if engagement_score is not None else '',
            'value_level': v, 'loyalty_level': l, 'engagement_level': e or 'Unavailable',
            'customer_segment': segment}


def run(source='data/synthetic_customers.csv', destination='outputs'):
    with open(source, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if len({r['customer_id'] for r in rows}) != len(rows):
        raise ValueError('customer_id must be unique')
    results = [score_customer(row) for row in rows]
    Path(destination).mkdir(parents=True, exist_ok=True)
    with open(Path(destination) / 'customer_scores.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    report = {'records': len(results), 'data_status': dict(Counter(r['data_status'] for r in results)),
              'segments': dict(Counter(r['customer_segment'] for r in results))}
    (Path(destination) / 'summary.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    return report


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
