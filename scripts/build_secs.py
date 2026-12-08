import re, json, sys, unicodedata, html
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
G = [(1,'intro','Introducción del capítulo'),(33,'di','Trastorno del desarrollo intelectual'),(183,'com','Trastornos de la comunicación: introducción'),
 (189,'tl','Trastorno del lenguaje'),(259,'tsh','Trastorno del sonido del habla'),(311,'tf','Trastorno de la fluidez de inicio en la infancia'),
 (389,'tcs','Trastorno de la comunicación social (pragmático)'),(433,'tea','Trastorno del espectro autista'),(643,'tdah','Trastorno por déficit de atención/hiperactividad'),
 (867,'tap','Trastorno específico del aprendizaje'),(1051,'tdc','Trastorno del desarrollo de la coordinación'),(1133,'tme','Trastorno de movimientos estereotipados'),
 (1210,'tic','Trastornos de tics'),(1360,'otros','Otros trastornos del neurodesarrollo')]
def grp(n):
    g=G[0]
    for x in G:
        if n>=x[0]: g=x
    return g
ALIAS=[('Criterios diagnósticos','crit'),('Especificadores','esp'),('Características diagnósticas','cdx'),('Características asociadas','asoc'),
 ('Prevalencia','prev'),('Desarrollo y curso','curso'),('Factores de riesgo','riesgo'),('Aspectos diagnósticos relacionados con la cultura','cultura'),
 ('Aspectos diagnósticos relacionados con el sexo','sexo'),('Asociación con pensamientos','suic'),('Diagnóstico diferencial','dd'),('Comorbilidad','comorb'),
 ('Consecuencias funcionales','func'),('Procedimientos de registro','reg'),('Marcadores','marc'),('Relación con otras','clasif')]
BYLINE={7:'intro',33:'di-titulo',171:'di-rgd',177:'di-ne',183:'com-intro',189:'tl-titulo',259:'tsh-titulo',311:'tf-titulo',389:'tcs-crit',423:'tcs-ne',
 433:'tea-titulo',435:None,643:'tdah-titulo',705:'tdah-pres',713:'tdah-grav',853:'tdah-oe',857:None,861:'tdah-ne',867:'tap-titulo',869:None,897:'tap-esp',
 899:'tap-lect',909:'tap-escr',917:'tap-mat',1051:'tdc-motores',1053:'tdc-titulo',1133:'tme-crit',1210:'tic-titulo',1214:'tic-crit',1218:'tic-tou',1230:'tic-cron',
 1250:'tic-prov',1264:'tic-esp',1348:'tic-oe',1354:'tic-ne',1362:'otros-titulo',1368:'otros-oe',1380:'otros-ne',3:None}
secs=[];cur=None
for i,line in enumerate(src,1):
    m=re.match(r'^#{1,3}\s+(.*)',line)
    if m:
        t=m.group(1).strip(); g=grp(i)
        if i in BYLINE:
            k=BYLINE[i]
            if k is None:
                if re.match(r'^F\d',t) and cur: cur['body'].append(''); cur['body'].append(t)
                continue
        else:
            k=None
            for p,a in ALIAS:
                if t.startswith(p): k=g[1]+'-'+a
            assert k, (i,t)
        cur={'id':k,'g':g[1],'t':t,'line':i,'body':[]}; secs.append(cur); continue
    if cur is None: continue
    cur['body'].append(line)
ids=[s['id'] for s in secs]; assert len(ids)==len(set(ids)), [x for x in ids if ids.count(x)>1]
def tex(s):
    s=re.sub(r'\$\s*1\^\{\\circ\}\s*\$','1.º',s); s=re.sub(r'\$\s*(\d)\^\{\\circ\}\s*\$',r'\1.º',s)
    s=s.replace('$ 7 0 \\pm 5 $','70 ± 5'); return s
def render(lines):
    # build blocks
    blocks=[];buf=[]
    for l in lines+['']:
        if l.strip()=='' :
            if buf: blocks.append('\n'.join(buf)); buf=[]
        else: buf.append(l)
    out=[]
    for b in blocks:
        b=b.strip()
        if re.match(r'^</?div',b) and '<img' not in b and '<table' not in b:
            continue
        if '<img' in b:
            out.append(('img','')); continue
        if b.startswith('<table'):
            out.append(('tbl',b)); continue
        out.append(('p',tex(b)))
    # merge broken paragraphs
    m=[]
    for kind,t in out:
        if kind=='p' and m and m[-1][0]=='p':
            prev=m[-1][1]
            if prev.endswith('-') and t[:1].islower():
                m[-1]=('p',prev[:-1]+t); continue
            if not re.search(r'[.:;)\]"”»]$',prev) and t[:1].islower():
                m[-1]=('p',prev+' '+t); continue
        m.append((kind,t))
    h=[]
    for kind,t in m:
        if kind=='img': h.append('<p class="ocr">[En el archivo hay aquí una imagen escaneada externa del OCR que no se puede mostrar; su contenido textual está en las tablas y párrafos de esta sección.]</p>')
        elif kind=='tbl':
            t=t.replace('<table border="1">','<div class="scroll"><table>').replace('</table>','</table></div>').replace('\n','<br>')
            h.append(t)
        else:
            e=html.escape(t)
            mm=re.match(r'^([A-E]|\d{1,2}|[a-i])\. (.*)',e,re.S)
            if mm: h.append(f'<p class="crit"><b>{mm.group(1)}.</b> {mm.group(2)}</p>')
            elif re.match(r'^(Nota|Nota de codificación|Especificar[^:]*):',e): h.append('<p class="nota">'+e+'</p>')
            elif re.match(r'^F\d\d(\.\d+)?$',e): h.append(f'<p class="code">{e}</p>')
            else:
                e=re.sub(r'^(Genéticos? y fisiológicos?|Medioambientales|Ambiental|Temperamental|Modificadores (del curso|de la evolución))\.',r'<b>\1.</b>',e)
                e=re.sub(r'^([A-ZÁÉÍÓÚ][^.]{3,110}?)\. ',lambda x: f'<b>{x.group(1)}.</b> ' if x.group(0) and secs_dd else x.group(0),e) if False else e
                h.append('<p>'+e+'</p>')
    return '\n'.join(h)
secs_dd=False
res=[]
for s in secs:
    body=render(s['body'])
    if s['id'].endswith('-dd') or s['id'].endswith('-riesgo'):
        body=re.sub(r'<p>([A-ZÁÉÍÓÚ][^.<]{3,120}?)\. ',r'<p><b>\1.</b> ',body)
    res.append({'id':s['id'],'g':s['g'],'t':s['t'],'line':s['line'],'h':body,'txt':re.sub(r'<[^>]+>',' ',body)})
for r in res: r.pop('txt')
json.dump({'groups':[[a,b,c] for a,b,c in G],'secs':res},open('chapter.json','w'),ensure_ascii=False,separators=(',',':'))
