"""Aktualności: og-grafiki + HTML listy i artykułów z listy ART."""
import os, sys, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from PIL import Image, ImageDraw
import graphics as G
OG = os.path.join(ROOT, 'public/og/aktualnosci'); os.makedirs(OG, exist_ok=True)
SEC = os.path.join(ROOT, 'src/sections/aktualnosci'); os.makedirs(SEC, exist_ok=True)

ART = [{
 'slug': 'odwolany-wciaz-w-zarzadzie-zmp', 'date': '2026-12-09', 'tag': 'Referendum',
 'title': 'Odwołany. A wciąż w zarządzie',
 'lead': 'Krzysztof Matyjaszczyk został odwołany w referendum, a nadal jest wiceprezesem Związku Miast Polskich. Wyjaśniam, jak to możliwe.',
 'body': [
  '25 października Częstochowa odwołała Krzysztofa Matyjaszczyka. Za odwołaniem głosowało 97% z blisko 52 tys. osób, które poszły do urn.',
  'Minęło ponad 40 dni, a on nadal jest wiceprezesem Związku Miast Polskich, czyli organizacji, która mówi w imieniu polskich miast.',
  ('h', 'Jak to możliwe?'),
  'Delegatem Częstochowy do ZMP zrobiła go imienną uchwałą rada miasta. Ta sama rada, którą mieszkańcy odwołali razem z nim. Uchwała nadal obowiązuje, a ZMP potwierdza, że funkcja nie wygasa automatycznie.',
  'Na posiedzenia zarządu nie przychodzi od lutego i nie pobiera diet. Ale tytuł zachował. Odebrać mu go może dopiero Zgromadzenie Ogólne ZMP w maju 2027 r. Najbliższe posiedzenie zarządu odbywa się 11 grudnia w Poznaniu.',
  'Prokuratura postawiła mu zarzuty korupcyjne. On się do nich nie przyznaje, a rozstrzygnie to sąd. Tylko że tu nie chodzi o wyrok. Chodzi o to, czy głos mieszkańców coś znaczy.',
  ('q', 'Referendum to nie sondaż. Skoro miasto kogoś odwołało, ten ktoś nie może dalej podpisywać się jego nazwą.'),
  ('a', 'Kto Twoim zdaniem powinien teraz reprezentować Częstochowę w ZMP? Napisz w komentarzu pod postem na Facebooku albo wyślij mi wiadomość.'),
 ],
 'src': [('RMF24 / PAP, 3.12.2026: Odwołano go w referendum, ma zarzuty korupcyjne. Nadal jest wiceprezesem ZMP', 'https://www.rmf24.pl/zdrowie/news-odwolano-go-w-referendum-ma-zarzuty-korupcyjne-nadal-jest-wi,nIdn,1028866'),
         ('Super Express: wyniki referendum w Częstochowie (97% za odwołaniem, blisko 52 tys. głosujących)', 'https://www.se.pl/slask/prezydent-czestochowy-przerywa-milczenie-po-odwolaniu-mowi-o-klamstwach-i-hejcie-dawalem-z-siebie-wszystko-aa-naTm-mhTr-HBHS.html')],
}]

def base(W, H, gx, gy):
    im = Image.new('RGBA', (W, H), G.BG + (255,))
    G.glow(im, (gx, gy), int(W * 0.38), G.ACC, 110)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 48): d.line((x, 0, x, H), fill=(18, 19, 22))
    for y in range(0, H, 48): d.line((0, y, W, y), fill=(18, 19, 22))
    return im

def og(name, kicker, title, sub):
    W, H = 1200, 630; im = base(W, H, 980, 220); d = ImageDraw.Draw(im); M = 72; tw = W - 2 * M
    d.text((M, 70), kicker, font=G.font(26, 'Medium', True), fill=G.ACC)
    f, lines, size = G.fit_title(d, title, tw, 3, 84, 50); y = 124
    for ln in lines: d.text((M, y), ln, font=f, fill=G.INK); y += int(size * 1.08)
    fs = G.font(28)
    for ln in G.wrap(d, sub, fs, tw)[:3]: d.text((M, y + 18), ln, font=fs, fill=G.MUTED); y += 38
    G.logo(d, (M, H - 104), 34)
    d.text((W - M - d.textlength('mikolajborawski.pl', font=G.font(22, 'Medium', True)), H - 96), 'mikolajborawski.pl', font=G.font(22, 'Medium', True), fill=G.MUTED)
    im.convert('RGB').save(os.path.join(OG, name + '.jpg'), quality=84, optimize=True, progressive=True)

MS = ['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia']
def pl(d): y, m, dd = map(int, d.split('-')); return f'{dd} {MS[m-1]} {y}'
e = html.escape
MONO = "font-family: 'JetBrains Mono', monospace; font-size: 13px"
BTN = "display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 18px; border-radius: 999px; text-decoration: none; font: inherit; font-weight: 600; cursor: pointer; border: 1px solid var(--line-strong); background: transparent; color: var(--ink)"

def share(url):
    u = 'https://mikolajborawski.pl' + url
    return (f'<div class="kp-share" style="display: flex; gap: 10px; flex-wrap: wrap">'
            f'<a href="https://www.facebook.com/sharer/sharer.php?u={u.replace(":", "%3A").replace("/", "%2F")}" target="_blank" rel="noopener" style="{BTN}" data-goatcounter-click="share-fb{url}">Udostępnij na Facebooku</a>'
            f'<button type="button" class="kp-copy" data-url="{u}" style="{BTN}" data-goatcounter-click="share-copy{url}">Kopiuj link</button></div>')

P = "margin: 0; font-size: 19px; line-height: 1.7"
for a in ART:
    url = f'/aktualnosci/{a["slug"]}/'
    og(a['slug'], f'~/aktualnosci · {pl(a["date"])}', a['title'], a['lead'])
    parts = []
    for b in a['body']:
        if isinstance(b, str): parts.append(f'<p style="{P}">{e(b)}</p>')
        elif b[0] == 'h': parts.append(f'<h2 style="margin: 12px 0 0; font-size: 30px; font-weight: 600; letter-spacing: -0.02em">{e(b[1])}</h2>')
        elif b[0] == 'q': parts.append(f'<blockquote style="margin: 8px 0; padding: 4px 0 4px 22px; border-left: 4px solid var(--accent)"><p style="margin: 0; font-size: 24px; line-height: 1.45; font-weight: 600">„{e(b[1])}”</p><p style="margin: 10px 0 0; {MONO}; color: var(--ink-muted)">Mikołaj Borawski</p></blockquote>')
        elif b[0] == 'a': parts.append(f'<p style="{P}; font-weight: 600; color: var(--accent)">{e(b[1])}</p>')
    src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in a['src'])
    body = '\n    '.join(parts)
    open(os.path.join(SEC, a['slug'] + '.html'), 'w').write(f'''<section id="artykul" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 22px; max-width: 860px">
    <a href="/aktualnosci/" style="{MONO}; color: var(--ink-muted); text-decoration: none">← aktualności</a>
    <p style="margin: 0; {MONO}; color: var(--accent)"><time datetime="{a["date"]}">{pl(a["date"])}</time> · {e(a["tag"])}</p>
    <h1 style="margin: 0 0 4px; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">{e(a["title"])}</h1>
    <p style="margin: 0; font-size: 21px; line-height: 1.55; color: var(--ink-muted)">{e(a["lead"])}</p>
    <img src="/og/aktualnosci/{a["slug"]}.jpg" alt="" width="1200" height="630" style="width: 100%; height: auto; border-radius: 20px; border: 1px solid var(--line)">
    {share(url)}
    {body}
    <div style="padding-top: 16px; border-top: 1px solid var(--line)"><span style="{MONO}; color: var(--ink-muted)">źródła</span><ul style="margin: 8px 0 0; padding-left: 20px; color: var(--ink-muted); font-size: 15px; line-height: 1.7">{src}</ul></div>
    {share(url)}
  </section>''')

cards = ''.join(f'''
    <a href="/aktualnosci/{a["slug"]}/" class="card kp-card" style="border: 1px solid var(--line); border-radius: 24px; background: var(--surface); display: flex; flex-direction: column; overflow: hidden; text-decoration: none">
      <img src="/og/aktualnosci/{a["slug"]}.jpg" alt="" width="1200" height="630" loading="lazy" style="width: 100%; height: auto; display: block; border-bottom: 1px solid var(--line)">
      <div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 10px; flex: 1">
        <span style="{MONO}; color: var(--ink-muted)"><time datetime="{a["date"]}">{pl(a["date"])}</time> · {e(a["tag"])}</span>
        <h2 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.15">{e(a["title"])}</h2>
        <p style="margin: 0; color: var(--ink-muted); font-size: 16px; line-height: 1.6">{e(a["lead"])}</p>
        <span class="go" style="color: var(--accent); margin-top: auto">Czytaj całość →</span>
      </div>
    </a>''' for a in sorted(ART, key=lambda x: x['date'], reverse=True))
open(os.path.join(ROOT, 'src/sections/strony/aktualnosci.html'), 'w').write(f'''<section id="aktualnosci" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 28px">
  <p style="margin: 0; {MONO}; color: var(--accent)">~/aktualnosci</p>
  <h1 style="margin: 0; font-weight: 600; font-size: 88px; line-height: 0.95; letter-spacing: -0.045em">Aktualności</h1>
  <p style="margin: 0; max-width: 680px; font-size: 18px; line-height: 1.55; color: var(--ink-muted)">Pełne wersje tego, co wrzucam na Facebooka i Instagrama, ze źródłami. W socialach jest skrót, tu możesz sprawdzić każdy fakt.</p>
  <div class="kp-stag" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px">{cards}
  </div>
</section>''')
og('index', '~/aktualnosci', 'Aktualności', 'Pełne wersje wpisów z Facebooka i Instagrama, ze źródłami.')
json.dump([{k: a[k] for k in ('slug', 'date', 'title', 'lead')} for a in ART], open(os.path.join(ROOT, 'src/lib/aktualnosci.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', [a['slug'] for a in ART])
