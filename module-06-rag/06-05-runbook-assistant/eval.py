# eval.py: run the test set and let a second model grade each answer
import json, yaml
from llm import chat
from ask import answer

JUDGE = ('You grade answers from an on-call assistant. Reply ONLY with JSON: '
         '{"pass": true or false, "reason": "one sentence"}. '
         'Pass only if the answer contains the expected facts and invents nothing. '
         'If the expected behaviour is a refusal, pass only if the answer says it could not find this in the runbooks.')

cases = yaml.safe_load(open('eval-set.yaml'))
passed = 0
for c in cases:
    ans = answer(c['question'])
    expected = 'a refusal' if c.get('must_refuse') else ', '.join(c['must_mention'])
    verdict = json.loads(chat(JUDGE, f"Question: {c['question']}\nExpected: {expected}\nAnswer: {ans}"))
    passed += bool(verdict['pass'])
    print('PASS' if verdict['pass'] else 'FAIL', '|', c['question'], '|', verdict['reason'])
print(f'Score: {passed}/{len(cases)}')
