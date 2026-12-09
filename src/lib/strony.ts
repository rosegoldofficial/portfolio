// Sekcje składane w czasie builda: najnowsze wpisy, "Kim jestem", galeria, CTA zleceń.
import fs from 'node:fs';
import path from 'node:path';
import akt from './aktualnosci.json';
import zdj from './zdjecia.json';
import { posts } from './posts';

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
  const k: string[] = [];
  if (a) k.push(kafel(`/aktualnosci/${a.slug}/`, `aktualności · ${pl(a.date)}`, a.title, a.lead, 'Czytaj'));
  if (p) k.push(kafel(`/porady/${p.slug}/`, `porada · ${pl(p.date)}`, p.title, p.lead || p.card, 'Czytaj'));
  return `<section id="najnowsze" class="rv" style="padding: 0 64px 96px; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap">
      <div style="display: flex; flex-direction: column; gap: 10px"><span style="${MONO}; color: var(--accent-text)">~/najnowsze</span><h2 style="margin: 0; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">Co nowego</h2></div>
      <a href="/aktualnosci/" style="color: var(--accent-text); text-decoration: none">Wszystkie wpisy →</a>
    </div>
    <div class="kp-stag duo" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px">${k.join('')}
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
      <p style="margin: 0; font-size: 20px; line-height: 1.6; color: var(--ink-muted); max-width: 620px">Przez 11 lat biegałem w CKS Budowlani Częstochowa i startowałem w Mistrzostwach Polski. W 2026 roku współkoordynowałem zbiórkę 22 441 podpisów pod referendum. Teraz zakładam stowarzyszenie „Głos młodych”.</p>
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
  ['2027', 'Stowarzyszenie „Głos młodych” (w przygotowaniu)'],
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
    <ol class="kp-stag" style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px">${LATA.map(([r, t]) => `
      <li class="card" style="border: 1px solid var(--line); border-radius: 20px; padding: 22px 24px; background: var(--surface); display: flex; flex-direction: column; gap: 8px"><span style="${MONO}; color: var(--accent-text)">${r}</span><span style="font-size: 17px; line-height: 1.45">${esc(t)}</span></li>`).join('')}
    </ol>${fotki}
  </section>`;
}

export function zlecenia() {
  const subj = encodeURIComponent('Zlecenie: grafika / wideo / social media');
  return `<section id="zlecenia" class="rv" style="margin: 0 64px 96px; padding: 48px; border: 1px solid var(--line); border-radius: 28px; background: var(--surface); display: grid; grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: 32px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 14px">
      <span style="${MONO}; color: var(--accent-text)">~/wspolpraca</span>
      <h2 style="margin: 0; font-weight: 600; font-size: 48px; line-height: 1.05; letter-spacing: -0.035em">Potrzebujesz grafik, wideo albo prowadzenia sociali?</h2>
      <p style="margin: 0; font-size: 18px; line-height: 1.6; color: var(--ink-muted)">Robię grafiki i karuzele, montuję krótkie wideo i prowadzę profile na Facebooku i Instagramie. Dla lokalnych firm, organizacji i inicjatyw. Napisz, czego potrzebujesz, a odpiszę z propozycją.</p>
    </div>
    <div style="display: flex; flex-direction: column; gap: 12px; align-items: flex-start">
      <a href="mailto:kontakt@mikolajborawski.pl?subject=${subj}" class="btn" data-goatcounter-click="cta-zlecenie" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 999px; background: var(--accent); color: #0b0b0c; text-decoration: none; font-weight: 600">Napisz w sprawie zlecenia</a>
      <a href="/o-mnie/" style="color: var(--ink-muted)">Zobacz, czym się zajmuję →</a>
    </div>
  </section>`;
}
