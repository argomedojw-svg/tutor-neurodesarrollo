# v3: capítulo desde blocks.json del lector corregido, conservando los ids de sección del tutor
import json, re, html, sys
esc=lambda s: html.escape(s, quote=False)
B=json.load(open('lec/blocks.json'))['blocks']
old=json.load(open('chapter_v2.json'))
starts={s['line']:s for s in old['secs']}
SKIP={3,435,869}
secs=[];cur=None
for b in B:
    L=b['lines'][0]
    if b['t']=='h':
        if L in SKIP: continue
        if L in starts:
            o=starts[L]; cur={'id':o['id'],'g':o['g'],'t':b['x'],'line':L,'h':[]}; secs.append(cur); continue
        cur['h'].append(f'<h4 class="sub" data-l="{L}">{esc(b["x"])}</h4>'); continue
    if cur is None: continue
    if b['t']=='img': continue
    if b['t']=='code': cur['h'].append(f'<p class="code" data-l="{L}">{esc(b["x"])}</p>'); continue
    if b['t']=='table':
        rows=b['rows']; head=''.join(f'<th>{esc(c)}</th>' for c in rows[0])
        body=''.join('<tr>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for r in rows[1:])
        cur['h'].append(f'<figure class="tbl" data-l="{L}"><figcaption>{esc(b.get("cap") or "")}</figcaption><div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div></figure>'); continue
    e=esc(b['x']); a=f' data-l="{L}"'
    mm=re.match(r'^([A-E]|\d{1,2}|[a-i])\. (.*)',e,re.S)
    if mm: cur['h'].append(f'<p class="crit"{a}><b>{mm.group(1)}.</b> {mm.group(2)}</p>')
    elif re.match(r'^(Nota|Nota de codificación|Especificar[^:]*):',e): cur['h'].append(f'<p class="nota"{a}>{e}</p>')
    else:
        if cur['id'].endswith(('-dd','-riesgo')): e=re.sub(r'^([A-ZÁÉÍÓÚ][^.<]{3,120}?)\. ',r'<b>\1.</b> ',e)
        cur['h'].append(f'<p{a}>{e}</p>')
for s in secs: s['h']='\n'.join(s['h'])
ids=[s['id'] for s in secs]; assert ids==[s['id'] for s in old['secs']], set([s['id'] for s in old['secs']])-set(ids)
json.dump({'groups':old['groups'],'secs':secs},open('chapter.json','w'),ensure_ascii=False,separators=(',',':'))
wc=lambda h: len(re.sub(r'<[^>]+>',' ',h).split())
print(len(secs), sum(wc(s['h'])+len(s['t'].split()) for s in secs), sum(wc(s['h'])+len(s['t'].split()) for s in old['secs']))
