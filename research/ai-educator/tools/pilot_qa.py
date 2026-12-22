#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Step 4.3: show pilot pairs without scores, and record the owner's answers.

  python3 -I research/ai-educator/tools/pilot_qa.py show            all unanswered pairs
  python3 -I research/ai-educator/tools/pilot_qa.py answer P01 same ["note"]
  python3 -I research/ai-educator/tools/pilot_qa.py status
Answers: same | different | unsure. An answer already recorded is not overwritten
unless --replace is given (the earlier value is then kept in the note column).
"""
import csv, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = os.path.join(ROOT, 'out', 'pilot-pairs.csv')


def load():
    with open(PAIRS, encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        return rd.fieldnames, list(rd)


def main():
    cmd = sys.argv[1]
    cols, rows = load()
    if cmd == 'show':
        with open(os.path.join(ROOT, 'out', 'pilot-items-th.csv'), encoding='utf-8', newline='') as f:
            th = {r['item_id']: r for r in csv.DictReader(f)}
        for r in rows:
            if r['owner_answer'].strip():
                continue
            print('== %s' % r['pilot_id'])
            for k in ('item_a', 'item_b'):
                t = th[r[k]]
                print('  %s | %s | %s | %s | %s' % (t['framework_id'], t['group_th'], t['name_th'], t['name_orig'], t['gloss_th']))
    elif cmd == 'answer':
        pid, ans = sys.argv[2], sys.argv[3]
        args = [a for a in sys.argv[4:] if a != '--replace']
        note = args[0] if args else ''
        if ans not in ('same', 'different', 'unsure'):
            sys.exit('answer must be same, different or unsure')
        hit = [r for r in rows if r['pilot_id'] == pid]
        if len(hit) != 1:
            sys.exit('unknown pilot id %s' % pid)
        r = hit[0]
        if r['owner_answer'].strip():
            if '--replace' not in sys.argv:
                sys.exit('%s already answered (%s); use --replace' % (pid, r['owner_answer']))
            note = ('replaced earlier answer %s of %s. ' % (r['owner_answer'], r['answered'])) + note
        r['owner_answer'], r['answered'], r['note'] = ans, time.strftime('%Y-%m-%dT%H:%M:%S%z'), note
        tmp = PAIRS + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        os.replace(tmp, PAIRS)
        done = sum(1 for x in rows if x['owner_answer'].strip())
        print('%s = %s | answered %d of %d' % (pid, ans, done, len(rows)))
    elif cmd == 'status':
        c = {}
        for r in rows:
            c[r['owner_answer'] or 'unanswered'] = c.get(r['owner_answer'] or 'unanswered', 0) + 1
        print(c)


if __name__ == '__main__':
    main()
