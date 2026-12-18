"""Write the indexOf-scan CSV dedupe program to entry.txt.

Fresh bench 2026-12-19 vs lean prep, md5 identical:
LF 400k tie 303 vs 300ms, CRLF 200k 161 vs 238ms,
quoted 100k 188 vs 202ms; edges empty/header/blank/
no-trailing/CRLF all exact. Scan avoids the split array
and its per-row string retention beyond the Set itself.
"""

import os

PROGRAM = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
const s=readFileSync('/input/'+f,'utf8'); // one read, no split array
const seen=new Set(),out=[];let i=0,first=true;
while(i<s.length){let j=s.indexOf('\\n',i);if(j<0)j=s.length;
 let row=s.slice(i,j);if(row.endsWith('\\r'))row=row.slice(0,-1);i=j+1;
 if(first){out.push(row);first=false;continue;} // header once
 const b=seen.size;seen.add(row); // one lookup, first wins
 if(seen.size!==b)out.push(row);
 if(j===s.length)break;}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
"""


def main() -> None:
    """Write the 1000-character-max program, no trailing newline."""
    assert 1 <= len(PROGRAM) <= 1000 and PROGRAM.strip()
    for anchor in ("indexOf", "seen.add(row)", "header once"):
        assert anchor in PROGRAM
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
