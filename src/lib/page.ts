// Strona podzielona na podstrony: nagłówek, wybrane sekcje home.html, stopka.
import markup from '../sections/home.html?raw';
import { withBase } from './base';
import { poradyBody, modals } from './blocks';
import { posts, searchIndex } from './posts';

const LIVE = new Set(posts.map((p: any) => p.slug));
const NAV: [string, string][] = [['/', 'Start'], ['/porady/', 'Porady'], ['/miasto/', 'Miasto'], ['/o-mnie/', 'O mnie'], ['/kontakt/', 'Kontakt']];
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
  return withBase(links(header(active) + '\n\n' + body + '\n\n' + footer()));
}
