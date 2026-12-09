// Sekcje składane w czasie builda: najnowsze wpisy, "Kim jestem", galeria, CTA zleceń.
import fs from 'node:fs';
import path from 'node:path';
import akt from './aktualnosci.json';
import zdj from './zdjecia.json';
import { posts } from './posts';
import { icon } from './icons';

const MONO = "font-family: 'JetBrains Mono', monospace; font-size: 13px";
const DIR = path.join(process.cwd(), 'public/img/zdjecia');
const MS = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
const pl = (d: string | Date) => { const x = new Date(d); return `${x.getDate()} ${MS[x.getMonth()]} ${x.getFullYear()}`; };
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

/** Ścieżka do zdjęcia, jeśli plik istnieje (webp lub jpg), inaczej null. */
export function foto(plik: string): string | null {
  for (const ext of ['webp', 'jpg', 'jpeg', 'png']) if (fs.existsSync(path.join(DIR, `${plik}.${ext}`))) return `/img/zdjecia/${plik}.${ext}`;
  return null;
}

const kafel = (href: string, k: string, t: string, l: string, go: string) => `
      <a href="${href}" class="card kp-card" style="border: 1px solid var(--line); border-radius: 24px; padding: 28px; background: var(--surface); display: flex; flex-direction: column; gap: 12px; text-decoration: none; color: var(--ink)">
        <span style="${MONO}; color: var(--accent-text)">${k}</span>
        <span style="font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.15">${esc(t)}</span>
        <span style="color: var(--ink-muted); font-size: 16px; line-height: 1.55">${esc(l)}</span>
        <span class="go" style="margin-top: auto; color: var(--accent-text)">${go} →</span>
      </a>`;

export function najnowsze() {
  const a = [...akt].sort((x, y) => y.date.localeCompare(x.date))[0];
  const p = [...posts].sort((x, y) => +new Date(y.date) - +new Date(x.date))[0];
  const big = a ? `
      <a href="/aktualnosci/${a.slug}/" class="nw-big">
        <img src="/og/aktualnosci/${a.slug}.jpg" alt="${esc(a.title)}" width="1200" height="630" loading="lazy">
        <span class="nw-k" style="display: flex; justify-content: space-between">aktualności · ${pl(a.date)}<span class="nw-go" style="margin: 0">Czytaj wpis →</span></span>
      </a>` : '';
  const side = p ? `
      <a href="/porady/${p.slug}/" class="nw-side">
        <span class="nw-k">nowa porada · ${pl(p.date)}</span>
        <span class="nw-t">${esc(p.title)}</span>
        <span class="nw-l">${esc(p.lead || p.card)}</span>
        <span class="nw-go">Czytaj poradę →</span>
      </a>` : '';
  const k = [big + side];
  return `<section id="najnowsze" class="rv" style="padding: 0 64px 96px; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap">
      <div style="display: flex; flex-direction: column; gap: 10px"><span style="${MONO}; color: var(--accent-text)">~/najnowsze</span><h2 style="margin: 0; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">Co nowego</h2></div>
      <a href="/aktualnosci/" style="color: var(--accent-text); text-decoration: none">Wszystkie wpisy →</a>
    </div>
    <div class="nw">${k.join('')}
    </div>
  </section>`;
}

export function kim() {
  const f = foto(zdj.kim.plik);
  const img = f
    ? `<img src="${f}" alt="${esc(zdj.kim.alt)}" loading="eager" style="width: 100%; height: 100%; object-fit: cover; display: block">`
    : `<img src="/img/portret-640.webp" alt="Mikołaj Borawski" width="640" height="1132" style="width: 78%; height: auto; display: block; margin: 24px auto 0; -webkit-mask-image: linear-gradient(to bottom, #000 75%, transparent); mask-image: linear-gradient(to bottom, #000 75%, transparent)">`;
  return `<section id="kim-jestem" style="padding: 40px 64px 96px; display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 48px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 22px">
      <span style="${MONO}; color: var(--accent-text)">~/o-mnie</span>
      <h1 style="margin: 0; font-weight: 600; font-size: 88px; line-height: 0.95; letter-spacing: -0.045em">Kim jestem</h1>
      <p style="margin: 0; font-size: 20px; line-height: 1.6; color: var(--ink-muted); max-width: 620px">Mam 21 lat, od urodzenia mieszkam w Częstochowie, na Kiedrzynie. Na co dzień zajmuję się marketingiem i obsługą klienta w kancelarii doradztwa prawnego dla branży e-commerce. Po godzinach projektuję grafiki, montuję wideo i prowadzę social media.</p>
      <p style="margin: 0; font-size: 20px; line-height: 1.6; color: var(--ink-muted); max-width: 620px">Przez 11 lat biegałem w CKS Budowlani Częstochowa i startowałem w Mistrzostwach Polski. W 2026 roku współkoordynowałem zbiórkę 22 441 podpisów pod referendum.</p>
      <div style="display: flex; gap: 12px; flex-wrap: wrap; padding-top: 6px">
        <a href="/kontakt/" class="btn" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 999px; background: var(--ink); color: var(--bg); text-decoration: none; font-weight: 600">Napisz do mnie</a>
        <a href="#galeria" class="btn" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 999px; border: 1px solid var(--line-strong); text-decoration: none; color: var(--ink)">Oś czasu i zdjęcia ↓</a>
      </div>
    </div>
    <div class="kim-foto" style="position: relative; aspect-ratio: 4 / 5; border-radius: 28px; overflow: hidden; border: 1px solid var(--line); background: radial-gradient(circle at 70% 25%, var(--glow-22), var(--glow-0) 65%), var(--surface)">${img}</div>
  </section>`;
}

const LATA: [string, string][] = [
  ['2015', 'Pierwsze treningi w CKS Budowlani Częstochowa'],
  ['2019', 'Pierwsze serwery gier i społeczności online'],
  ['2020', 'Mistrzostwa Polski U16 w Słupsku, 1000 m z przeszkodami'],
  ['2023', 'Rekord życiowy na 400 m: 51,29 s'],
  ['2026', 'Praca w marketingu, kancelaria doradztwa prawnego dla e-commerce'],
  ['2026', 'Współkoordynacja zbiórki 22 441 podpisów pod referendum'],
];

export function galeria() {
  const zdj2 = zdj.galeria.map((g) => ({ ...g, src: foto(g.plik) })).filter((g) => g.src);
  const fotki = zdj2.length
    ? `<div class="galeria" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 12px">${zdj2.map((g, i) => `
      <figure style="margin: 0; border-radius: 20px; overflow: hidden; border: 1px solid var(--line); background: var(--surface)${i === 0 ? '; grid-row: span 2' : ''}"><img src="${g.src}" alt="${esc(g.podpis)}" loading="lazy" style="width: 100%; height: 100%; min-height: 220px; object-fit: cover; display: block"><figcaption style="padding: 12px 16px; ${MONO}; color: var(--ink-muted)">${esc(g.podpis)}</figcaption></figure>`).join('')}
    </div>`
    : '';
  return `<section id="galeria" class="rv" style="padding: 0 64px 96px; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; flex-direction: column; gap: 10px"><span style="${MONO}; color: var(--accent-text)">~/os-czasu</span><h2 style="margin: 0; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">Po drodze</h2></div>
    <ol class="os">${LATA.map(([r, t], i) => `
      <li class="os-i${i === LATA.length - 1 ? ' os-now' : ''}"><span class="os-y">${r}</span><span class="os-d" aria-hidden="true"></span><span class="os-t">${esc(t)}</span></li>`).join('')}
    </ol>${fotki}
  </section>`;
}

export function zlecenia() {
  const subj = encodeURIComponent('Zlecenie: grafika / wideo / social media');
  return `<section id="zlecenia" class="rv zl">
    <div style="display: flex; flex-direction: column; gap: 14px">
      <span class="zl-k">~/wspolpraca</span>
      <h2 class="zl-h">Potrzebujesz grafik, wideo albo prowadzenia sociali?</h2>
      <p class="zl-p">Robię grafiki i karuzele, montuję krótkie wideo i prowadzę profile na Facebooku i Instagramie. Dla lokalnych firm, organizacji i inicjatyw. Napisz, czego potrzebujesz, a odpiszę z propozycją.</p>
    </div>
    <div style="display: flex; flex-direction: column; gap: 12px; align-items: flex-start">
      <a href="mailto:kontakt@mikolajborawski.pl?subject=${subj}" class="btn zl-b" data-goatcounter-click="cta-zlecenie">Napisz w sprawie zlecenia</a>
      <a href="/o-mnie/" class="zl-l">Zobacz, czym się zajmuję →</a>
    </div>
  </section>`;
}

const RODZICE: [string, keyof typeof icon][] = [['pierwszy-telefon-dziecka', 'shield'], ['gry-online-dziecka', 'dices'], ['oszustwa-w-grach', 'lock'], ['zakupy-w-grach', 'download'], ['umowa-rodzinna', 'check'], ['zdjecia-dzieci', 'share']];

export function rodzice() {
  const lista = RODZICE.map(([slug, ic]) => ({ p: posts.find((x) => x.slug === slug), ic })).filter((x) => x.p);
  return `<section id="rodzice" class="rv rdz" style="padding: 0 64px 96px">
    <div class="rdz-in">
      <div class="rdz-head">
        <span style="${MONO}; color: var(--accent-text)">~/dla-rodzicow</span>
        <h2 style="margin: 0; font-weight: 600; font-size: 48px; line-height: 1.02; letter-spacing: -0.04em">Dla rodziców</h2>
        <p style="margin: 0; font-size: 18px; line-height: 1.55; color: var(--ink-muted)">Pierwszy telefon, gry z czatem, zdjęcia w sieci. ${lista.length} porad, które warto przeczytać, zanim dziecko zrobi to samo.</p>
      </div>
      <div class="rdz-list">${lista.map(({ p, ic }) => `
        <a href="/porady/${p!.slug}/" class="rdz-i"><span class="rdz-ic">${(icon as any)[ic](20)}</span><span class="rdz-tx"><b>${esc(p!.title)}</b><small>${esc(p!.card || '')}</small></span><span class="rdz-m">${p!.minutes} min</span></a>`).join('')}
      </div>
    </div>
  </section>`;
}
