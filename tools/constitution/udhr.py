"""Adds the Universal Declaration of Human Rights to the andorra-law repository as a reference text that the
Constitution declares in force (append-only: one new commit on top of the current branch).

Run from the repository root, with standard-library Python 3.10 or later and poppler's `pdftotext`:

    python -X utf8 tools/constitution/udhr.py --src DIR            # write the files
    python -X utf8 tools/constitution/udhr.py --src DIR --commit   # ... and commit them on HEAD

Article 5 of the Constitution (constitucio/article-005.md): "La Declaració Universal dels Drets Humans és vigent a
Andorra." The Declaration was proclaimed by the United Nations General Assembly; it is held here as the text the
Constitution names, not as a text published in the BOPA.

1. Fetches into DIR (unless already there) the United Nations' own edition of the Declaration (SOURCE, English:
   Catalan is not an official language of the United Nations) and checks its sha256. Extracts the text with
   `pdftotext`.
2. Drops the booklet's page furniture (running heads "UNITED NATIONS" and "| Universal Declaration of Human
   Rights |", page numbers, the article numbers printed as large figures, soft hyphens) and the foreword before
   the Preamble. The Preamble runs from "Whereas recognition" to the proclamation, whose three display lines are
   joined; then come the 30 articles, each opened by the word "Article" in the booklet, numbered in order.
3. Checks: 30 articles; each article's opening words match OPENINGS; the words written equal the booklet's words
   from the Preamble to the end, furniture removed, in order, with nothing left over or added.
4. Writes international/universal-declaration-of-human-rights/ in the repository's layout (preamble.md,
   article-001.md ... article-030.md, index.txt, README.md). --commit makes one commit authored by the General
   Assembly and dated 1970-01-01 noon UTC (proclaimed by resolution 217 A (III) on 1948-12-10, before 1970; the
   true date is in the trailers); committer Lexifina, dated now, never earlier than HEAD's committer date.
"""
import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

SOURCE = 'https://www.un.org/en/udhrbook/pdf/udhr_booklet_en_web.pdf'
SHA256 = 'a9182e4a37aaf7bbba55895945c0d374d6d9dbb15710f4f268278a8950bf2d4a'
FOLDER = Path('international/universal-declaration-of-human-rights')
FURNITURE = re.compile(r'^(UNITED NATIONS|\| Universal Declaration of Human Rights \||Universal Declaration of Human '
                       r'Rights|Preamble|\d{1,2}|[ivx]+)$')
OPENINGS = {1: 'All human beings', 2: 'Everyone is entitled to all', 3: 'Everyone has the right to life',
            4: 'No one shall be held in slavery', 5: 'No one shall be subjected to torture',
            6: 'Everyone has the right to recognition', 7: 'All are equal before the law',
            8: 'Everyone has the right to an effective', 9: 'No one shall be subjected to arbitrary arrest',
            10: 'Everyone is entitled in full equality', 11: '(1) Everyone charged', 12: 'No one shall be subjected',
            13: '(1) Everyone has the right to freedom of movement', 14: '(1) Everyone has the right to seek',
            15: '(1) Everyone has the right to a nationality', 16: '(1) Men and women of full age',
            17: '(1) Everyone has the right to own property', 18: 'Everyone has the right to freedom of thought',
            19: 'Everyone has the right to freedom of opinion', 20: '(1) Everyone has the right to freedom of peaceful',
            21: '(1) Everyone has the right to take part', 22: 'Everyone, as a member of society',
            23: '(1) Everyone has the right to work', 24: 'Everyone has the right to rest',
            25: '(1) Everyone has the right to a standard', 26: '(1) Everyone has the right to education',
            27: '(1) Everyone has the right freely to participate', 28: 'Everyone is entitled to a social',
            29: '(1) Everyone has duties', 30: 'Nothing in this Declaration'}
WORD = re.compile(r'\w+')
README = """# Universal Declaration of Human Rights

Declaració Universal dels Drets Humans, proclamada per l'Assemblea General de les Nacions Unides en la resolució
217 A (III) del 10 de desembre de 1948.

- Text de referència: l'article 5 de la Constitució ([`constitucio/article-005.md`](../../constitucio/article-005.md))
  declara: "La Declaració Universal dels Drets Humans és vigent a Andorra." No és un text publicat al BOPA.
- Llengua: anglès, llengua oficial de les Nacions Unides (el català no ho és).
- Font: edició de les Nacions Unides, <{source}> (consultada el 2026-12-10); sha256 del PDF: `{sha}`.
- Preàmbul i 30 articles, un fitxer per article; el text és el de l'edició, sense les capçaleres ni els números de pàgina.
- Data del commit: 1970-01-01 (data anterior al 1970); la data real, 1948-12-10, consta al commit.
- Reproduir: `python -X utf8 tools/constitution/udhr.py --src DIR --commit` (vegeu el docstring).
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    pdf = a.src / 'udhr-en.pdf'
    if not pdf.exists():
        a.src.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(SOURCE, headers={'User-Agent': 'Mozilla/5.0'})
        pdf.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA256:
        sys.exit(f'{pdf}: sha256 differs from {SHA256}')
    text = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True).stdout.decode('utf-8')
    text = text.replace('­', '').replace('\f', '\n')
    lines = [l.strip() for l in text[text.index('Whereas recognition'):].split('\n')]
    kept = [l for l in lines if l and not FURNITURE.match(l)]
    parts = [[]]
    for l in kept:
        if l == 'Article':
            parts.append([])
        else:
            parts[-1].append(l)
    pre, arts = parts[0], parts[1:]
    if len(arts) != 30:
        sys.exit(f'{len(arts)} articles, not 30')
    i = pre.index('Now, therefore, The General Assembly')
    pre[i:i + 4] = [' '.join(pre[i:i + 4])]
    for n, body in enumerate(arts, 1):
        if not body[0].startswith(OPENINGS[n]):
            sys.exit(f'Article {n} opens "{body[0][:40]}"')
    files = {'preamble.md': '# Preamble\n' + '\n'.join(pre) + '\n'}
    for n, body in enumerate(arts, 1):
        files[f'article-{n:03d}.md'] = f'# Article {n}\n' + '\n'.join(body) + '\n'
    got = [w for t in files.values() for w in WORD.findall(t.split('\n', 1)[1])]  # without the '# ...' headings
    want = [w for w in WORD.findall('\n'.join(kept)) if w != 'Article']
    if got != want:
        sys.exit('the words written differ from the booklet\'s')
    files['index.txt'] = ''.join(f'{name}\n' for name in files)
    files['README.md'] = README.format(source=SOURCE, sha=SHA256)
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, t in files.items():
        (FOLDER / name).write_text(t, encoding='utf-8', newline='\n')
    print(f'preamble + {len(arts)} articles; {len(got)}/{len(want)} words match the booklet')

    if a.commit:
        git = lambda *x, env=None: subprocess.run(['git', *x], check=True, capture_output=True,
                                                  env=env).stdout.decode('utf-8').strip()
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        when = max(now, dt.datetime.fromisoformat(git('log', '-1', '--format=%cI')) + dt.timedelta(seconds=1))
        env = dict(os.environ, GIT_AUTHOR_NAME='United Nations General Assembly',
                   GIT_AUTHOR_EMAIL='resolution-217-a-iii-1948-12-10@un-org.invalid',
                   GIT_AUTHOR_DATE='1970-01-01T12:00:00+00:00', GIT_COMMITTER_DATE=when.isoformat())
        git('add', '--sparse', str(FOLDER), 'tools/constitution/udhr.py')
        msg = ('Universal Declaration of Human Rights: reference text named by Article 5 of the Constitution\n\n'
               'Article 5 of the Constitution: "La Declaració Universal dels Drets Humans és vigent a Andorra."\n'
               'The Declaration was proclaimed by the United Nations General Assembly in resolution 217 A (III)\n'
               'of 10 December 1948. The Preamble and 30 articles, one file each, from the United Nations\'\n'
               'English edition, under international/universal-declaration-of-human-rights/. Dated 1970-01-01:\n'
               'proclaimed before 1970.\n\n'
               'tools/constitution/udhr.py recreates this commit.\n\n'
               'Kind: reference\nIn-force: 1948-12-10\nAdopted: 1948-12-10\n'
               'Named-by: constitucio/article-005.md\n'
               f'Source: {SOURCE}\nSource-sha256: {SHA256}\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=andorra-law@lexifina.com', 'commit', '-q', '-m', msg,
            env=env)
        print(git('log', '-1', '--format=%H'))


if __name__ == '__main__':
    main()
