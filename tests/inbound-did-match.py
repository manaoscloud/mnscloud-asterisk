#!/usr/bin/env python3
"""Inbound DID resolution tries the national/E.164 forms of the called number, ranked, without
needing a database function the Asterisk principal has no grant for."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
lines = (ROOT / 'scripts' / 'install-asterisk.sh').read_text().split('\n')
start = lines.index('[AST_RESOLVE_INBOUND]')
line = next(l for l in lines[start:start + 5] if l.startswith('readsql='))
arg = "'\\${SQL_ESC(\\${ARG2})}'"
assert line.startswith('readsql=WITH inbound_raw AS (SELECT ' + arg + ' AS v)'), 'candidate CTE'
assert 'CROSS JOIN inbound_candidate cand' in line, 'candidates joined'
assert 'cand.num REGEXP r.VriPattern' in line, 'routes matched against every candidate'
assert ' ORDER BY cand.rk ASC, r.VriPriority ASC' in line, 'number as received ranks first'
assert line.count(arg) == 1, 'the called number is read once'
assert "'^[0-9]+\\$'" in line, 'dollar escaped inside the bash string'
assert 'FuncVoipPabxInboundNumberRank' not in line
print('inbound-did-match: ok')
