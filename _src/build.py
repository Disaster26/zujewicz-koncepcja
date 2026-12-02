# Generator strony (wersja z podstronami): python -X utf8 _src/build.py
import json, os, re, html, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
P = json.load(open(os.path.join(SRC, 'prace.json'), encoding='utf8'))
e = html.escape

# kolejność prac w cyklu Martwe natury według numerów
P['malarstwo_martwe-natury'].sort(key=lambda x: int(re.search(r'(\d+)', x['t']).group(1)))

DZIALY = [
    ('malarstwo', 'Malarstwo', 2, 'Obrazy olejne i akrylowe, kolaże i obiekty. Od studenckiego cyklu Ptaki, portretów zwierząt domowych z lat 1998-2004, po cykl Hasłoobrazy, pokazywany w 2021 i 2022 roku w Sopocie, Giżycku, Świdnicy, Wilkasach i Oświęcimiu.', [
        ('malarstwo_hasloobrazy', 'hasloobrazy', 'Hasłoobrazy'),
        ('malarstwo_notatnik-osobisty', 'notatnik-osobisty', 'Notatnik osobisty'),
        ('malarstwo_czlowiek', 'czlowiek', 'Człowiek'),
        ('malarstwo_zwierzeta-domowe', 'zwierzeta-domowe', 'Zwierzęta domowe'),
        ('malarstwo_kosmos', 'kosmos', 'Kosmos'),
        ('malarstwo_mutanty', 'mutanty', 'Mutanty'),
        ('malarstwo_martwe-natury', 'martwe-natury', 'Martwe natury'),
        ('malarstwo_poplenerowe', 'poplenerowe', 'Poplenerowe'),
        ('malarstwo_ptaki', 'ptaki', 'Ptaki'),
    ]),
    ('fotografia', 'Fotografia', 1, 'Czarno-białe cykle fotograficzne, surrealistyczne fotomontaże i barwne zapisy z plenerów. Śląsk w technice gumy chromianowej z 1996 roku, Wigierskie memento mori, Ślady życia.', [
        ('fotografia_fotomontaze', 'fotomontaze', 'Fotomontaże'),
        ('fotografia_dublostwory', 'dublostwory', 'Dublostwory'),
        ('fotografia_odbicia', 'odbicia', 'Odbicia'),
        ('fotografia_slask', 'slask', 'Śląsk'),
        ('fotografia_wigierskie-memento-mori', 'wigierskie-memento-mori', 'Wigierskie memento mori'),
        ('fotografia_slady-zycia', 'slady-zycia', 'Ślady życia'),
        ('fotografia_rozdroza', 'rozdroza', 'Rozdroża'),
        ('fotografia_plenerowe-inspiracje', 'plenerowe-inspiracje', 'Plenerowe inspiracje'),
    ]),
    ('grafika', 'Grafika', 3, 'Akwaforty, mezzotinty i litografie z czasów krakowskiej ASP, projekty logo dla suwalskich instytucji oraz ilustracje i plakaty, m.in. oprawa graficzna festiwalu Wigraszek.', [
        ('grafika_ptaki', 'ptaki', 'Ptaki'),
        ('ilustracje-i-plakaty', 'ilustracje-i-plakaty', 'Ilustracje i plakaty'),
        ('grafika_projekty-loga', 'projekty-loga', 'Projekty, loga'),
    ]),
    ('rysunek', 'Rysunek', 4, 'Rysunki flamastrem, tuszem i ołówkiem: multiplikacje, w tym Nieskończoność dedykowana Fangorowi, rysunek satyryczny i karykatura oraz wielkoformatowe Ptaki w technice mieszanej.', [
        ('rysunek_multiplikacje', 'multiplikacje', 'Multiplikacje'),
        ('rysunek_humor', 'humor', 'Humor'),
        ('rysunek_ptaki', 'ptaki', 'Ptaki'),
    ]),
]

# komentarze autora do cykli (słowa artysty)
KOMENTARZE = {
    'malarstwo_ptaki': {
        'akapity': [
            'Podczas studiów na ASP w Krakowie powstał cykl obrazów, ale również rysunków i grafik, w swojej formie nawiązujący do postaci ptaka, nie konkretnego, rzeczywistego lecz wyimaginowanego. Ptak był wtedy inspiracją do ekspresyjnego, pełnego wigoru, nieco abstrakcyjnego i surrealistycznego cyklu prac. Młodzieńcze szaleństwa, eksperymenty malarskie, nuta tajemniczości i niedopowiedzenia, tworzą niepowtarzalną aurę tego cyklu.',
        ],
        'opis': 'Ptaki: studencki cykl obrazów z krakowskiej ASP, ekspresyjny, nieco abstrakcyjny i surrealistyczny. Komentarz autora i 44 prace z podpisami.',
    },
    'malarstwo_zwierzeta-domowe': {
        'akapity': [
            'Cykl „Zwierzęta domowe” powstał dzięki stypendium otrzymanego z Ministerstwa Kultury i Sztuki. Po ukończeniu studiów i przeprowadzce z Krakowa na Suwalszczyznę, naturalnie moje zainteresowania światem zwierząt nabrały innego wymiaru. Z wyimaginowanego na bardziej realny, prosty. Ważne dla mnie w tym momencie były relacje człowieka i zwierząt hodowlanych i udomowionych, szczególnie w środowisku wiejskim, w którym zamieszkałem.',
        ],
        'opis': 'Zwierzęta domowe: cykl obrazów ze stypendium Ministerstwa Kultury i Sztuki o relacjach człowieka i zwierząt na wsi. Komentarz autora i 33 prace z podpisami.',
    },
    'malarstwo_czlowiek': {
        'akapity': [
            'W roku 2005 w ramach otrzymanego stypendium Prezydenta Miasta Suwałk, powstał cykl malarski „Człowiek”. Inspiracja popkulturą, trendami, modami, zachowaniami różnych grup społecznych, z krytycznym autorskim spojrzeniem.',
        ],
        'opis': 'Człowiek: cykl malarski z 2005 roku ze stypendium Prezydenta Miasta Suwałk, inspirowany popkulturą i zachowaniami grup społecznych. Komentarz autora i 34 prace z podpisami.',
    },
    'malarstwo_poplenerowe': {
        'akapity': [
            'Zupełnie naturalnie powstała dość obszerna kolekcja obrazów powstałych w różnych latach, głównie podczas plenerów malarskich organizowanych na Suwalszczyźnie. Malowane zazwyczaj realistycznie, w zgodzie i w pokorze wobec natury i pejzażu. Część inspirowana miejscem zamieszkania: Żubrówką, Wigrami oraz okolicznymi osadami.',
            'W ferworze zwariowanego, chaotycznego świata naturalnie, że pragniemy odrobiny oddechu, zapomnienia, normalności i naturalności, w taki mam nadzieję nastrój wprowadza cykl pejzaży poplenerowych.',
        ],
        'opis': 'Poplenerowe: pejzaże z plenerów malarskich na Suwalszczyźnie, z Żubrówki, Wigier i okolic. Komentarz autora i 38 obrazów z podpisami.',
    },
    'malarstwo_hasloobrazy': {
        'akapity': [
            'Hasłoobrazy to seria obrazów poprzez swoją formę nawiązujących do monotonii życia, rytmicznych i zamkniętych w powtórzenia schematycznych czynności, ale również, a może przede wszystkim seria opowiadająca o cykliczności naturalnych zjawisk istniejących w przyrodzie: fenomenie pór roku, deszczu, śniegu, słońca, wiatru, fal morskich, czy gromów podczas burzy.',
            'Obrazy wykonane są w technice stemplowej, która polega na każdorazowym przygotowaniu stempla z określonym hasłem rytowanym w linoleum i odbijaniu go farbą olejną lub akrylową na podłożu. Powtarzalność stempla ma bezpośrednie odniesienie do grafiki, w ten sposób połączone zostały elementy grafiki i malarstwa. Efekt wizualny obrazów hasłowych czasem przypomina impresjonistyczny pointylizm, czasem widoczne są optyczne złudzenia jak w sztuce op-artu.',
        ],
        'opis': 'Hasłoobrazy: obrazy w technice stemplowej o monotonii życia i cykliczności zjawisk w przyrodzie. Komentarz autora i 61 prac z podpisami.',
    },
    'malarstwo_martwe-natury': {
        'akapity': [
            'Codziennie przemierzając drogę do pracy widziałem zmasakrowane ciała małych i większych zwierząt, wgniecionych nieraz w asfalt kołami pędzących samochodów lub potrącone i leżące tuż przy krawędzi jezdni. Najpierw powstał cykl fotografii pt. <a href="{pre}fotografia/slady-zycia.html">„Ślady życia”</a>, ukazujący reporterskim spojrzeniem te martwe natury, dopiero po kilkunastu latach powstało 7 obrazów nawiązujących do cyklu fotograficznego.',
            'Od zawsze miałem szczególny stosunek do zwierząt i natury, podziwiałem ich piękno, harmonię. Dzikość ptaków pokazałem w cyklu malarskim <a href="{pre}malarstwo/ptaki.html">„Ptaki”</a> jeszcze podczas studiów w krakowskiej ASP, potem już będąc na Suwalszczyźnie namalowałem stypendialny cykl <a href="{pre}malarstwo/zwierzeta-domowe.html">„Zwierzęta domowe”</a> odnoszący się ogólnie do stosunku człowieka wobec zwierzęcia. I wreszcie wspomniane „Ślady życia” oraz „Martwe natury”, też pokazujące ingerencję człowieka w świat zwierząt (brutalną i nagłą).',
            'Przesłaniem tych martwych natur jest ukazanie kruchości życia i nieprzewidywalności zdarzeń, ale może przede wszystkim pokazanie problemu jakim jest śmierć na drogach, nie tylko ludzi.',
        ],
        'opis': 'Siedem obrazów olejnych z 2017 roku nawiązujących do cyklu fotografii Ślady życia. Komentarz autora o kruchości życia i śmierci zwierząt na drogach.',
    },
}

MENU = [('malarstwo/', 'Malarstwo', 'n2', 'malarstwo'), ('fotografia/', 'Fotografia', 'n1', 'fotografia'),
        ('grafika/', 'Grafika', 'n3', 'grafika'), ('rysunek/', 'Rysunek', 'n4', 'rysunek'),
        ('o-mnie.html', 'O mnie', '', 'o-mnie'), ('wystawy.html', 'Wystawy', '', 'wystawy'),
        ('teksty.html', 'Teksty', '', 'teksty'), ('kontakt.html', 'Kontakt', '', 'kontakt')]

H = 'img/autoportret'
BAZA = 'https://andrzejzujewicz.pl/'


def podpis(t, cykl):
    t = re.sub(r'\s+', ' ', t or '').strip().rstrip(',').strip()
    t = t.replace('cm.', 'cm').replace(' ,', ',').replace('płotno', 'płótno').replace('Asymertie', 'Asymetrie')
    if not t:
        return cykl, ''
    if ',' in t:
        a, b = t.split(',', 1)
        return a.strip(), b.strip().rstrip(',').strip()
    return t, ''


def kafel(x, cykl, dzial, pre, sizes='(max-width: 700px) 46vw, 30vw'):
    tyt, tech = podpis(x['t'], cykl)
    full = f"{pre}img/p/{x['f']}.webp"
    if x['th'] < x['h']:
        src = f"{pre}img/p/{x['f']}-m.webp"
        srcset = f' srcset="{src} {x["tw"]}w, {full} {x["w"]}w" sizes="{sizes}"'
    else:
        src, srcset = full, ''
    r = x['w'] / x['h']
    alt = f'{tyt}, Andrzej Zujewicz' if x['t'] else f'{cykl}, {dzial.lower()}, Andrzej Zujewicz'
    cap = (f'<i>{e(tyt)}</i>' + (f'<span>{e(tech)}</span>' if tech else '')) if x['t'] else ''
    return (f'<figure class="praca" style="--r:{r:.4f};max-width:{x["w"]}px">'
            f'<a href="{full}" data-w="{x["w"]}" data-h="{x["h"]}" data-cap="{e(tyt + (", " + tech if tech else ""))}">'
            f'<img src="{src}"{srcset} width="{x["tw"]}" height="{x["th"]}" loading="lazy" decoding="async" alt="{e(alt)}"></a>'
            + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>')


def znacznik(n):
    return '<span class="cztery" aria-hidden="true">' + ''.join(
        f'<b class="k{i}{" on" if i == n else ""}"></b>' for i in (1, 2, 3, 4)) + '</span>'


def okruszki(pre, lista):
    li = [f'<li><a href="{pre or "./"}">Strona główna</a></li>']
    for i, (href, nazwa) in enumerate(lista):
        if i == len(lista) - 1:
            li.append(f'<li aria-current="page">{e(nazwa)}</li>')
        else:
            li.append(f'<li><a href="{pre}{href}">{e(nazwa)}</a></li>')
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Strona główna', 'item': BAZA}] + [
        {'@type': 'ListItem', 'position': i + 2, 'name': n, 'item': BAZA + h} for i, (h, n) in enumerate(lista)]}
    return (f'<nav class="okruszki" aria-label="Jesteś tutaj"><ol>{"".join(li)}</ol></nav>'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def strona(sciezka, tytul, opis, tresc, aktywny='', glowna=False, extra_head=''):
    pre = '../' * sciezka.count('/')
    nav = ''.join(f'<a href="{pre}{h}"{" class=" + chr(34) + c + chr(34) if c else ""}{" aria-current=" + chr(34) + "page" + chr(34) if k == aktywny else ""}>{n}</a>' for h, n, c, k in MENU)
    stnav1 = ''.join(f'<a href="{pre}{h}">{n}</a>' for h, n, c, k in MENU[:4])
    stnav2 = ''.join(f'<a href="{pre}{h}">{n}</a>' for h, n, c, k in MENU[4:])
    preload = (f'<link rel="preload" as="image" href="{pre}{H}-1600.webp" imagesrcset="{pre}{H}-760.webp 760w, {pre}{H}-1100.webp 1100w, {pre}{H}-1600.webp 1600w, {pre}{H}-2252.webp 2252w" imagesizes="(max-width: 700px) 230vw, 100vw" fetchpriority="high">' if glowna else '')
    doc = f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow" data-podglad>
<title>{e(tytul)}</title>
<meta name="description" content="{e(opis)}">
<meta property="og:title" content="{e(tytul)}">
<meta property="og:description" content="{e(opis)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta name="theme-color" content="#ffffff">
<link rel="preload" as="font" type="font/woff2" href="{pre}fonts/news-lat.woff2" crossorigin>
{preload}
<link rel="stylesheet" href="{pre}styl.css">
{extra_head}
</head>
<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="top" id="top">
 <div class="w top-in">
  {'<span class="logo" aria-hidden="true"></span>' if glowna else '<a class="logo" href="' + (pre or './') + '">Andrzej Zujewicz</a>'}
  <button class="burger" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="sr">Menu</span></button>
  <nav id="menu" aria-label="Menu główne">{nav}</nav>
 </div>
</header>
<main id="tresc">
{tresc}
</main>
<footer class="stopka">
 <div class="cztery-pas" aria-hidden="true"><b class="k1"></b><b class="k2"></b><b class="k3"></b><b class="k4"></b></div>
 <div class="w st-in">
  <div><b>Andrzej Zujewicz</b><br>malarstwo, fotografia, grafika, rysunek<br>Suwalszczyzna<br><a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a></div>
  <div class="st-nav">{stnav1}</div>
  <div class="st-nav">{stnav2}</div>
 </div>
 <div class="w st-dol"><span>© 2026 Andrzej Zujewicz. Wszystkie prace chronione prawem autorskim.</span><a href="{pre}polityka-prywatnosci.html">Polityka prywatności</a></div>
</footer>
<dialog class="lb" aria-label="Powiększenie pracy">
 <button class="lb-x" aria-label="Zamknij">×</button>
 <button class="lb-p" aria-label="Poprzednia praca">‹</button>
 <figure><img alt=""><figcaption></figcaption></figure>
 <button class="lb-n" aria-label="Następna praca">›</button>
</dialog>
<script src="{pre}strona.js" defer></script>
</body>
</html>'''
    cel = os.path.join(ROOT, *sciezka.split('/'))
    os.makedirs(os.path.dirname(cel), exist_ok=True)
    open(cel, 'w', encoding='utf8', newline='\n').write(doc)
    return sciezka


strony = []

# ---------- dane wspólne ----------
lata, rok = {}, None
for ln in open(os.path.join(SRC, 'wystawy.txt'), encoding='utf8'):
    ln = ln.strip()
    if not ln:
        continue
    if re.fullmatch(r'\d{4}', ln):
        rok = ln; lata[rok] = []
    elif rok:
        lata[rok].append(ln.replace('Asymertie', 'Asymetrie').replace('  ', ' '))
ile_wystaw = sum(len(L) for L in lata.values())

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


def indyw_html(lista):
    return ''.join(f'<li><span class="r">{r}</span><span><i>{e(t)}</i> {e(m)}</span></li>' for r, t, m in lista)


CYTATY = [
    ('„Posiada rzadką umiejętność by to, co robi pozostało świeże, autentyczne, jednocześnie dotykając powszechnie dyskutowanych kwestii.”', 'dr Katarzyna Zimna', 'artystka i teoretyk sztuki'),
    ('„Kompozycje malarsko-kolażowe i fotografie, pełne są znaczeń, zostają w pamięci, bowiem wypływają z autentycznego przeżycia.”', 'Alicja Słowikowska', 'o cyklu Notatnik osobisty'),
    ('„Cykl Zwierzęta domowe (…) jest chyba jedynym o tej tematyce cyklem we współczesnym malarstwie polskim.”', 'Zdzisław Jaroszek', 'artysta malarz, były dyrektor BWA w Suwałkach'),
]
cytaty_html = ''.join(f'<blockquote><p>{e(c)}</p><footer>{e(a)}<small>{e(o)}</small></footer></blockquote>' for c, a, o in CYTATY)


def okladka(x, pre):
    src = f"{pre}img/p/{x['f']}{'-m' if x['th'] < x['h'] else ''}.webp"
    return src, x['tw'], x['th']


# ---------- strona główna ----------
def wybor(dz, n=6):
    out, i = [], 0
    while len(out) < n:
        for k, s, c in dz[4]:
            if i < len(P[k]) and len(out) < n:
                out.append((P[k][i], c))
        i += 1
    return out


skroty = ''
for dz in DZIALY:
    key, nazwa, nr, opis, cykle = dz
    ile = sum(len(P[k]) for k, s, c in cykle)
    prace = ''.join(kafel(x, c, nazwa, '') for x, c in wybor(dz))
    skroty += f'''
<section class="dzial skrot d-{key}" aria-labelledby="h-{key}">
 <div class="w">
  <header class="dz-head">
   <h2 id="h-{key}">{znacznik(nr)}<a href="{key}/">{nazwa}</a></h2>
   <p>{e(opis)}</p>
  </header>
  <div class="sciana">{prace}</div>
  <p class="dalej"><a class="btn btn-l" href="{key}/">{nazwa}: wszystkie cykle <small>({len(cykle)} cykli, {ile} prac)</small></a></p>
 </div>
</section>'''

liczba = sum(len(v) for v in P.values())
osoba = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Andrzej Zujewicz', 'url': BAZA,
         'jobTitle': 'artysta malarz, grafik, rysownik, fotograf', 'birthDate': '1971', 'birthPlace': 'Zabrze',
         'alumniOf': 'Akademia Sztuk Pięknych w Krakowie', 'email': 'mailto:zujewicz@poczta.onet.pl',
         'sameAs': ['https://pl.wikipedia.org/wiki/Andrzej_Zujewicz', 'https://www.saatchiart.com/andrzejzet']}

glowna = f'''
<section class="hero" aria-labelledby="h1">
 <figure class="pas">
  <img src="{H}-1600.webp" srcset="{H}-760.webp 760w, {H}-1100.webp 1100w, {H}-1600.webp 1600w, {H}-2252.webp 2252w" sizes="(max-width: 700px) 230vw, 100vw" width="2252" height="696" fetchpriority="high" alt="Autoportret wielokrotny, cztery profile artysty na turkusowym, pomarańczowym, żółtym i miętowym tle">
 </figure>
 <div class="w hero-txt">
  <h1 id="h1">Andrzej Zujewicz<span>malarstwo, fotografia, grafika, rysunek</span></h1>
  <div class="hero-r">
   <p class="mysl">„Dzieło powinno poruszyć, zaciekawić i skłonić do myślenia.”</p>
   <p class="etyk"><i>Autoportret wielokrotny</i>, wieloptyk, olej, płótno, 50x160&nbsp;cm, 2013</p>
   <a class="btn" href="malarstwo/">Zobacz prace</a>
  </div>
 </div>
</section>

<section class="wstep" aria-label="O twórczości">
 <div class="w wstep-in">
  <p class="lead">W twórczości odnoszę się do człowieka. Inspiruje mnie przyroda, moc żywiołów, świat zwierząt, to, co powtarzalne, cykliczne, ziemskie lub nieziemskie. Uwielbiam malarstwo, fotografię, grafikę i rysunek - to mój język komunikacji z odbiorcą, dający ogromne możliwości wyrazu i dużo satysfakcji.</p>
  <ul class="drogi">
   <li><a href="malarstwo/"><b class="k2"></b>Malarstwo<small>{sum(len(P[k]) for k, s, c in DZIALY[0][4])} prac w 9 cyklach</small></a></li>
   <li><a href="fotografia/"><b class="k1"></b>Fotografia<small>{sum(len(P[k]) for k, s, c in DZIALY[1][4])} fotografii w 8 cyklach</small></a></li>
   <li><a href="grafika/"><b class="k3"></b>Grafika<small>{sum(len(P[k]) for k, s, c in DZIALY[2][4])} prac, ilustracje i plakaty</small></a></li>
   <li><a href="rysunek/"><b class="k4"></b>Rysunek<small>{sum(len(P[k]) for k, s, c in DZIALY[3][4])} rysunków w 3 cyklach</small></a></li>
  </ul>
 </div>
</section>
{skroty}
<section class="omnie" aria-labelledby="h-om">
 <div class="w om-in">
  <figure class="om-fot">
   <a href="img/p/malarstwo-notatnik-osobisty-14-2.webp" data-w="700" data-h="700" data-cap="Duoportret, dyptyk, olej, płyta, 160x160 cm, 2015"><img src="img/p/malarstwo-notatnik-osobisty-14-2-m.webp" srcset="img/p/malarstwo-notatnik-osobisty-14-2-m.webp 480w, img/p/malarstwo-notatnik-osobisty-14-2.webp 700w" sizes="(max-width: 700px) 92vw, 480px" width="480" height="480" loading="lazy" alt="Duoportret, dyptyk, Andrzej Zujewicz"></a>
   <figcaption><i>Duoportret</i><span>dyptyk, olej, płyta, 160x160 cm, 2015</span></figcaption>
  </figure>
  <div class="om-txt">
   <h2 id="h-om">O mnie</h2>
   <p>Urodziłem się w 1971 roku w Zabrzu. Studiowałem na Wydziale Grafiki i Malarstwa Akademii Sztuk Pięknych w Krakowie, dyplom z malarstwa obroniłem z wyróżnieniem w pracowni prof. Włodzimierza Kunza.</p>
   <p>Po studiach zamieszkałem w Żubrówce na Suwalszczyźnie. W Suwalskim Ośrodku Kultury zajmuję się edukacją plastyczną, organizuję wystawy, warsztaty i prezentacje.</p>
   <p><a class="link" href="o-mnie.html">Więcej o mnie, nagrody i wyróżnienia</a></p>
  </div>
 </div>
</section>

<section class="wystawy" aria-labelledby="h-wy">
 <div class="w">
  <h2 id="h-wy">Wystawy</h2>
  <p class="podt">Kilkadziesiąt wystaw zbiorowych w kraju i za granicą oraz wystawy indywidualne od 1993 roku. Ostatnie z nich:</p>
  <ol class="indyw">{indyw_html(INDYW[:6])}</ol>
  <p class="dalej"><a class="link" href="wystawy.html">Pełna lista wystaw 1993-2025 ({ile_wystaw} pozycji)</a></p>
 </div>
</section>

<section class="teksty" aria-labelledby="h-te">
 <div class="w">
  <h2 id="h-te">Teksty o twórczości</h2>
  <div class="cytaty">{cytaty_html}</div>
  <p class="dalej"><a class="link" href="teksty.html">Przeczytaj pełne teksty</a></p>
 </div>
</section>

<section class="cta" aria-labelledby="h-cta">
 <div class="w cta-in">
  <h2 id="h-cta">Pytanie o pracę lub wystawę?</h2>
  <p class="mail"><a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a></p>
  <a class="btn" href="kontakt.html">Formularz kontaktowy</a>
 </div>
</section>'''
strony.append(strona('index.html', 'Andrzej Zujewicz - malarstwo, fotografia, grafika, rysunek',
                     'Andrzej Zujewicz, malarz, grafik, rysownik i fotograf z Suwalszczyzny, absolwent ASP w Krakowie. Prace w cyklach, biogram, wystawy i kontakt.',
                     glowna, glowna=True, extra_head=f'<script type="application/ld+json">{json.dumps(osoba, ensure_ascii=False)}</script>'))

glowna_b = glowna.replace(skroty, '', 1)
strona('wariant-glowna.html', 'Andrzej Zujewicz - malarstwo, fotografia, grafika, rysunek',
       'Andrzej Zujewicz, malarz, grafik, rysownik i fotograf z Suwalszczyzny, absolwent ASP w Krakowie. Prace w cyklach, biogram, wystawy i kontakt.',
       glowna_b, glowna=True)

# ---------- działy i cykle ----------
for key, nazwa, nr, opis, cykle in DZIALY:
    pre = '../'
    karty = ''
    for k, slug, c in cykle:
        src, tw, th = okladka(P[k][0], pre)
        n = len(P[k])
        slowo = 'fotografii' if key == 'fotografia' else ('prace' if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else 'prac')
        karty += (f'<li><a class="karta" href="{slug}.html"><span class="ok-img"><img src="{src}" width="{tw}" height="{th}" loading="lazy" decoding="async" alt=""></span>'
                  f'<span class="k-txt"><b>{e(c)}</b><small>{n} {slowo}</small></span></a></li>')
    tresc = f'''
<section class="dzial strona-dzialu d-{key}" aria-labelledby="h-{key}">
 <div class="w">
  {okruszki(pre, [(key + '/', nazwa)])}
  <header class="dz-head">
   <h1 id="h-{key}">{znacznik(nr)}{nazwa}</h1>
   <p>{e(opis)}</p>
  </header>
  <ul class="karty">{karty}</ul>
 </div>
</section>'''
    strony.append(strona(f'{key}/index.html', f'{nazwa} - cykle prac | Andrzej Zujewicz',
                         f'{nazwa} Andrzeja Zujewicza: {", ".join(c for k, s, c in cykle)}. {opis}'[:300], tresc, aktywny=key))

    for i, (k, slug, c) in enumerate(cykle):
        zakl = ''.join(f'<a href="{s}.html"{" aria-current=" + chr(34) + "page" + chr(34) if s == slug else ""}>{e(cc)} <small>{len(P[kk])}</small></a>' for kk, s, cc in cykle)
        prev_ = cykle[i - 1]
        next_ = cykle[(i + 1) % len(cykle)]
        kom = KOMENTARZE.get(k)
        kom_html = ''
        if kom:
            ak = ''.join(f'<p>{a.replace("{pre}", pre)}</p>' for a in kom['akapity'])
            kom_html = f'''
  <aside class="komentarz" aria-labelledby="kom-{slug}">
   <h2 id="kom-{slug}" class="kom-et">Komentarz autora</h2>
   <div class="kom-txt">{ak}<p class="kom-pod">Andrzej Zujewicz</p></div>
  </aside>'''
        n = len(P[k])
        opis_c = kom['opis'] if kom else f'Cykl {c} ({nazwa.lower()}) Andrzeja Zujewicza: {n} prac z podpisami, techniką i wymiarami. Powiększenie w oryginalnej rozdzielczości.'
        tresc = f'''
<section class="dzial strona-cyklu d-{key}" aria-labelledby="h-c">
 <div class="w">
  {okruszki(pre, [(key + '/', nazwa), (f'{key}/{slug}.html', c)])}
  <header class="cy-head">
   <p class="cy-dz">{znacznik(nr)}<a href="./">{nazwa}</a></p>
   <h1 id="h-c">{e(c)}</h1>
  </header>
  <nav class="cykle" aria-label="Cykle: {nazwa.lower()}">{zakl}</nav>{kom_html}
  <div class="sciana">{''.join(kafel(x, c, nazwa, pre) for x in P[k])}</div>
  <nav class="nast" aria-label="Sąsiednie cykle">
   <a href="{prev_[1]}.html"><small>Poprzedni cykl</small>{e(prev_[2])}</a>
   <a href="{next_[1]}.html" class="nx"><small>Następny cykl</small>{e(next_[2])}</a>
  </nav>
 </div>
</section>'''
        strony.append(strona(f'{key}/{slug}.html', f'{c} - {nazwa.lower()} | Andrzej Zujewicz', opis_c, tresc, aktywny=key))

# ---------- O mnie ----------
nagrody = [('2018', 'Honorowa Odznaka „Zasłużony dla Kultury Polskiej”'), ('2014', 'Nagroda Prezydenta Suwałk za działalność wystawienniczą'),
           ('2005', 'Stypendium Prezydenta Suwałk'), ('2002, 2003', 'Finał konkursu Obraz Roku, Art &amp; Business'),
           ('1999', 'Stypendium Ministerstwa Kultury i Sztuki; wyróżnienie na biennale malarstwa Bielska Jesień'),
           ('1996', 'Wyróżnienie w konkursie fotograficznym Images of Europe - Europe Crossing Borders, Holandia')]
tresc = f'''
<section class="omnie strona-tekst" aria-labelledby="h-om">
 <div class="w">
  {okruszki('', [('o-mnie.html', 'O mnie')])}
  <div class="om-in">
   <figure class="om-fot">
    <a href="img/p/malarstwo-notatnik-osobisty-14-2.webp" data-w="700" data-h="700" data-cap="Duoportret, dyptyk, olej, płyta, 160x160 cm, 2015"><img src="img/p/malarstwo-notatnik-osobisty-14-2-m.webp" srcset="img/p/malarstwo-notatnik-osobisty-14-2-m.webp 480w, img/p/malarstwo-notatnik-osobisty-14-2.webp 700w" sizes="(max-width: 700px) 92vw, 480px" width="480" height="480" alt="Duoportret, dyptyk, Andrzej Zujewicz"></a>
    <figcaption><i>Duoportret</i><span>dyptyk, olej, płyta, 160x160 cm, 2015</span></figcaption>
   </figure>
   <div class="om-txt">
    <h1 id="h-om">O mnie</h1>
    <p>Urodziłem się w 1971 roku w Zabrzu. W 1991 roku ukończyłem Państwowe Liceum Sztuk Plastycznych w Katowicach, a w latach 1991-97 studiowałem na Wydziale Grafiki i Malarstwa Akademii Sztuk Pięknych w Krakowie. Dyplom z malarstwa obroniłem w 1997 roku z wyróżnieniem w pracowni prof. Włodzimierza Kunza.</p>
    <p>Po studiach wyjechałem z Krakowa i zamieszkałem w Żubrówce na Suwalszczyźnie. Od 2000 roku pracowałem w Regionalnym Ośrodku Kultury i Sztuki jako instruktor ds. wystawiennictwa, byłem kuratorem Galerii Fotografii PAcamera i Galerii Sztuki Współczesnej Chłodna 20. Dziś w Suwalskim Ośrodku Kultury zajmuję się edukacją plastyczną, organizuję wystawy, warsztaty i prezentacje. Jestem malarzem, rysownikiem, grafikiem i fotografem.</p>
    <p>W swojej twórczości odnoszę się do człowieka. Inspiruje mnie przyroda, głównie zwierzęta, naturalne zjawiska przyrodnicze, żywioły oraz codzienność, to co powtarzalne, cykliczne, ziemskie lub nieziemskie.</p>
    <p>Byłem kuratorem wielu zbiorowych wystaw suwalskich artystów (m.in. Suwalski Salon Sztuki, SOK w sześciu smakach, Chłodne Zaduszki) oraz wystaw Suwalskiej Grupy Twórczej SGT (Mistyka bunkrów, Symetrie i asymetrie, Suwalskie przestrzenie, Świetlne i mroczne).</p>
    <h2>Nagrody i wyróżnienia</h2>
    <ul class="nagrody">{''.join(f'<li><span>{r}</span>{t}</li>' for r, t in nagrody)}</ul>
    <h2>Wystawy</h2>
    <p>Brałem udział w kilkudziesięciu wystawach zbiorowych w kraju i za granicą, m.in. w II Międzynarodowym Biennale Sztuki Skopje w Macedonii, Animalakcjach w Centrum Sztuki Współczesnej Łaźnia w Gdańsku, Aukcjach Młodej Sztuki Desa Modern i Polswiss Art, II Piotrkowskim Biennale Sztuki oraz wystawie i aukcji Sztuka Teraz w Krakowie. Wystawy indywidualne miałem m.in. w Krakowie, Suwałkach, Ełku, Koninie, Sopocie, Świdnicy, Giżycku i Oświęcimiu, a także w Niemczech.</p>
    <p><a class="link" href="wystawy.html">Pełna lista wystaw 1993-2025</a></p>
   </div>
  </div>
 </div>
</section>'''
strony.append(strona('o-mnie.html', 'O mnie - biogram artysty | Andrzej Zujewicz',
                     'Andrzej Zujewicz: urodzony w 1971 r. w Zabrzu, absolwent ASP w Krakowie (pracownia prof. W. Kunza), mieszka na Suwalszczyźnie. Biogram, nagrody i wyróżnienia.', tresc, aktywny='o-mnie'))

# ---------- Wystawy ----------
pelna = ''.join(f'<div class="rok"><h3>{r}</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in L) + '</ul></div>' for r, L in sorted(lata.items(), reverse=True))
tresc = f'''
<section class="wystawy strona-tekst" aria-labelledby="h-wy">
 <div class="w">
  {okruszki('', [('wystawy.html', 'Wystawy')])}
  <h1 id="h-wy">Wystawy</h1>
  <p class="podt">Kilkadziesiąt wystaw zbiorowych w kraju i za granicą, m.in. Biennale Sztuki w Skopje, Animalakcje w CSW Łaźnia w Gdańsku, aukcje Desa Modern i Polswiss Art, „Sztuka Teraz” w Muzeum Narodowym w Krakowie, oraz wystawy indywidualne od 1993 roku.</p>
  <h2 class="sek">Wybrane wystawy indywidualne</h2>
  <ol class="indyw">{indyw_html(INDYW)}</ol>
  <h2 class="sek">Pełna lista wystaw 1993-2025 <small>({ile_wystaw} pozycji)</small></h2>
  <div class="lata">{pelna}</div>
 </div>
</section>'''
strony.append(strona('wystawy.html', 'Wystawy 1993-2025 | Andrzej Zujewicz',
                     f'Wystawy indywidualne i zbiorowe Andrzeja Zujewicza w latach 1993-2025: {ile_wystaw} pozycji, m.in. Sopot, Kraków, Suwałki, Skopje, Gdańsk.', tresc, aktywny='wystawy'))

# ---------- Teksty ----------
TEKSTY = [
    ('dr Katarzyna Zimna', 'artystka i teoretyk sztuki, adiunkt w Instytucie Architektury Tekstyliów Politechniki Łódzkiej', [
        'Andrzej Zujewicz prezentuje niezwykle szczerą, uczciwą i pozbawioną kalkulacji postawę twórczą. Jego obrazy odzwierciedlają głęboko humanistyczne podejście do świata, ludzi i zwierząt. Artysta niezwykle wnikliwie studiuje ludzką naturę i kondycję współczesnego człowieka, uwikłanego w dylematy wynikające z dominacji konsumeryzmu i materializmu, jako podstawowych wyznaczników szczęścia i spełnienia. W swych pracach nie unika nawiązań do kultury masowej, fenomenu, którym żywi się wyobraźnia i który jest nieodłącznym elementem codzienności. Co ciekawe, artysta nie dystansuje się od tzw. ‘kultury niskiej’, jest w pełni świadom swojej fascynacji modami i fetyszami popkultury i wszystkimi pokusami, które niesie życie w ‘globalnej wiosce’. Jednocześnie, pozostaje wierny tradycyjnym wartościom jak rodzina, miłość, wiara. Andrzej czyni swoją sztukę przestrzenią dialogu między tymi dwoma strefami: doraźną, codzienną i uniwersalną, profanum i sacrum. Posiada rzadką umiejętność by to, co robi pozostało świeże, autentyczne, jednocześnie dotykając powszechnie dyskutowanych kwestii. Jest coś lekkiego, przewrotnego w jego pracach, co sprawia, że widz może zobaczyć znane rzeczy i sytuacje z nieoczekiwanego punktu widzenia.',
    ]),
    ('Alicja Słowikowska', 'w latach 1969-1974 studiowała na Akademii Sztuk Pięknych w Warszawie, dyplom na Wydziale Malarstwa u prof. Jana Tarasina, aneks z tkaniny u prof. Wojciecha Sadleya; zajmuje się malarstwem, rysunkiem, tkaniną unikatową, instalacjami, książką artystyczną', [
        'Twórczość Andrzeja Zujewicza nie pozostawia nikogo obojętnym, jak często zdarza się na różnych pokazach. Powstający od 2009 roku cykl „Notatnik osobisty” jest istotnym etapem jego artystycznej drogi. Kompozycje malarsko-kolażowe i fotografie, pełne są znaczeń, zostają w pamięci, bowiem wypływają z autentycznego przeżycia. Artysta koncentruje uwagę na badaniu siebie, własnych inspiracji i relacji ze światem. Sam mówi, że (…) Dzieło powinno poruszyć, zaciekawić i skłonić do myślenia. (…)',
        'Do sfery uczuć, nostalgicznych wspomnień należą obrazy: „Julcia”, „Marek”, „Drabina next”, „Nasz owoc”. Symboliczny nurt reprezentują: „Ciężki kawał chleba”, „Chleb powszedni”, „Mortis”, „Wolność”.',
        'Artysta umiejętnie operuje całą gamą odpowiednich środków ekspresji artystycznej, znaków, symboli, motywów, co z kontrastami koloru i lapidarnymi dużymi i małymi formami powodują u widza stany napięć i różnych emocji. Dodać muszę, że w wielu obrazach syntetyczna forma i jasny przekaz zbliża je do plakatu.',
        'Ewolucja, przemiana widoczna jest szczególnie w pracach gdzie zwierzęta domowe są głównymi bohaterami. Pamiętam do dzisiaj optymistyczne w wyrazie, malarskie, fakturowe i rozedrgane obrazy z lat 1999-2004, szczególnie widoczne w portretach ptaków - kogutów i psów malowanych zamaszyście i z pazurem.',
        'Obecne dzieła artysty cechuje skupienie i oszczędność. Kompozycja jest bardzo przemyślana w każdym istotnym detalu.',
        'Na szczególną uwagę zasługują fotografie Andrzeja - czarno-białe, ujęte w graficznych cyklach „Śląsk” i „Wigierskie Memento Mori” oraz bardzo niepokojące surrealistyczne fotomontaże. Natomiast barwne fotografie są malarskie np. cykl „Ślady życia”. Zmiana punktów obserwacji i troska o los zwierząt, obrazy obojętności i rozpadu, wszystko złożyło się na obrazy wstrząsającej martwej natury zwierząt wgniecionych w ziemię i szosę.',
        'Podsumowując, w swoich kompozycjach, fotografiach artysta zostawia to co najważniejsze niejako poza obrazem, przez to odkrywamy w nich kolejne warstwy znaczeń.',
        'Słowa Maslowa z książki pt. „The Need for Creative People” doskonale charakteryzują twórczość Andrzeja Zujewicza, cytowane w wolnym tłumaczeniu:',
        '(…) Wyobraźnia artystyczna to między innymi umiejętność nadania nowej formy starej treści, czyli nowego ujęcia tematu. (…) Istotne dla dzieła musi być zespolenie czynnika abstrakcyjnego z humanistycznym, musi ono nabrać znaczenia głębszego, łączy ład i zaskoczenie, intelekt i wyobraźnię, wszystko to co świadome i nieświadome (…)',
    ]),
    ('Halina Mackiewicz', 'główny instruktor ds. edukacji plastycznej w Suwalskim Ośrodku Kultury', [
        'Obserwuję rozwój twórczy Andrzeja Zujewicza od wielu lat. Jego fascynację życiem codziennym można dostrzec w licznych jego pracach. W swojej twórczości podejmuje tematy związane z egzystencją człowieka, z jego kondycją psychofizyczną.',
        'Zręcznie wplata w swoje wizje elementy humorystyczne, puszczając do widza „oczko”. Przedmioty, które maluje są wyrazicielami otaczającej rzeczywistości bez lukru i pomady. Stosuje znaki i symbole, bez których we współczesnym świecie nie da się żyć. W świecie obrazkowej, komputerowej egzystencji artysta zręcznie podejmuje walkę o wyższe wartości.',
        'W pracach Andrzeja Zujewicza dostrzega się potrzebę nieustających poszukiwań twórczych. Jako wnikliwy obserwator rzeczywistości podejmuje ciągłe wyzwania i pracuje z tytanicznym zapałem, szukając nowych środków wyrazu.',
        'Wierzę, że kolejne cykle malarskie staną się ciekawą interpretacją osobowości twórczej, wzbogacą odbiorcę nie tylko w Polsce, ale i za granicą.',
    ]),
    ('Zdzisław Jaroszek', 'artysta malarz, były dyrektor BWA w Suwałkach, w latach 1977-94 komisarz organizacyjny Spotkań Wigierskich „Kultura i Środowisko”', [
        'Cykl „Zwierzęta domowe” Andrzeja Zujewicza jest chyba jedynym o tej tematyce cyklem we współczesnym malarstwie polskim. „Zwierzęta domowe” hodowlane i te, których człowiek nie hoduje, a nawet je tępi, jak gryzonie, są tematem pracy twórczej artysty. Zujewicz jest doskonałym portrecistą zwierząt domowych. Trafnie też ukazuje je w sytuacjach życiowych, rzeczywistościach zagrożeń.',
        'Fascynacja Suwalszczyzną stała się inspiracją twórczą artysty. Z jednej strony twórczość jego jest protestem przeciw zagrożeniom środowiska naturalnego, a z drugiej jest to hołd naturze.',
        'W obrazach jego każde zwierzątko, małe i duże zwierzę, ma niepowtarzalną pełnię własnej przestrzeni. Andrzej Zujewicz uzyskuje to z dużą łatwością przy pomocy środków plastycznych, używając soczystych barw. Malarstwo jego jest tak realistyczne jak jego fotografia, lecz jest w nich swoisty klimat. To tak jakby malował naturę, czując ją wszystkimi zmysłami, a wersje cyklu „Zwierzęta domowe”, mimo różnych ujęć i prób warsztatu, zbliżają odbiorcę do natury i zmuszają do refleksji nad życiem.',
    ]),
]
spis = ''.join(f'<li><a href="#t{i}">{e(a)}</a></li>' for i, (a, o, t) in enumerate(TEKSTY))
art = ''.join(f'<article class="tekst" id="t{i}"><div class="kom-txt">' + ''.join(f'<p>{e(p)}</p>' for p in t)
              + f'</div><footer><b>{e(a)}</b><small>{e(o)}</small></footer></article>' for i, (a, o, t) in enumerate(TEKSTY))
tresc = f'''
<section class="teksty strona-tekst" aria-labelledby="h-te">
 <div class="w">
  {okruszki('', [('teksty.html', 'Teksty')])}
  <h1 id="h-te">Teksty o twórczości</h1>
  <ul class="spis">{spis}</ul>
  {art}
 </div>
</section>'''
strony.append(strona('teksty.html', 'Teksty o twórczości | Andrzej Zujewicz',
                     'Teksty krytyczne o twórczości Andrzeja Zujewicza: dr Katarzyna Zimna, Alicja Słowikowska, Halina Mackiewicz, Zdzisław Jaroszek.', tresc, aktywny='teksty'))

# ---------- Kontakt ----------
tresc = f'''
<section class="kontakt strona-tekst" aria-labelledby="h-ko">
 <div class="w">
  {okruszki('', [('kontakt.html', 'Kontakt')])}
  <div class="ko-in">
   <div>
    <h1 id="h-ko">Kontakt</h1>
    <p>W sprawie prac, wystaw i zamówień najlepiej napisać:</p>
    <p class="mail"><a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a></p>
    <h2>Prace w galeriach online</h2>
    <ul class="linki">
     <li><a href="https://www.saatchiart.com/andrzejzet" rel="noopener">Saatchi Art</a></li>
     <li><a href="http://www.gallerystore.pl/andrzej-zujewicz-2" rel="noopener">Gallery Store</a></li>
     <li><a href="http://www.touchofart.eu/Andrzej-Zujewicz/" rel="noopener">Touch of Art</a></li>
     <li><a href="https://pl.wikipedia.org/wiki/Andrzej_Zujewicz" rel="noopener">Wikipedia</a></li>
    </ul>
    <h2>Relacje z wernisaży</h2>
    <ul class="linki">
     <li><a href="https://youtu.be/rv5tnJ60D-8" rel="noopener">Galeria Delfiny, Warszawa</a></li>
     <li><a href="https://www.youtube.com/watch?v=Lk8nhYvofLQ" rel="noopener">Naturalnie, GSW Chłodna 20</a></li>
     <li><a href="https://www.youtube.com/watch?v=wpT7vFFBRKI" rel="noopener">Dosłownie, galeria Patio</a></li>
    </ul>
   </div>
   <form class="form" onsubmit="event.preventDefault();this.querySelector('.ok').hidden=false">
    <h2>Zapytanie o pracę</h2>
    <label>Imię i nazwisko<input name="imie" autocomplete="name" required></label>
    <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
    <label>Której pracy dotyczy pytanie<input name="praca" placeholder="np. Huk, 2019"></label>
    <label>Wiadomość<textarea name="tresc" rows="5" required></textarea></label>
    <label class="zgoda"><input type="checkbox" required> <span>Zapoznałem się z <a href="polityka-prywatnosci.html">polityką prywatności</a>. Dane z formularza służą wyłącznie do odpowiedzi na wiadomość.</span></label>
    <button class="btn" type="submit">Wyślij wiadomość</button>
    <p class="ok" hidden>Formularz pokazowy: w podglądzie wiadomość nie jest wysyłana.</p>
   </form>
  </div>
 </div>
</section>'''
strony.append(strona('kontakt.html', 'Kontakt | Andrzej Zujewicz',
                     'Kontakt z Andrzejem Zujewiczem w sprawie prac, wystaw i zamówień: zujewicz@poczta.onet.pl. Prace w galeriach online i relacje z wernisaży.', tresc, aktywny='kontakt'))

# ---------- Polityka prywatności ----------
tresc = f'''
<section class="strona-tekst polityka" aria-labelledby="h-pp">
 <div class="w">
  {okruszki('', [('polityka-prywatnosci.html', 'Polityka prywatności')])}
  <h1 id="h-pp">Polityka prywatności</h1>
  <div class="kom-txt">
   <h2>Administrator danych</h2>
   <p>Administratorem danych osobowych przekazanych przez stronę andrzejzujewicz.pl jest Andrzej Zujewicz. Kontakt w sprawie danych: <a href="mailto:zujewicz@poczta.onet.pl">zujewicz@poczta.onet.pl</a>.</p>
   <h2>Formularz kontaktowy i e-mail</h2>
   <p>Dane podane w formularzu lub w wiadomości e-mail (imię i nazwisko, adres e-mail, treść wiadomości) są wykorzystywane wyłącznie do udzielenia odpowiedzi i prowadzenia dalszej korespondencji (art. 6 ust. 1 lit. f RODO). Dane nie są sprzedawane ani przekazywane innym podmiotom, poza dostawcą hostingu i poczty, który przechowuje je w imieniu administratora. Wiadomości są przechowywane przez czas potrzebny do prowadzenia korespondencji.</p>
   <h2>Pliki cookies</h2>
   <p>Strona używa tylko plików niezbędnych do jej działania. Ustawienia plików cookies można zmienić w przeglądarce.</p>
   <h2>Prawa osoby, której dane dotyczą</h2>
   <p>Każdej osobie przysługuje prawo dostępu do swoich danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, wniesienia sprzeciwu oraz skargi do Prezesa Urzędu Ochrony Danych Osobowych.</p>
  </div>
 </div>
</section>'''
strony.append(strona('polityka-prywatnosci.html', 'Polityka prywatności | Andrzej Zujewicz',
                     'Polityka prywatności strony andrzejzujewicz.pl: administrator danych, formularz kontaktowy, pliki cookies i prawa osób.', tresc))

# ---------- zasoby ----------
shutil.copy(os.path.join(SRC, 'styl.css'), os.path.join(ROOT, 'styl.css'))
shutil.copy(os.path.join(SRC, 'strona.js'), os.path.join(ROOT, 'strona.js'))
mapa = ''.join(f'<url><loc>{BAZA}{s.replace("index.html", "")}</loc></url>' for s in strony)
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf8').write(
    f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{mapa}</urlset>')
print('stron:', len(strony), 'prac:', liczba)
