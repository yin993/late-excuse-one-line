# One Line: The Funniest Excuse for Being Late

Entry for the make.fun bounty
`u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64`.

`main.py` (Python 3, standard library only, deterministic, offline)
writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), atomically via a temp file and
`os.replace`.
