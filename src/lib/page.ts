// Strona podzielona na podstrony: nagłówek, wybrane sekcje home.html, stopka.
import markup from '../sections/home.html?raw';
import { withBase } from './base';
import { poradyBody, modals } from './blocks';
import { posts, searchIndex } from './posts';

const LIVE = new Set(posts.map((p: any) => p.slug));
const NAV: [string, string][] = [['/', 'Start'], ['/aktualnosci/', 'Aktualności'], ['/porady/', 'Porady'], ['/miasto/', 'Miasto'], ['/o-mnie/', 'O mnie'], ['/kontakt/', 'Kontakt']];
const MAP: Record<string, string> = { top: '/', 'o-mnie': '/', porady: '/porady/', quiz: '/porady/#quiz', rodzice: '/porady/#rodzice', rada: '/miasto/', 'poza-polityka': '/o-mnie/', pisali: '/o-mnie/#pisali', zapytaj: '/kontakt/', obserwuj: '/#obserwuj' };

const pill = (h: string, t: string, a: boolean) => `<a href="${h}" class="pill nav-link"${a ? ' aria-current="page"' : ''} style="display: inline-flex; align-items: center; min-height: 36px; padding: 0 16px; border-radius: 999px; text-decoration: none; font-size: 14px; color: ${a ? 'var(--ink); background: var(--surface-raised)' : 'var(--ink-muted)'}">${t}</a>`;
const row = (h: string, t: string) => `<a href="${h}" class="row" style="display: flex; justify-content: space-between; min-height: 48px; align-items: center; padding: 0 8px; text-decoration: none; font-size: 20px">${t} <span class="arr">→</span></a>`;

const header = (active: string) => {
  let h = markup.slice(0, markup.indexOf('</header>') + '</header>'.length);
  h = h.replace(/(<nav class="hdr-nav"[^>]*>(?:<span class="nav-ind"[^>]*><\/span>)?)[\s\S]*?(<\/nav>)/, `$1\n      ${NAV.map(([u, t]) => pill(u, t, u === active)).join('\n      ')}\n    $2`);
  h = h.replace(/(<div class="mmenu"[^>]*>)[\s\S]*?(<div style="display: flex; gap: 8px; padding-top: 12px)/, `$1\n        ${NAV.map(([u, t]) => row(u, t)).join('\n        ')}\n        $2`);
  return h.replace(/href="#kontakt" class="btn"/, 'href="/kontakt/" class="btn"');
};
const footer = () => markup.slice(markup.indexOf('<footer id="kontakt"')).replace('<!--MODALS-->', modals(false));

/** Stopka strony głównej do podstron z własnym nagłówkiem (porady, case study, media, prawne). */
export const siteFooter = () => withBase(links(footer()));

export function section(id: string) {
  const m = markup.match(new RegExp(`<section id="${id}"[\\s\\S]*?</section>`));
  if (!m) throw new Error('brak sekcji ' + id);
  return m[0];
}

const links = (s: string) => s.replace(/href="#([a-z-]+)"(?! data-modal)/g, (m, id) => (MAP[id] ? `href="${MAP[id]}"` : m));

export function page(active: string, parts: string[]) {
  let body = parts.join('\n\n');
  body = body.includes('<!--PORADY-->') ? body.replace('<!--PORADY-->', poradyBody()) : body + `\n<script type="application/json" id="porady-data">${searchIndex()}</script>`;
  body = body.replace(/\s*<a href="\/porady\/([a-z0-9-]+)\/" class="card"[\s\S]*?<\/a>/g, (m, slug) => (LIVE.has(slug) ? m : ''));
  if (!body.includes('<h1')) body = body.replace(/<h2([^>]*)>([\s\S]*?)<\/h2>/, '<h1$1>$2</h1>');
  if (!body.includes('id="tresc"')) body = '<span id="tresc" tabindex="-1"></span>\n' + body;
  return withBase(links(header(active) + '\n\n' + body + '\n\n' + footer())) + (/kp-form|kp-vote|kp-copy/.test(body) ? SCRIPT : '');
}

const SCRIPT = `<script>(function(){if(window.__kp)return;window.__kp=1;
var KEY='4c83b60c-cab0-44a3-9356-4e12f9210e64';
function send(d){return fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(Object.assign({access_key:KEY,from_name:'mikolajborawski.pl'},d))}).then(function(r){return r.json()}).catch(function(){return{success:false}})}
document.addEventListener('submit',function(e){var f=e.target.closest&&e.target.closest('.kp-form');if(!f)return;e.preventDefault();
 var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(i){return i.type==='checkbox'?!i.checked:!i.value.trim()||(i.minLength>0&&i.value.trim().length<i.minLength)});
 f.querySelectorAll('[required]').forEach(function(i){i.style.borderColor=bad.indexOf(i)>-1?'#ff5b5b':''});if(bad.length){bad[0].focus();return}
 var d={subject:'Strona: '+f.dataset.kind};f.querySelectorAll('input,textarea,select').forEach(function(i){if(i.type==='checkbox'){if(i.name==='opcje'&&i.checked)d.opcje=(d.opcje?d.opcje+', ':'')+i.value;if(i.name==='zgoda')d.zgoda=i.checked?'tak':'nie'}else if(i.name)d[i.name]=i.value});
 var b=f.querySelector('[type=submit]');if(b){b.disabled=true;b.style.opacity=.6}
 send(d).then(function(j){var ok=f.querySelector('.kp-ok');if(j.success){if(ok)ok.hidden=false;f.querySelectorAll('input').forEach(function(i){i.type==='checkbox'?i.checked=false:i.value=''})}else{alert('Nie udało się wysłać. Napisz proszę na kontakt@mikolajborawski.pl')}if(b){b.disabled=false;b.style.opacity=1}})});
document.addEventListener('click',function(e){var v=e.target.closest&&e.target.closest('.kp-vote');
 if(v){var box=v.closest('section');try{if(localStorage.getItem('kpVote'))return}catch(x){}
  box.querySelectorAll('.kp-vote').forEach(function(x){x.disabled=true;x.style.opacity=x===v?1:.45});v.style.borderColor='var(--accent)';
  var ok=box.querySelector('.kp-vote-ok');if(ok)ok.hidden=false;try{localStorage.setItem('kpVote',v.dataset.vote)}catch(x){}
  send({subject:'Ankieta: '+v.dataset.vote,message:v.dataset.vote});if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'ankieta-'+v.dataset.vote,event:true});return}
 var c=e.target.closest&&e.target.closest('.kp-copy');if(c){var t=c.dataset.url||c.dataset.text;var l=c.textContent;
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){c.textContent='Skopiowano ✓';setTimeout(function(){c.textContent=l},1800)}).catch(function(){prompt('Skopiuj:',t)})}});
function mark(){try{var v=localStorage.getItem('kpVote');if(!v)return;document.querySelectorAll('.kp-vote').forEach(function(x){x.disabled=true;x.style.opacity=x.dataset.vote===v?1:.45;if(x.dataset.vote===v)x.style.borderColor='var(--accent)'});document.querySelectorAll('.kp-vote-ok').forEach(function(o){o.hidden=false})}catch(x){}}
mark();document.addEventListener('astro:page-load',mark);})();</script>`;
