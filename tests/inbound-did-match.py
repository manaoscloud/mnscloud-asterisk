#!/usr/bin/env python3
"""Inbound DID resolution must rank national/E.164 forms of the called number."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
text = (ROOT / 'scripts' / 'install-asterisk.sh').read_text()
lines = text.split('\n')
start = lines.index('[AST_RESOLVE_INBOUND]')
line = next(l for l in lines[start:start + 5] if l.startswith('readsql='))
rank = "FuncVoipPabxInboundNumberRank('\\${SQL_ESC(\\${ARG2})}', r.VriPattern)"
where, order = line.split(' WHERE ', 1)[1].split(' ORDER BY ', 1)
assert rank + ' IS NOT NULL' in where, 'WHERE must use the rank function'
assert order.startswith(rank + ' ASC, r.VriPriority ASC'), 'ORDER BY must rank first'
assert 'REGEXP r.VriPattern' not in line, 'plain REGEXP on VriPattern is back'
print('inbound-did-match: ok')
