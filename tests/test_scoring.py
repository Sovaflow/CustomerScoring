import unittest
from src.scoring import score_customer, level

class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(customer_id='C1', purchase_count_12m='3', revenue_12m='600',
                        days_since_purchase='30', subscription_active='1', subscription_months='24',
                        emails_sent_90d='10', emails_opened_90d='6', emails_clicked_90d='2', churned='0')

    def test_score_range(self):
        out = score_customer(self.row)
        self.assertTrue(all(1 <= out[k] <= 10 for k in ['value_score','loyalty_score','engagement_score']))

    def test_no_email_separate_from_low_engagement(self):
        self.row.update(emails_sent_90d='0', emails_opened_90d='0', emails_clicked_90d='0')
        out = score_customer(self.row)
        self.assertEqual(out['data_status'], 'No_Email')
        self.assertEqual(out['customer_segment'], 'No_Email_Reach')
        self.assertEqual(out['engagement_score'], '')

    def test_churn_override(self):
        self.row['churned'] = '1'
        self.assertEqual(score_customer(self.row)['customer_segment'], 'Churned')

    def test_levels(self):
        self.assertEqual([level(v) for v in [2,5,8]], ['Low','Medium','High'])

if __name__ == '__main__': unittest.main()
