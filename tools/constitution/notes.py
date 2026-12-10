"""Writes constitucio/notes.json (status of the transitional provisions and the publication note) and the line about
it in constitucio/README.md, and with --commit commits them on HEAD (append-only, one commit, Kind: documentation).

    python -X utf8 tools/constitution/notes.py [--commit]

Every entry rests on the Constitution's own text as the BOPA published it (SOURCE) or on the BOPA's record of that
document (laws.csv: bulletin 24/1993, published 1993-05-03):

- Disposició transitòria primera: the extraordinary session period it opens "finalitzarà el dia 31 de desembre de
  1993", and its end dissolves the Consell General; spent on 1993-12-31 by its own terms.
- Disposició transitòria tercera: the transfers it orders are to be adopted within that same period (paragraph 1)
  and the police placed under the Government within 2 months of the entry into force (paragraph 2); spent on
  1993-12-31 by its own terms.
- Disposició transitòria segona is not listed: paragraph 1 (judges and prosecutors from the neighbouring States
  "mentre no sigui possible fer altrament") still operates, and the dates that end paragraphs 4 and 5 are not in
  the text.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
from pathlib import Path

SOURCE = 'https://bopadocuments.blob.core.windows.net/bopa-documents/005024/html/7586.html'
NOTES = {
    'status': [
        {'provision': 'Disposició transitòria primera', 'state': 'spent',
         'by': 'its own terms: the extraordinary session period "finalitzarà el dia 31 de desembre de 1993"',
         'date': '1993-12-31', 'source': SOURCE},
        {'provision': 'Disposició transitòria tercera', 'state': 'spent',
         'by': 'its own terms: transfers to be adopted within the period of the Disposició transitòria primera '
               '(ended 1993-12-31); police under the Government within 2 months of entry into force',
         'date': '1993-12-31', 'source': SOURCE},
    ],
    'notes': [
        {'provision': 'Constitució',
         'note': "Butlletí Oficial del Principat d'Andorra núm. 24 de 1993, publicat el 1993-05-03. Disposició final: "
                 "\"La Constitució entra en vigor el dia de la seva publicació en el Butlletí Oficial del Principat "
                 "d'Andorra.\" No ha estat modificada.",
         'source': SOURCE},
    ],
}
LINE = ('- `notes.json`: estat de les disposicions transitòries (la primera i la tercera, exhaurides el 1993-12-31) '
        'i nota de publicació al BOPA (núm. 24 de 1993, 1993-05-03); vegeu `tools/constitution/notes.py`.\n')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    d = Path('constitucio')
    (d / 'notes.json').write_text(json.dumps(NOTES, ensure_ascii=False, indent=2) + '\n', encoding='utf-8',
                                  newline='\n')
    rd = d / 'README.md'
    old = rd.read_text(encoding='utf-8') if rd.exists() else "# Constitució del Principat d'Andorra\n\n"
    if LINE not in old:
        rd.write_text(old + LINE, encoding='utf-8', newline='\n')
    if a.commit:
        git = lambda *x, env=None: subprocess.run(['git', *x], check=True, capture_output=True,
                                                  env=env).stdout.decode('utf-8').strip()
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        when = max(now, dt.datetime.fromisoformat(git('log', '-1', '--format=%cI')) + dt.timedelta(seconds=1))
        env = dict(os.environ, GIT_AUTHOR_NAME='Lexifina', GIT_AUTHOR_EMAIL='andorra-law@lexifina.com',
                   GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
        git('add', '--sparse', 'constitucio/notes.json', 'constitucio/README.md', 'tools/constitution/notes.py')
        msg = ('Constitució: status of the transitional provisions and the publication note\n\n'
               'constitucio/notes.json: the first and third transitional provisions are spent (1993-12-31, by\n'
               'their own terms); the second still operates in part and is not listed. Publication note: BOPA\n'
               'núm. 24 de 1993, 1993-05-03, in force that day (Disposició final); never amended.\n\n'
               'tools/constitution/notes.py recreates this commit.\n\n'
               f'Kind: documentation\nIn-force: 1993-05-03\nSource: {SOURCE}\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=andorra-law@lexifina.com', 'commit', '-q', '-m', msg,
            env=env)
        print(git('log', '-1', '--format=%H'))


if __name__ == '__main__':
    main()
