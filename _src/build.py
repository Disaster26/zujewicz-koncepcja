# Generator strony podglądu: python -X utf8 _src/build.py
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(os.path.join(ROOT, '_src', 'prace.json'), encoding='utf8'))
BADGE_CSS = open(os.path.join(ROOT, '_src', 'badge_style.part'), encoding='utf8').read()
BADGE = open(os.path.join(ROOT, '_src', 'badge_link.part'), encoding='utf8').read()
e = html.escape
LIMIT = 12

DZIALY = [
    ('malarstwo', 'Malarstwo', 2, 'Obrazy olejne i akrylowe, kolaże i obiekty. Od portretów zwierząt domowych z lat 1998-2004 po cykl Hasłoobrazy, pokazywany w 2021 i 2022 roku w Sopocie, Giżycku, Świdnicy, Wilkasach i Oświęcimiu.', [
        ('malarstwo_hasloobrazy', 'Hasłoobrazy'),
        ('malarstwo_notatnik-osobisty', 'Notatnik osobisty'),
        ('malarstwo_czlowiek', 'Człowiek'),
        ('malarstwo_zwierzeta-domowe', 'Zwierzęta domowe'),
        ('malarstwo_kosmos', 'Kosmos'),
        ('malarstwo_mutanty', 'Mutanty'),
        ('malarstwo_martwe-natury', 'Martwe natury'),
        ('malarstwo_poplenerowe', 'Poplenerowe'),
        ('malarstwo_ptaki', 'Ptaki'),
    ]),
    ('fotografia', 'Fotografia', 1, 'Czarno-białe cykle graficzne, surrealistyczne fotomontaże i barwne zapisy z plenerów. Śląsk w technice gumy chromianowej z 1996 roku, Wigierskie memento mori, Ślady życia.', [
        ('fotografia_fotomontaze', 'Fotomontaże'),
        ('fotografia_dublostwory', 'Dublostwory'),
        ('fotografia_odbicia', 'Odbicia'),
        ('fotografia_slask', 'Śląsk'),
        ('fotografia_wigierskie-memento-mori', 'Wigierskie memento mori'),
        ('fotografia_slady-zycia', 'Ślady życia'),
        ('fotografia_rozdroza', 'Rozdroża'),
        ('fotografia_plenerowe-inspiracje', 'Plenerowe inspiracje'),
    ]),
    ('grafika', 'Grafika', 3, 'Akwaforty, mezzotinty i litografie z czasów krakowskiej ASP, projekty logo dla suwalskich instytucji oraz ilustracje i plakaty, m.in. oprawa graficzna festiwalu Wigraszek.', [
        ('grafika_ptaki', 'Ptaki'),
        ('ilustracje-i-plakaty', 'Ilustracje i plakaty'),
        ('grafika_projekty-loga', 'Projekty, loga'),
    ]),
    ('rysunek', 'Rysunek', 4, 'Rysunki flamastrem, tuszem i ołówkiem: multiplikacje, w tym Nieskończoność dedykowana Fangorowi, rysunek satyryczny i karykatura oraz wielkoformatowe Ptaki w technice mieszanej.', [
        ('rysunek_multiplikacje', 'Multiplikacje'),
        ('rysunek_humor', 'Humor'),
        ('rysunek_ptaki', 'Ptaki'),
    ]),
]


def podpis(t, cykl):
    t = re.sub(r'\s+', ' ', t or '').strip().rstrip(',').strip()
    t = t.replace('cm.', 'cm').replace(' ,', ',').replace('płotno', 'płótno').replace('Asymertie', 'Asymetrie')
    if not t:
        return cykl, ''
    if ',' in t:
        a, b = t.split(',', 1)
        return a.strip(), b.strip().rstrip(',').strip()
    return t, ''


def kafel(x, cykl, dzial, ukryj=False):
    tyt, tech = podpis(x['t'], cykl)
    full = f"img/p/{x['f']}.webp"
    if x['th'] < x['h']:
        src = f"img/p/{x['f']}-m.webp"
        srcset = f' srcset="{src} {x["tw"]}w, {full} {x["w"]}w" sizes="(max-width: 700px) 46vw, 30vw"'
    else:
        src, srcset = full, ''
    r = x['w'] / x['h']
    alt = f'{tyt}, Andrzej Zujewicz' if x['t'] else f'{cykl}, {dzial.lower()}, Andrzej Zujewicz'
    cap = (f'<i>{e(tyt)}</i>' + (f'<span>{e(tech)}</span>' if tech else '')) if x['t'] else ''
    return (f'<figure class="praca{" wiecej" if ukryj else ""}" style="--r:{r:.4f};max-width:{x["w"]}px">'
            f'<a href="{full}" data-w="{x["w"]}" data-h="{x["h"]}" data-cap="{e(tyt + (", " + tech if tech else ""))}">'
            f'<img src="{src}"{srcset} width="{x["tw"]}" height="{x["th"]}" loading="lazy" decoding="async" alt="{e(alt)}"></a>'
            + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>')


def znacznik(n):
    return '<span class="cztery" aria-hidden="true">' + ''.join(
        f'<b class="k{i}{" on" if i == n else ""}"></b>' for i in (1, 2, 3, 4)) + '</span>'


def sekcja(key, nazwa, nr, opis, cykle):
    tabs, panels = [], []
    for i, (k, c) in enumerate(cykle):
        sel = i == 0
        tabs.append(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if sel else "false"}"{"" if sel else " tabindex=\"-1\""}>{e(c)} <small>{len(P[k])}</small></button>')
        panels.append(f'<div class="sciana" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if sel else " hidden"}>' + ''.join(kafel(x, c, nazwa, j >= LIMIT) for j, x in enumerate(P[k]))
                      + (f'<button class="pokaz" type="button">Pokaż cały cykl <small>({len(P[k])} prac)</small></button>' if len(P[k]) > LIMIT else '') + '</div>')
    return f'''
<section class="dzial d-{key}" id="{key}" aria-labelledby="h-{key}">
 <div class="w">
  <header class="dz-head">
   <h2 id="h-{key}">{znacznik(nr)}{nazwa}</h2>
   <p>{e(opis)}</p>
  </header>
  <div class="cykle" role="tablist" aria-label="Cykle: {nazwa.lower()}">{''.join(tabs)}</div>
  {''.join(panels)}
 </div>
</section>'''


# wystawy z obecnej strony
lata, rok = {}, None
for ln in open(os.path.join(ROOT, '_src', 'wystawy.txt'), encoding='utf8'):
    ln = ln.strip()
    if not ln:
        continue
    if re.fullmatch(r'\d{4}', ln):
        rok = ln; lata[rok] = []
    elif rok:
        lata[rok].append(ln.replace('Asymertie', 'Asymetrie').replace('  ', ' '))
pelna = ''.join(f'<div class="rok"><h4>{r}</h4><ul>' + ''.join(f'<li>{e(x)}</li>' for x in L) + '</ul></div>' for r, L in sorted(lata.items(), reverse=True))
ile = sum(len(L) for L in lata.values())

INDYW = [
    ('2022', 'Hasłoobrazy', 'Galeria Tyle światów, Oświęcimskie Centrum Kultury'),
    ('2021', 'Hasłoobrazy', 'Państwowa Galeria Sztuki w Sopocie; Galeria Stajnia z Wozownią w Twierdzy Boyen, Giżycko; Galeria Fotografii Świdnickiego Ośrodka Kultury; Galeria Pod lipą, Wilkasy'),
    ('2018', 'Dosłownie', 'galeria Patio, Suwalski Ośrodek Kultury'),
    ('2017', 'Naturalnie', 'jubileuszowa wystawa malarstwa, GSW Chłodna 20, Suwałki'),
    ('2011', 'Andrzej Zujewicz od A do Z', 'galeria Centrum Kultury w Koninie'),
    ('2008', 'Człowiek', 'galeria Urzędu Miasta w Waren (Müritz), Niemcy'),
    ('2006', 'Człowiek', 'wystawa stypendialna, GSW Chłodna 20, Suwałki; Galeria Ślad, Ełk'),
    ('2003', 'Fotomontaże', 'galeria Ślad Ełckiego Ośrodka Kultury'),
    ('2002', 'Zwierzęta domowe', 'galeria Domu Pracy Twórczej w Wigrach'),
    ('1996', 'Ptaki', 'galeria Państwowej Wyższej Szkoły Teatralnej w Krakowie'),
    ('1993', 'Malarstwo', 'ACK Rotunda w Krakowie'),
]
indyw = ''.join(f'<li><span class="r">{r}</span><span><i>{e(t)}</i> {e(m)}</span></li>' for r, t, m in INDYW)

H = 'img/autoportret'
dzialy_html = ''.join(sekcja(*d) for d in DZIALY)
liczba = sum(len(v) for v in P.values())

CSS = open(os.path.join(ROOT, '_src', 'styl.css'), encoding='utf8').read()
JS = open(os.path.join(ROOT, '_src', 'strona.js'), encoding='utf8').read()
BADGE = BADGE.replace('zabawkifizyczne.com.pl', 'andrzejzujewicz.pl')

doc = f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow" data-podglad>
<title>Andrzej Zujewicz - malarstwo, fotografia, grafika, rysunek</title>
<meta name="description" content="Andrzej Zujewicz, malarz, grafik, rysownik i fotograf z Suwalszczyzny. Absolwent ASP w Krakowie. Prace w cyklach, biogram, wystawy i kontakt.">
<meta name="theme-color" content="#ffffff">
<link rel="preload" as="font" type="font/woff2" href="fonts/news-lat.woff2" crossorigin>
<link rel="preload" as="image" href="{H}-1600.webp" imagesrcset="{H}-760.webp 760w, {H}-1100.webp 1100w, {H}-1600.webp 1600w, {H}-2252.webp 2252w" imagesizes="(max-width: 700px) 230vw, 100vw" fetchpriority="high">
<style>{CSS}</style>
{BADGE_CSS}
</head>
<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="top" id="top">
 <div class="w top-in">
  <a class="logo" href="#top">Andrzej Zujewicz</a>
  <button class="burger" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="sr">Menu</span></button>
  <nav id="menu" aria-label="Menu główne">
   <a href="#malarstwo" class="n2">Malarstwo</a>
   <a href="#fotografia" class="n1">Fotografia</a>
   <a href="#grafika" class="n3">Grafika</a>
   <a href="#rysunek" class="n4">Rysunek</a>
   <a href="#o-mnie">O mnie</a>
   <a href="#wystawy">Wystawy</a>
   <a href="#teksty">Teksty</a>
   <a href="#kontakt">Kontakt</a>
  </nav>
 </div>
</header>

<main id="tresc">
<section class="hero" aria-labelledby="h1">
 <figure class="pas">
  <img src="{H}-1600.webp" srcset="{H}-760.webp 760w, {H}-1100.webp 1100w, {H}-1600.webp 1600w, {H}-2252.webp 2252w" sizes="(max-width: 700px) 230vw, 100vw" width="2252" height="696" fetchpriority="high" alt="Autoportret wielokrotny, cztery profile artysty na turkusowym, pomarańczowym, żółtym i miętowym tle">
 </figure>
 <div class="w hero-txt">
  <h1 id="h1">Andrzej Zujewicz<span>malarstwo, fotografia, grafika, rysunek</span></h1>
  <div class="hero-r">
   <p class="mysl">„Dzieło powinno poruszyć, zaciekawić i skłonić do myślenia.”</p>
   <p class="etyk"><i>Autoportret wielokrotny</i>, wieloptyk, olej, płótno, 50x160&nbsp;cm, 2013</p>
   <a class="btn" href="#malarstwo">Zobacz prace</a>
  </div>
 </div>
</section>

<section class="wstep" aria-label="O twórczości">
 <div class="w wstep-in">
  <p class="lead">Cztery profile na czterech kolorach to cztery drogi tej samej pracowni: malarstwo, fotografia, grafika i rysunek. W twórczości odnoszę się do człowieka. Inspiruje mnie przyroda, głównie zwierzęta, żywioły i codzienność: to, co powtarzalne, cykliczne, ziemskie lub nieziemskie.</p>
  <ul class="drogi">
   <li><a href="#malarstwo"><b class="k2"></b>Malarstwo<small>{sum(len(P[k]) for k, _ in DZIALY[0][4])} prac w 9 cyklach</small></a></li>
   <li><a href="#fotografia"><b class="k1"></b>Fotografia<small>{sum(len(P[k]) for k, _ in DZIALY[1][4])} fotografii w 8 cyklach</small></a></li>
   <li><a href="#grafika"><b class="k3"></b>Grafika<small>{sum(len(P[k]) for k, _ in DZIALY[2][4])} prac, ilustracje i plakaty</small></a></li>
   <li><a href="#rysunek"><b class="k4"></b>Rysunek<small>{sum(len(P[k]) for k, _ in DZIALY[3][4])} rysunków w 3 cyklach</small></a></li>
  </ul>
 </div>
</section>

{dzialy_html}

<section class="omnie" id="o-mnie" aria-labelledby="h-om">
 <div class="w om-in">
  <figure class="om-fot">
   <a href="img/p/malarstwo-notatnik-osobisty-14-2.webp" data-w="700" data-h="700" data-cap="Duoportret, dyptyk, olej, płyta, 160x160 cm, 2015"><img src="img/p/malarstwo-notatnik-osobisty-14-2-m.webp" srcset="img/p/malarstwo-notatnik-osobisty-14-2-m.webp 480w, img/p/malarstwo-notatnik-osobisty-14-2.webp 700w" sizes="(max-width: 700px) 92vw, 480px" width="480" height="480" loading="lazy" alt="Duoportret, dyptyk, Andrzej Zujewicz"></a>
   <figcaption><i>Duoportret</i><span>dyptyk, olej, płyta, 160x160 cm, 2015</span></figcaption>
  </figure>
  <div class="om-txt">
   <h2 id="h-om">O mnie</h2>
   <p>Urodziłem się w 1971 roku w Zabrzu. W 1991 roku ukończyłem Państwowe Liceum Sztuk Plastycznych w Katowicach, a w latach 1991-97 studiowałem na Wydziale Grafiki i Malarstwa Akademii Sztuk Pięknych w Krakowie. Dyplom z malarstwa obroniłem z wyróżnieniem w pracowni prof. Włodzimierza Kunza.</p>
   <p>Po studiach zamieszkałem w Żubrówce na Suwalszczyźnie. Od 2000 roku pracowałem w Regionalnym Ośrodku Kultury i Sztuki jako instruktor ds. wystawiennictwa, byłem kuratorem Galerii Fotografii PAcamera i Galerii Sztuki Współczesnej Chłodna 20. Dziś w Suwalskim Ośrodku Kultury zajmuję się edukacją plastyczną, organizuję wystawy, warsztaty i prezentacje.</p>
   <h3>Nagrody i wyróżnienia</h3>
   <ul class="nagrody">
    <li><span>2018</span>Honorowa Odznaka „Zasłużony dla Kultury Polskiej”</li>
    <li><span>2014</span>Nagroda Prezydenta Suwałk za działalność wystawienniczą</li>
    <li><span>2005</span>Stypendium Prezydenta Suwałk</li>
    <li><span>2002, 2003</span>Finał konkursu Obraz Roku, Art &amp; Business</li>
    <li><span>1999</span>Stypendium Ministerstwa Kultury i Sztuki; wyróżnienie na biennale Bielska Jesień</li>
    <li><span>1996</span>Wyróżnienie w konkursie fotograficznym Images of Europe, Holandia</li>
   </ul>
  </div>
 </div>
</section>

<section class="wystawy" id="wystawy" aria-labelledby="h-wy">
 <div class="w">
  <h2 id="h-wy">Wystawy</h2>
  <p class="podt">Kilkadziesiąt wystaw zbiorowych w kraju i za granicą, m.in. Biennale Sztuki w Skopje, Animalakcje w CSW Łaźnia w Gdańsku, aukcje Desa Modern i Polswiss Art, „Sztuka Teraz” w Muzeum Narodowym w Krakowie. Poniżej wybrane wystawy indywidualne.</p>
  <ol class="indyw">{indyw}</ol>
  <details class="pelna">
   <summary>Pełna lista wystaw 1993-2025 <small>({ile} pozycji)</small></summary>
   <div class="lata">{pelna}</div>
  </details>
 </div>
</section>

<section class="teksty" id="teksty" aria-labelledby="h-te">
 <div class="w">
  <h2 id="h-te">Teksty o twórczości</h2>
  <div class="cytaty">
   <blockquote><p>„Posiada rzadką umiejętność by to, co robi pozostało świeże, autentyczne, jednocześnie dotykając powszechnie dyskutowanych kwestii.”</p><footer>dr Katarzyna Zimna<small>artystka i teoretyk sztuki</small></footer></blockquote>
   <blockquote><p>„Kompozycje malarsko-kolażowe i fotografie, pełne są znaczeń, zostają w pamięci, bowiem wypływają z autentycznego przeżycia.”</p><footer>Alicja Słowikowska<small>o cyklu Notatnik osobisty</small></footer></blockquote>
   <blockquote><p>„Cykl Zwierzęta domowe (…) jest chyba jedynym o tej tematyce cyklem we współczesnym malarstwie polskim.”</p><footer>Zdzisław Jaroszek<small>artysta malarz, były dyrektor BWA w Suwałkach</small></footer></blockquote>
  </div>
 </div>
</section>

<section class="kontakt" id="kontakt" aria-labelledby="h-ko">
 <div class="w ko-in">
  <div>
   <h2 id="h-ko">Kontakt</h2>
   <p>W sprawie prac, wystaw i zamówień najlepiej napisać:</p>
   <p class="mail"><a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a></p>
   <h3>Prace w galeriach online</h3>
   <ul class="linki">
    <li><a href="https://www.saatchiart.com/andrzejzet" rel="noopener">Saatchi Art</a></li>
    <li><a href="http://www.gallerystore.pl/andrzej-zujewicz-2" rel="noopener">Gallery Store</a></li>
    <li><a href="http://www.touchofart.eu/Andrzej-Zujewicz/" rel="noopener">Touch of Art</a></li>
    <li><a href="https://pl.wikipedia.org/wiki/Andrzej_Zujewicz" rel="noopener">Wikipedia</a></li>
   </ul>
   <h3>Relacje z wernisaży</h3>
   <ul class="linki">
    <li><a href="https://youtu.be/rv5tnJ60D-8" rel="noopener">Galeria Delfiny, Warszawa</a></li>
    <li><a href="https://www.youtube.com/watch?v=Lk8nhYvofLQ" rel="noopener">Naturalnie, GSW Chłodna 20</a></li>
    <li><a href="https://www.youtube.com/watch?v=wpT7vFFBRKI" rel="noopener">Dosłownie, galeria Patio</a></li>
   </ul>
  </div>
  <form class="form" onsubmit="event.preventDefault();this.querySelector('.ok').hidden=false">
   <h3>Zapytanie o pracę</h3>
   <label>Imię i nazwisko<input name="imie" autocomplete="name" required></label>
   <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
   <label>Której pracy dotyczy pytanie<input name="praca" placeholder="np. Huk, 2019"></label>
   <label>Wiadomość<textarea name="tresc" rows="5" required></textarea></label>
   <button class="btn" type="submit">Wyślij wiadomość</button>
   <p class="ok" hidden>Formularz pokazowy: w podglądzie wiadomość nie jest wysyłana.</p>
  </form>
 </div>
</section>
</main>

<footer class="stopka">
 <div class="cztery-pas" aria-hidden="true"><b class="k1"></b><b class="k2"></b><b class="k3"></b><b class="k4"></b></div>
 <div class="w st-in">
  <div><b>Andrzej Zujewicz</b><br>Żubrówka, Suwalszczyzna<br><a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a></div>
  <div class="st-nav"><a href="#malarstwo">Malarstwo</a><a href="#fotografia">Fotografia</a><a href="#grafika">Grafika</a><a href="#rysunek">Rysunek</a></div>
  <div class="st-nav"><a href="#o-mnie">O mnie</a><a href="#wystawy">Wystawy</a><a href="#teksty">Teksty</a><a href="#kontakt">Kontakt</a></div>
 </div>
 <div class="w st-dol"><span>© 2026 Andrzej Zujewicz. Wszystkie prace chronione prawem autorskim.</span>{BADGE}</div>
</footer>

<dialog class="lb" aria-label="Powiększenie pracy">
 <button class="lb-x" aria-label="Zamknij">×</button>
 <button class="lb-p" aria-label="Poprzednia praca">‹</button>
 <figure><img alt=""><figcaption></figcaption></figure>
 <button class="lb-n" aria-label="Następna praca">›</button>
</dialog>
<script>{JS}</script>
</body>
</html>'''
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf8').write(doc)
print('index.html', len(doc), 'prac:', liczba)
