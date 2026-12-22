#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Export the subagent reports of Step 3 from the session record into appendix C.

Usage: python3 -I research/ai-educator/tools/export_session_records.py <session.jsonl> <out.md>
The session record is read as data only.
"""
import json, re, sys

NAMES = {
    'a2cd16892daa0618b': 'กลุ่มนักศึกษาครู: INSAARD26, PINGMUANG26, MAILSPT26, GAILPT26',
    'acb37e2e39435e221': 'AILIT26, SAIL26',
    'a9f3a103a5e757195': 'แหล่งที่เก็บข้อความไม่ได้: ISTE24, EDUCAUSE24, TPQIAI, DP24',
    'a5ea2ee973a96b121': 'กลุ่มครู: TAICS24, YOON26, ZOU25, TGAIC25',
    'aa2599190ba13461f': 'กลุ่มอุดมศึกษา: GAICSTR25, UZHETH25, TEDU-AIL26, AILLF26',
    'a2bf509914aef88bc': 'กลุ่มผู้บริหาร: GHAMRAWI25, DEMATTHEWS26, IJEM26',
    'a599eca007d15dd8d': 'กลุ่ม UNESCO: UNESCO-T, UNESCO-S, UNESCO-CS22',
}
HEAD = (
    '# ภาคผนวก ค: รายงานของผู้ช่วยย่อยในขั้นที่ 3 (ตามตัวอักษร)\n\n'
    'คัดจากบันทึกเซสชันด้วยสคริปต์ `research/ai-educator/tools/export_session_records.py` '
    'ไม่ได้แก้ไขถ้อยคำ (ตัดเฉพาะการเยื้องบรรทัดที่ระบบเติม)\n\n'
    'เป็นรายงานของโมเดล ไม่ใช่ข้อเท็จจริงที่ตรวจแล้วทุกข้อ: สิ่งที่ Claude ตรวจซ้ำเองระบุไว้ในบท `02-extraction.md`\n\n'
    'ข้อควรรู้: รายงานของชุด AILIT26/SAIL26 บรรยายการสกัด SAIL26 แบบ 116 ข้อ ซึ่งถูกถอนและแทนด้วยระดับ key idea 29 รายการ; '
    'รายงานของชุด ISTE24 บรรยายแหล่งที่เจ้าของงานลดเป็นแหล่งอ้างอิงภายหลัง\n'
)


def texts(c):
    if isinstance(c, str):
        yield c
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict):
                if b.get('type') == 'text':
                    yield b.get('text', '')
                elif b.get('type') == 'tool_result':
                    yield from texts(b.get('content'))


def main():
    src, out = sys.argv[1], sys.argv[2]
    reps = {}
    pat = re.compile(r'<agent-message from="([0-9a-f]+)">\s*\[Subagent hand-back\].*?The report follows:\n(.*?)</agent-message>', re.S)
    for line in open(src, encoding='utf-8'):
        try:
            o = json.loads(line)
        except Exception:
            continue
        m = o.get('message') or {}
        for t in texts(m.get('content')):
            for mm in pat.finditer(t):
                reps.setdefault(mm.group(1), (o.get('timestamp', ''), mm.group(2)))
    with open(out, 'w', encoding='utf-8') as f:
        f.write(HEAD)
        for n, (k, (ts, r)) in enumerate(reps.items(), 1):
            body = '\n'.join(l[2:] if l.startswith('  ') else l for l in r.split('\n')).strip()
            f.write('\n## ค.%d %s\n\nเวลาที่ได้รับ (UTC): %s\n\n````text\n%s\n````\n' % (n, NAMES.get(k, k), ts, body))
    print('reports', len(reps), [len(v[1]) for v in reps.values()])


if __name__ == '__main__':
    main()
