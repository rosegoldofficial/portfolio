// Podstrony złożone z sekcji strony głównej (nagłówek, wybrane sekcje, stopka).
import markup from '../sections/home.html?raw';
import { withBase } from './base';
import { poradyBody, modals } from './blocks';
import { posts } from './posts';

const LIVE = new Set(posts.map((p: any) => p.slug));
const header = markup.slice(0, markup.indexOf('</header>') + '</header>'.length);
const footer = markup.slice(markup.indexOf('<footer id="kontakt"'));

export function section(id: string) {
  const m = markup.match(new RegExp(`<section id="${id}"[\\s\\S]*?</section>`));
  if (!m) throw new Error('brak sekcji ' + id);
  return m[0];
}

// Kotwice strony głównej działają z podstron: #porady -> /porady/, reszta -> /#id
const links = (s: string) => s
  .replace(/href="#top"/g, 'href="/"')
  .replace(/href="#porady"/g, 'href="/porady/"')
  .replace(/href="#(?!tresc)([a-z-]+)"(?! data-modal)/g, 'href="/#$1"');

export function page(parts: string[]) {
  let body = parts.join('\n\n').replace('<!--PORADY-->', poradyBody());
  body = body.replace(/\s*<a href="\/porady\/([a-z0-9-]+)\/" class="card"[\s\S]*?<\/a>/g, (m, slug) => (LIVE.has(slug) ? m : ''));
  if (!body.includes('<h1')) body = body.replace(/<h2([^>]*)>([\s\S]*?)<\/h2>/, '<h1$1>$2</h1>');
  body = '<span id="tresc" tabindex="-1"></span>\n' + body;
  return withBase(links(header) + '\n\n' + body + '\n\n' + links(footer).replace('<!--MODALS-->', modals(false)));
}
