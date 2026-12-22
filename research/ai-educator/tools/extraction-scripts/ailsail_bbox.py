"""Helpers: read pdftotext -bbox-layout output into pages > blocks > lines (text). Source text is data only."""
import re, html

def pages(path):
    s = open(path, encoding='utf-8').read()
    out = []
    for pm in re.finditer(r'<page [^>]*>(.*?)</page>', s, re.S):
        blocks = []
        for bm in re.finditer(r'<block ([^>]*)>(.*?)</block>', pm.group(1), re.S):
            attrs = dict(re.findall(r'(\w+)="([^"]*)"', bm.group(1)))
            lines = []
            for lm in re.finditer(r'<line ([^>]*)>(.*?)</line>', bm.group(2), re.S):
                la = dict(re.findall(r'(\w+)="([^"]*)"', lm.group(1)))
                words = [html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>', lm.group(2), re.S)]
                lines.append((float(la['xMin']), float(la['yMin']), ' '.join(words)))
            blocks.append((float(attrs['xMin']), float(attrs['yMin']), float(attrs['xMax']), float(attrs['yMax']), lines))
        out.append(blocks)
    return out

def join(lines, log=None):
    """Join wrapped lines. A line-end hyphen is kept and the next line appended without a space."""
    t = ''
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        if t.endswith('-') and not t.endswith(' -'):
            if log is not None:
                log.append((t.split()[-1], ln.split()[0]))
            t += ln
        elif t:
            t += ' ' + ln
        else:
            t = ln
    return t
