import re
s=open('/mnt/project-files/cuadros-comparativos/index.html',encoding='utf-8').read()
s=re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Schibsted[^>]*>','<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">',s)
s=s.replace('"Schibsted Grotesk"','Figtree')
s=re.sub(r':root\{color-scheme:light dark;--bg:[^}]*\}',':root{color-scheme:light dark;--bg:light-dark(#fbfbfd,#10131f);--ink:light-dark(#14172a,#e9ebf5);--mute:light-dark(#5a5f78,#a5abc4);--panel:light-dark(#fff,#181c2c);--rule:light-dark(#e1e3ee,#2a3047);--brick:light-dark(#2340c9,#8ea2ff);--brickp:light-dark(#d5ddff,#26346f);--ok:light-dark(#14172a,#e9ebf5)}',s,count=1)
s=s.replace('@media(min-width:900px){nav.scroll{position:sticky;top:0}}','')
s=s.replace('const S=(l,s)=>`<span class="src">§ ${s} · l. ${l}</span>`;','const S=(l,s)=>`<span class="src" role="button" tabindex="0" data-l="${l}" title="Abrir esta sección del capítulo">§ ${s} · l. ${l}</span>`;')
s=re.sub(r'<a href="(https?://)',r'<a target="_blank" rel="noopener" href="\1',s)
assert s.count('Figtree')>=2 and 'data-l="${l}"' in s and '#2340c9' in s
EXTRA='''<style>.src[data-l]{cursor:pointer;color:var(--brick);text-decoration:underline dotted;text-underline-offset:3px}.src[data-l]:hover{text-decoration-style:solid}html,body{overflow:hidden}body>header{display:none}</style>
<script>
(()=>{const P=window.parent;if(P===window)return;
const post=m=>P.postMessage(Object.assign({cuadros:1},m),'*');
let last=0;const size=()=>{const h=document.documentElement.scrollHeight;if(Math.abs(h-last)>2){last=h;post({h})}};
new ResizeObserver(size).observe(document.body);window.addEventListener('load',size);setTimeout(size,300);
const open=el=>post({line:+el.dataset.l});
document.addEventListener('click',e=>{const c=e.target.closest('.src[data-l]');if(c){open(c);return}
 const a=e.target.closest('a[href^="#"]');if(a){const t=document.getElementById(a.getAttribute('href').slice(1));if(t){e.preventDefault();post({y:t.getBoundingClientRect().top+window.scrollY})}}});
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.matches('.src[data-l]')){e.preventDefault();open(e.target)}});
window.addEventListener('message',e=>{if(e.source===P&&e.data&&e.data.theme!==undefined){if(e.data.theme)document.documentElement.dataset.theme=e.data.theme;else delete document.documentElement.dataset.theme}});
post({ready:1});})();
</script>
<script>
/* Recordar el estado de los cuadros: modo repaso, celdas destapadas y selección del mapa diferencial. */
(()=>{const K='tutorND-cuadros';let S={};try{S=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
const sv=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
const $i=id=>document.getElementById(id),tepi=$i('tepi'),qz=$i('qz'),mx=$i('mx'),chips=$i('chips');if(!tepi||!qz||!mx||!chips)return;
const cells=()=>[...tepi.querySelectorAll('td.d')];
if(S.quiz){qz.click();(S.shown||[]).forEach(i=>{const c=cells()[i];if(c)c.classList.add('show')})}
const b0=S.pair?mx.querySelector(`button[data-p="${S.pair}"]`):S.sel?chips.querySelector(`button[data-n="${S.sel}"]`):null;if(b0)b0.click();
qz.addEventListener('click',()=>{S.quiz=tepi.classList.contains('quiz');S.shown=[];sv()});
tepi.addEventListener('click',()=>{if(S.quiz){S.shown=cells().map((c,i)=>c.classList.contains('show')?i:-1).filter(i=>i>=0);sv()}});
chips.addEventListener('click',e=>{const b=e.target.closest('button');if(b){S.sel=b.dataset.n;S.pair=null;sv()}});
mx.addEventListener('click',e=>{const b=e.target.closest('button');if(b){S.pair=b.dataset.p;S.sel=null;sv()}});
})();
</script>
'''
s=s.replace('</body>',EXTRA+'</body>')
open('cuadros.html','w',encoding='utf-8').write(s)
print(len(s))
