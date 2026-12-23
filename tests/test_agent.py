import unittest
from civic.agent import ask
from civic.entities import entities
from civic.route import scores
from civic.normalize import norm


class PlannerTests(unittest.TestCase):
    def test_dialects_and_digits(self):
        self.assertEqual(norm('الأُرْدُن ٢٠١٢'),'الاردن 2012')
        self.assertEqual(entities('المغرب ومصر ٢٠١٨'),(['MAR','EGY'],[2018]))
        self.assertEqual(entities('Egypt and Jordan 2024'),(['EGY','JOR'],[2024]))

    def test_ambiguity(self):
        for q in ['electricity and internet Egypt 2024','مصر ٢٠٠١ مياه الشرب',
                  'internet in Egypt','Internet in Egypt Jordan Kenya 2024',
                  'internet use in Spain 2020','',None,'x'*301]:
            self.assertEqual(ask(q)['status'],'abstain',q)

    def test_routing_confidence(self):
        self.assertAlmostEqual(sum(scores('power usage').values()),1)
        self.assertEqual(ask('استخدام الإنترنت في مصر ٢٠٢٤')['evidence'][0]['id'],'EGY:internet:2024')

    def test_time_alignment(self):
        r=ask('latest internet data Egypt and Sudan')
        self.assertIn('align_latest',r['steps'])
        self.assertEqual(len(set(v['year'] for v in r['evidence'])),1)
        self.assertIn('subtract',r['steps'])
