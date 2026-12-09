#!/usr/bin/env python3
"""Dependency-free lexical audit; not an ATS emulator."""
import argparse
import json
import re
from pathlib import Path


def audit(text, requirements=None):
    sections = {
        'experience': r'(?im)^\s*(?:professional experience|work experience|experience|experiência(?: profissional)?)\s*:?\s*$',
        'skills': r'(?im)^\s*(?:technical skills|skills|competências(?: técnicas)?|habilidades(?: técnicas)?)\s*:?\s*$',
        'education': r'(?im)^\s*(?:education|formação(?: acadêmica)?)\s*:?\s*$'
    }
    out = {'scope': 'Lexical checks only; not an ATS score or evidence verification.',
           'characters': len(text),
           'sections': {k: bool(re.search(v, text)) for k,v in sections.items()},
           'email_present': bool(re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', text)),
           'replacement_characters': text.count('\ufffd'),
           'possible_placeholders': re.findall(r'\[[^\]\n]{1,100}\]|\b(?:TODO|TBD|XXX)\b', text)}
    if requirements is not None:
        if not isinstance(requirements, list) or any(not isinstance(x,str) or not x.strip() for x in requirements):
            raise ValueError('Requirements must be a JSON array of nonempty strings.')
        terms = list(dict.fromkeys(x.strip().casefold() for x in requirements))
        hits = {t: bool(re.search(r'(?<![\w])'+re.escape(t)+r'(?![\w])',text.casefold())) for t in terms}
        out['literal_keyword_matches'] = hits
        out['matched_count'] = sum(hits.values())
        out['requirement_count'] = len(terms)
        out['literal_coverage_percent'] = round(100*sum(hits.values())/len(terms),1) if terms else None
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('resume',type=Path,help='UTF-8 plain text resume')
    p.add_argument('--requirements',type=Path,help='JSON array of keyword strings')
    a=p.parse_args()
    try:
        req=json.loads(a.requirements.read_text(encoding='utf-8-sig')) if a.requirements else None
        result=audit(a.resume.read_text(encoding='utf-8-sig'),req)
    except (OSError,ValueError) as e:
        p.error(str(e))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
