"""اختلاف تعداد قطعه‌های پیش‌نویس با مبدأ را یکجا نشان می‌دهد: python3 tools/count_segments.py private/dXXXX.json"""
import json,sys
cat={e['id']:e for e in json.load(open('private/catalog.json'))['entries']}
d=json.load(open(sys.argv[1]))
for k,v in d['entries'].items():
    n=sum(1 for t in cat[k]['source_tokens'] if t['type']=='text')
    if n!=len(v['texts']): print(k,len(v['texts']),n)
