import type { APIContext } from 'astro';
import { posts } from '../lib/posts';
import { notes } from '../lib/notes';

// Plain-language summary for AI tools (llms.txt convention). The HTML pages remain the source of truth.
export function GET(context: APIContext) {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const u = (p: string) => new URL(base + p, context.site).href;
  const lines = [
    '# Mikołaj Borawski',
    '',
    '> Mikołaj Borawski (21) z Częstochowy, dzielnica Kiedrzyn. Specjalista ds. marketingu i social mediów, interesuje się białym wywiadem (OSINT) i Cyber Threat Intelligence, pisze poradnik „Bezpiecznie w sieci”. W 2026 roku współkoordynował zbiórkę 22 441 podpisów pod referendum w sprawie odwołania władz Częstochowy. Założyciel platformy gier online DungeonHub.',
    '',
    'Kontakt: kontakt@mikolajborawski.pl, +48 510 684 160. Profile: facebook.com/mikolajjakubborawski, instagram.com/mikolajborawski, tiktok.com/@mikolajborawski, linkedin.com/in/mikolajborawski.',
    '',
    '## O mnie',
    `- [O mnie](${u('/o-mnie/')}): kim jestem, czym się zajmuję, oś czasu, artykuły o mnie`,
    `- [Dla mediów](${u('/media/')}): biogram, fakty, odpowiedzi na najczęstsze pytania, zdjęcia`,
    `- [Aktualności](${u('/aktualnosci/')}): pełne wersje wpisów z mediów społecznościowych, ze źródłami`,
    `- [Miasto](${u('/miasto/')}): jak działa Rada Miasta Częstochowy i jak doszło do referendum w 2026 roku`,
    `- [Kontakt](${u('/kontakt/')}): formularz, e-mail, telefon, współpraca przy grafice i social mediach`,
    `- [DungeonHub, case study](${u('/projekty/dungeonhub/')}): platforma gier online, historia od 2018 roku, rola założyciela`,
    `- [Strona główna](${u('/')}): najważniejsze liczby, najnowsze wpisy i skróty do podstron`,
    `- [English version](${u('/en/')})`,
    '',
    '## Bezpiecznie w sieci (porady po polsku)',
    `- [Wszystkie porady](${u('/porady/')}): wyszukiwarka, quiz „Czy to oszustwo?”, porady dla rodziców`,
    ...posts.map(p => `- [${p.title}](${u(`/porady/${p.slug}/`)}): ${p.card}`),
    '',
    '## Security notes (English)',
    ...notes.map((n: any) => `- [${n.title}](${u(`/en/notes/${n.slug}/`)})`),
    ''
  ];
  return new Response(lines.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
