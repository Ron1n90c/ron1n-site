# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""The website in seven languages (Ron1n, 25 Dec 2026): English is the source, every other language has its own address (/de/, /fr/, /es/, /it/, /pt/, /ro/).
tools/lang/<code>.json holds {English unit: translation}. A unit is one sentence or label: inline tags are <1>..</1>, numbers and versions {0}, dates {d}, so a
release does not break it. A unit without a translation stops the site build (python3 tools/i18n.py lists them). Spell names: official client names."""
import json, os, re, sys, html
H = os.path.dirname(os.path.abspath(__file__)); PUB = os.path.join(H, '..', 'public')
LANGS = [('en', 'English'), ('de', 'Deutsch'), ('fr', 'Français'), ('es', 'Español'), ('it', 'Italiano'), ('pt', 'Português'), ('ro', 'Română')]
PAGES = ['index.html', 'guide.html', 'classes.html', 'retail.html', 'forever.html', 'tools.html', 'report.html', 'status.html', 'client.html', 'reports.html', 'about.html',
         'results.html', 'learned.html', 'known-issues.html', 'review.html', 'privacy.html', 'terms.html', 'cookies.html', 'copyright.html']   # 27 Dec 2026: every page in every language
LEGAL = {'privacy.html', 'terms.html', 'cookies.html', 'copyright.html'}
MSHORT = {'de': 'Dez.', 'fr': 'déc.', 'es': 'dic', 'it': 'dic', 'pt': 'dez', 'ro': 'dec'}   # the only month in short form so far
REVIEW_JS = ['Please try again.', 'Login stopped. Nothing was saved.', 'The login did not finish. Please try again.', 'Thank you! Ron1n reads it before it appears.', 'Your review is online.', 'This one is not online. You can change it and send it again.', 'No reviews yet.', 'Pick your stars first.', 'The reviews could not load. Please try again in a minute.', 'Yes, delete my account and all my reviews']
def pages(): return PAGES + sorted('class/' + f for f in os.listdir(PUB + '/class') if f.endswith('.html'))
INL = {'b', 'i', 'em', 'strong', 'code', 'kbd', 'a', 'span', 'small', 'br', 'u', 'sup', 'time'}
SKIP = {'script', 'style', 'svg', 'textarea', 'template', 'noscript'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'source', 'hr', 'wbr', 'path', 'use'}
TOK = re.compile(r'<!--.*?-->|<!doctype[^>]*>|<(/?)([a-zA-Z][\w-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*)>', re.S | re.I)
MON = 'January February March April May June July August September October November December'.split()
MONTHS = {'de': 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember', 'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
          'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre', 'it': 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
          'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro', 'ro': 'ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie'}
DATE = re.compile(r'\b(\d{1,2}) (%s) (\d{4})\b' % '|'.join(MON)); NUM = re.compile(r'(?<![\w<{/])\d[\d.,:]*\d|(?<![\w<{/])\d')
def date(l, m):
    x = MONTHS[l].split()[MON.index(m[1])]
    return {'de': f'{m[0]}. {x} {m[2]}', 'es': f'{m[0]} de {x} de {m[2]}', 'pt': f'{m[0]} de {x} de {m[2]}'}.get(l, f'{m[0]} {x} {m[2]}')
def key(t):
    """text with <n> tags -> (unit, dates, numbers)"""
    t = ' '.join(t.split()); D = []; N = []
    t = DATE.sub(lambda m: D.append(m.groups()) or '{d}', t)
    return NUM.sub(lambda m: N.append(m.group()) or '{%d}' % (len(N) - 1), t), D, N
def nodes(h):
    """html -> flat list: ('x', raw) text, ('o', tag, raw) open, ('c', tag, raw) close, ('r', raw) kept as it is (scripts, comments)"""
    o = []; p = 0; skip = None
    for m in TOK.finditer(h):
        if skip:
            if m.group(2) and m.group(1) and m.group(2).lower() == skip: o.append(['r', h[p:m.end()]]); p = m.end(); skip = None
            continue
        if m.start() > p: o.append(['x', h[p:m.start()]])
        p = m.end(); t = (m.group(2) or '').lower()
        if not t: o.append(['r', m.group()])
        elif m.group(1): o.append(['c', t, m.group()])
        elif t in SKIP: skip = t; p = m.start()
        else: o.append(['v' if t in VOID and t != 'br' else 'o', t, m.group()])
    if p < len(h): o.append(['r' if skip else 'x', h[p:]])
    return o
LET = re.compile(r'[^\W\d_]{2}')
def walk(N, f):
    """calls f(text with numbered tags) for every unit and puts the answer back"""
    out = []; i = 0
    def run(j):   # end of the run of text and inline tags that starts at j
        d = []; k = j
        while k < len(N):
            n = N[k]
            if n[0] == 'x': pass
            elif n[0] == 'o' and n[1] in INL:
                if n[1] != 'br': d.append(n[1])
            elif n[0] == 'c' and n[1] in INL and d and d[-1] == n[1]: d.pop()
            else: break
            k += 1
        while d:   # an inline tag that holds a block: the run ends before it
            k -= 1; n = N[k]
            if n[0] == 'c': d.append(n[1])
            elif n[0] == 'o' and n[1] != 'br': d.pop()
        return k
    def unit(a, b):
        S = N[a:b]; dep = 0; bare = False
        for n in S:
            if n[0] == 'x' and dep == 0 and LET.search(html.unescape(n[1])): bare = True
            if n[0] == 'o' and n[1] != 'br': dep += 1
            if n[0] == 'c': dep -= 1
        if not bare:   # only tags next to each other (links, labels): each one by itself
            q = a
            while q < b:
                n = N[q]
                if n[0] == 'o' and n[1] != 'br':
                    e = q; d = 0
                    while True:
                        if N[e][0] == 'o' and N[e][1] != 'br': d += 1
                        if N[e][0] == 'c': d -= 1
                        if d == 0: break
                        e += 1
                    out.append(n[2]); unit(q + 1, e); out.append(N[e][2]); q = e + 1
                else: out.append(n[1] if n[0] == 'x' else n[2]); q += 1
            return
        T = []; st = []; s = ''
        for n in S:
            if n[0] == 'x': s += n[1]
            elif n[0] == 'o':
                T.append(n[2]); i = len(T)
                if n[1] == 'br': s += '<%d/>' % i
                else: s += '<%d>' % i; st.append(i); T.append(None)
            else: i = st.pop(); T[i] = n[2]; s += '</%d>' % i
        lead = re.match(r'\s*', s).group(); tail = re.search(r'\s*$', s).group(); r = f(html.unescape(s.strip()).replace('\u00a0', ' '))
        if r is None: r = s.strip()
        else:
            r = r.replace('&', '&amp;'); r = re.sub(r'<(?!/?\d+/?>)', '&lt;', r)
        r = re.sub(r'<(\d+)/>', lambda m: T[int(m.group(1)) - 1], r); r = re.sub(r'<(\d+)>', lambda m: T[int(m.group(1)) - 1], r); r = re.sub(r'</(\d+)>', lambda m: T[int(m.group(1))], r)
        out.append(lead + r + tail)
    while i < len(N):
        n = N[i]
        if n[0] == 'x' or n[0] == 'o' and n[1] in INL:
            e = run(i)
            if e > i: unit(i, e); i = e; continue
        out.append(n[1] if n[0] in 'xr' else n[2]); i += 1
    s = ''.join(out)
    def at(m):
        def a(z):
            v = html.unescape(z.group(2))
            if not LET.search(v): return z.group()
            r = f(v); return z.group() if r is None else z.group(1) + '"' + html.escape(r) + '"'
        if not m.group(2) or m.group(1): return m.group()
        g = re.sub(r'(\s(?:aria-label|alt|placeholder|title|data-t)=)"([^"]*)"', a, m.group(3))
        if m.group(2) and m.group(2).lower() == 'meta' and re.search(r'name="description"|og:title|og:description', g): g = re.sub(r'(\scontent=)"([^"]*)"', a, g)
        return m.group() if not m.group(2) else '<' + m.group(1) + m.group(2) + g + '>'
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>)', s, flags=re.S)
    return ''.join(p if k % 2 else TOK.sub(at, p) for k, p in enumerate(parts))

# ---------- names the game itself has (official client names); Romanian keeps every skill, class and spec in English (Ron1n, 25 Dec 2026)
_C = 'Death Knight|Demon Hunter|Druid|Hunter|Mage|Monk|Paladin|Priest|Rogue|Shaman|Warlock|Warrior'.split('|')
CLASS = {'de': 'Todesritter|Dämonenjäger|Druide|Jäger|Magier|Mönch|Paladin|Priester|Schurke|Schamane|Hexenmeister|Krieger', 'fr': 'Chevalier de la mort|Chasseur de démons|Druide|Chasseur|Mage|Moine|Paladin|Prêtre|Voleur|Chaman|Démoniste|Guerrier',
         'es': 'Caballero de la Muerte|Cazador de demonios|Druida|Cazador|Mago|Monje|Paladín|Sacerdote|Pícaro|Chamán|Brujo|Guerrero', 'it': 'Cavaliere della Morte|Cacciatore di Demoni|Druido|Cacciatore|Mago|Monaco|Paladino|Sacerdote|Ladro|Sciamano|Stregone|Guerriero',
         'pt': 'Cavaleiro da Morte|Caçador de Demônios|Druida|Caçador|Mago|Monge|Paladino|Sacerdote|Ladino|Xamã|Bruxo|Guerreiro'}
CLASS = {l: dict(zip(_C, v.split('|'))) for l, v in CLASS.items()}
_S = 'Blood|Unholy|Frost|Vengeance|Havoc|Guardian|Feral|Balance|Restoration|Bear|Cat|Beast Mastery|Marksmanship|Survival|Arcane|Fire|Brewmaster|Windwalker|Mistweaver|Protection|Holy|Retribution|Shadow|Assassination|Outlaw|Subtlety|Combat|Elemental|Enhancement|Affliction|Demonology|Destruction|Arms|Fury'.split('|')
SPEC = {'de': 'Blut|Unheilig|Frost|Rachsucht|Verwüstung|Wächter|Wildheit|Gleichgewicht|Wiederherstellung|Bär|Katze|Tierherrschaft|Treffsicherheit|Überleben|Arkan|Feuer|Braumeister|Windläufer|Nebelwirker|Schutz|Heilig|Vergeltung|Schatten|Meucheln|Gesetzlosigkeit|Täuschung|Kampf|Elementar|Verstärkung|Gebrechen|Dämonologie|Zerstörung|Waffen|Furor',
        'fr': 'Sang|Impie|Givre|Vengeance|Dévastation|Gardien|Farouche|Équilibre|Restauration|Ours|Félin|Maîtrise des bêtes|Précision|Survie|Arcanes|Feu|Maître brasseur|Marche-vent|Tisse-brume|Protection|Sacré|Vindicte|Ombre|Assassinat|Hors-la-loi|Finesse|Combat|Élémentaire|Amélioration|Affliction|Démonologie|Destruction|Armes|Fureur',
        'es': 'Sangre|Profano|Escarcha|Venganza|Devastación|Guardián|Feral|Equilibrio|Restauración|Oso|Felino|Bestias|Puntería|Supervivencia|Arcano|Fuego|Maestro cervecero|Viajero del viento|Tejedor de niebla|Protección|Sagrado|Reprensión|Sombra|Asesinato|Forajido|Sutileza|Combate|Elemental|Mejora|Aflicción|Demonología|Destrucción|Armas|Furia',
        'it': 'Sangue|Empietà|Gelo|Vendetta|Rovina|Guardiano|Aggressività Ferina|Equilibrio|Rigenerazione|Orso|Felino|Affinità Animale|Precisione di Tiro|Sopravvivenza|Arcano|Fuoco|Mastro Birraio|Impeto|Misticismo|Protezione|Sacro|Castigo|Ombra|Assassinio|Fuorilegge|Scaltrezza|Combattimento|Elementale|Potenziamento|Afflizione|Demonologia|Distruzione|Armi|Furia',
        'pt': 'Sangue|Profano|Gélido|Vingança|Devastação|Guardião|Feral|Equilíbrio|Restauração|Urso|Felino|Domínio das Feras|Precisão|Sobrevivência|Arcano|Fogo|Mestre Cervejeiro|Andarilho do Vento|Tecelão da Névoa|Proteção|Sagrado|Retribuição|Sombra|Assassinato|Fora da Lei|Subterfúgio|Combate|Elemental|Aperfeiçoamento|Suplício|Demonologia|Destruição|Armas|Fúria'}
SPEC = {l: dict(zip(_S, v.split('|'))) for l, v in SPEC.items()}
for l in SPEC: assert len(CLASS[l]) == 12 and len(SPEC[l]) == len(_S), l
W = {  # one target, n targets, all targets, heal, group heal, "or", first version, title, description
 'de': ('ein Ziel', '{0} oder mehr Ziele', 'alle Ziele', 'Heilung', 'Gruppenheilung', 'oder', 'PvP, erste Version', 'GSE-Makros für {c}', 'Kostenlose GSE-Makros für {c} von Ronin für {w}: deine Tasten, Talente zum Kopieren, bei jeder Version getestet.', 'und'),
 'fr': ('une cible', '{0} cibles ou plus', 'toutes les cibles', 'soin', 'soin de groupe', 'ou', 'JcJ, première version', 'Macros GSE {c}', 'Macros GSE gratuites {c} par Ronin pour {w} : tes touches, talents à copier, testées à chaque version.', 'et'),
 'es': ('un objetivo', '{0} o más objetivos', 'todos los objetivos', 'sanación', 'sanación de grupo', 'o', 'JcJ, primera versión', 'Macros GSE de {c}', 'Macros GSE gratis de {c} por Ronin para {w}: tus teclas, talentos para copiar, probadas en cada versión.', 'y'),
 'it': ('un bersaglio', '{0} o più bersagli', 'tutti i bersagli', 'cura', 'cura di gruppo', 'o', 'PvP, prima versione', 'Macro GSE per {c}', 'Macro GSE gratuite per {c} di Ronin per {w}: i tuoi tasti, talenti da copiare, testate a ogni versione.', 'e'),
 'pt': ('um alvo', '{0} ou mais alvos', 'todos os alvos', 'cura', 'cura em grupo', 'ou', 'JxJ, primeira versão', 'Macros GSE de {c}', 'Macros GSE grátis de {c} do Ronin para {w}: suas teclas, talentos para copiar, testadas em cada versão.', 'e'),
 'ro': ('o țintă', '{0} sau mai multe ținte', 'toate țintele', 'heal', 'heal de grup', 'sau', 'PvP, prima versiune', 'Macro-uri GSE pentru {c}', 'Macro-uri GSE gratuite pentru {c} de la Ronin, pentru {w}: tastele tale, talente de copiat, testate la fiecare versiune.', 'și')}
SUF = ('one target', '{0} or more targets', 'all targets', 'heal', 'group heal')
KEEP = {'RONIN', 'Ronin', 'Ronin Tools', 'GSE United <1>Creator Team</1>', 'In all string Null is red not work.', 'Ko-fi', 'Patreon', 'Retail', 'WoW: Forever', 'CurseForge', 'GSE United', '<1>[Say]:</1> /ronin<3></3>', 'Tank', 'DPS',
        'Import Selected', 'PvP', 'Retail · Midnight', 'Mythic+', 'Raid', 'Delve', 'Beginner', 'Leveling', 'Shift', 'Ctrl', 'Alt', 'Ronin <1>Tools</1>', 'Ronin Analyzer', 'Made with help from Ronin Tools · ron1n.cc/tools', '!GSE3!...', 'rep',
        'Ronin {0} (Retail {1}, Forever {2}) | GSE ...', 'Mythic+, Raid, Delve, Beginner, Leveling', 'Version', 'Devourer', 'Shockadin', 'Support', 'Import', 'Heal', 'Discord'}
RO_KEEP = re.compile(r'Tank(, Damage)?(, Healer)?|Damage(, Healer)?|Healer|Interrupt|Crowd control|Dispel|crowd control|interrupt / stun|heal')
LANG = {l: json.load(open(H + '/lang/%s.json' % l)) for l, _ in LANGS if l != 'en'}; SPELL = json.load(open(H + '/lang/spells.json')); JSU = json.load(open(H + '/lang/js.json'))
_cds = json.load(open(PUB + '/assets/cds.json')); KNOWN = {x[0] for w in _cds.values() for x in w.values()} | set(SPELL['de'])
def spell(l, s): return SPELL.get(l, {}).get(s, s)
def tr(l, k, miss=None):
    """one unit in one language; None = stays as it is"""
    T = LANG[l]; w = W[l]
    if k in T: return re.sub(r'\{=([^}]*)\}', lambda m: spell(l, m.group(1)), T[k])
    if k in KEEP or re.fullmatch(r'Ronin[A-Z]\w+|/\w+[\w ]*|Ronin - GSE SUITE: free Tank.*', k) or l == 'ro' and RO_KEEP.fullmatch(k): return None
    if k in SPEC.get(l, {}): return SPEC[l][k]
    if k in CLASS.get(l, {}): return CLASS[l][k]
    if k in KNOWN: return spell(l, k)
    if l == 'ro' and (k in _S or k in _C or k in ('Devourer',)): return None
    # What we fixed and Known issues: "title<1>fixed in 5.7.0 · 27 Dec 2026</1>" and "WoW: Forever: text"
    m = re.fullmatch(r'([^<]+)<1>(?:(fixed|better|changed) in ([^<]+)|(known|open|watching|one game option))</1>', k)
    if m:
        t = tr(l, m.group(1), miss); a = tr(l, (m.group(2) + ' in') if m.group(2) else m.group(4), miss); q = (m.group(3) or '').replace(' Dec ', ' ' + MSHORT[l] + ' ')
        return None if a is None else (t or m.group(1)) + '<1>' + a + (' ' + q if q else '') + '</1>'
    m = re.fullmatch(r'(Retail|WoW: Forever|Both|ron1n\.cc): (.+)', k)
    if m and miss is not None:
        t = tr(l, m.group(2), miss); a = m.group(1) if m.group(1) != 'Both' else tr(l, 'Both games', miss)
        return (a or m.group(1)) + ': ' + (t or m.group(2))
    m = re.fullmatch(r'(.+), (%s)' % '|'.join(map(re.escape, SUF)), k)
    if m: return m.group(1) + ', ' + w[SUF.index(m.group(2))]
    m = re.fullmatch(r'([^<]+)<1>(.+)</1>', k)
    if m and (m.group(1) in _S or m.group(1) in ('Devourer', 'Shockadin')):
        b = w[6] if m.group(2) == 'PvP, first version' else (tr(l, m.group(2)) or m.group(2)); return (tr(l, m.group(1)) or m.group(1)) + '<1>' + b + '</1>'
    m = re.fullmatch(r'(%s) GSE Macros · (.+) · Ronin' % '|'.join(_C), k)
    if m: return w[7].replace('{c}', CLASS.get(l, {}).get(m.group(1), m.group(1))) + ' · ' + m.group(2) + ' · Ronin'
    m = re.fullmatch(r'Free (%s) GSE macros by Ronin for (.+?): your keys.*' % '|'.join(_C), k)
    if m: return w[8].replace('{c}', CLASS.get(l, {}).get(m.group(1), m.group(1))).replace('{w}', m.group(2))
    a = re.split(r'(, | or )', k)
    if len(a) > 1 and all(x in KNOWN for x in a[::2]): return ''.join((' ' + w[5] + ' ' if x == ' or ' else x) if i % 2 else spell(l, x) for i, x in enumerate(a))
    if not LET.search(re.sub(r'<[^>]*>|\{\w+\}', '', k)): return None
    if miss is not None: miss.add(k)
    return None
def fill(l, t, D, N):
    D = [date(l, x) for x in D]; t = re.sub(r'\{d\}', lambda m: D.pop(0), t)
    return re.sub(r'\{(\d+)\}', lambda m: N[int(m.group(1))], t)
# ---------- the language button, the texts made by scripts
CSS = '<style>html,body{overflow-x:clip}.lgb{position:fixed;z-index:31;right:18px;top:14px;font:600 .95rem Poppins,system-ui,sans-serif}.lgb>button{display:flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border-radius:13px;border:1px solid var(--line2);background:rgba(12,18,40,.95);color:#fff;font:inherit;cursor:pointer}.lgb>button:hover{border-color:var(--gold)}.lgb ul{position:absolute;right:0;top:52px;margin:0;padding:8px;list-style:none;min-width:190px;border-radius:15px;border:1px solid var(--line2);background:#0b1226;box-shadow:0 24px 60px -12px #000;display:none}.lgb.on ul{display:block}.lgb a{display:flex;justify-content:space-between;gap:16px;padding:11px 14px;border-radius:10px;color:#dbe5ff;text-decoration:none}.lgb a:hover,.lgb a:focus-visible{background:rgba(69,177,255,.16);color:#fff}.lgb a[aria-current]{color:var(--gold)}.lgh{position:fixed;z-index:32;left:50%;bottom:18px;transform:translateX(-50%);display:flex;align-items:center;gap:6px;max-width:calc(100% - 24px);padding:8px 8px 8px 18px;border-radius:16px;border:1px solid var(--gold);background:#0b1226;box-shadow:0 18px 60px -10px #000;font-family:Poppins,sans-serif}.lgh a{white-space:nowrap;color:var(--gold);font-weight:600;padding:9px 0}.lgh button{width:44px;height:44px;border:0;background:none;color:#c9d6f0;font-size:1.5rem;cursor:pointer}@media (max-width:1000px){.lgb{top:9px;right:70px}.lgb>button{min-height:44px;padding:0 11px}}</style>'
GLOBE = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.500c2.600 2.600 3.700 5.400 3.700 8.500s-1.100 5.900-3.700 8.500c-2.600-2.600-3.700-5.400-3.700-8.500S9.400 6.100 12 3.500z"/></svg>'
MIST = {'de': 'Fehler in der Übersetzung gefunden? Sag es uns.', 'fr': 'Une erreur de traduction ? Dis-le-nous.', 'es': '¿Un error de traducción? Dínoslo.', 'it': 'Un errore di traduzione? Diccelo.', 'pt': 'Achou um erro na tradução? Conte pra gente.', 'ro': 'Ai găsit o greșeală de traducere? Spune-ne.'}
COUNTS = {'de': 'Das ist eine Übersetzung. Im Zweifel gilt der englische Text.', 'fr': 'Ceci est une traduction. En cas de doute, le texte anglais fait foi.', 'es': 'Esto es una traducción. En caso de duda, vale el texto en inglés.', 'it': 'Questa è una traduzione. In caso di dubbio vale il testo inglese.', 'pt': 'Esta é uma tradução. Em caso de dúvida, vale o texto em inglês.', 'ro': 'Aceasta este o traducere. Dacă există îndoieli, contează textul în engleză.'}
ASK = {'de': 'Auf Deutsch lesen?', 'fr': 'Lire en français ?', 'es': '¿Leer en español?', 'it': 'Leggere in italiano?', 'pt': 'Ler em português?', 'ro': 'Citești în română?'}
def url(l, p): return ('' if l == 'en' else '/' + l) + '/' + ('' if p == 'index.html' else p)
def button(l, p):
    li = ''.join(f'<li><a href="{url(c, p)}" hreflang="{c}" lang="{c}" data-l="{c}"{" aria-current=true" if c == l else ""}>{n}<span aria-hidden="true">{c.upper()}</span></a></li>' for c, n in LANGS)
    js = """(function(){var b=document.getElementById('lgb'),k=b.firstElementChild,A=%s,L='%s';function st(v){try{if(v===undefined)return localStorage.getItem('ronin-lang');localStorage.setItem('ronin-lang',v)}catch(e){return null}}
function o(x){b.classList.toggle('on',x);k.setAttribute('aria-expanded',x)}k.addEventListener('click',function(e){e.stopPropagation();o(!b.classList.contains('on'))});document.addEventListener('click',function(e){if(!b.contains(e.target))o(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.classList.contains('on')){o(false);k.focus()}});
[].forEach.call(b.querySelectorAll('a'),function(a){a.addEventListener('click',function(){st(a.getAttribute('data-l'));if(location.search||location.hash)a.href=a.getAttribute('href')+location.search+location.hash})});
var want=st(),here=function(l){return b.querySelector('a[data-l='+l+']')};if(L!=='en'&&want!==L)st(L);if(L==='en'&&want&&want!=='en'&&here(want)){location.replace(here(want).getAttribute('href')+location.search+location.hash);return}
if(!want&&L==='en'){var g=(navigator.language||'en').slice(0,2).toLowerCase();if(A[g]){var h=document.createElement('div');h.className='lgh';var a=document.createElement('a');a.href=here(g).getAttribute('href')+location.search+location.hash;a.lang=g;a.textContent=A[g];a.addEventListener('click',function(){st(g)});var x=document.createElement('button');x.type='button';x.setAttribute('aria-label','Close');x.innerHTML='&times;';x.addEventListener('click',function(){st('en');h.remove()});h.appendChild(a);h.appendChild(x);document.body.appendChild(h)}}})()""" % (json.dumps(ASK, ensure_ascii=False), l)
    return f'<div class="lgb" id="lgb"><button type="button" aria-expanded="false" aria-label="Language">{GLOBE}{l.upper()}</button><ul>{li}</ul></div><script>{js}</script>'
def rt(l, p):
    """texts that scripts write into the page: the same dictionary, whole text nodes, numbers and names stay"""
    if p not in ('tools.html', 'report.html', 'status.html', 'index.html', 'review.html') and not p.startswith('class/'): return ''
    U = {k: tr(l, k) for k in (JSU if p in ('tools.html', 'report.html', 'status.html') else REVIEW_JS if p == 'review.html' else ['Copied', '{0} macros', '{0} macro'])}; U = {k: v for k, v in U.items() if v}
    names = {k: v for k, v in list(SPEC.get(l, {}).items()) + list(CLASS.get(l, {}).items())} if l != 'ro' else {}
    return '<script>(function(){var U=' + json.dumps(U, ensure_ascii=False, separators=(',', ':')) + r""",P=[],N=/\d[\d.,:]*\d|\d/g;Object.keys(U).forEach(function(k){if(k.indexOf('{a}')>=0){P.push([new RegExp('^'+k.replace(/[.*+?^$()|[\]\\]/g,'\\$&').replace('{a}','(.+?)').replace('{b}','(.+?)').replace(/\{\d\}/g,'([\\d.,:]+)')+'$'),k])}});
function T(s){var t=s.replace(/\s+/g,' ').trim();if(!t||t.length<3)return s;var n=[],k=t.replace(N,function(x){n.push(x);return'{'+(n.length-1)+'}'}),v=U[k];if(v)return s.replace(/^(\s*)[\s\S]*?(\s*)$/,function(_,a,b){return a+v.replace(/\{(\d)\}/g,function(_,i){return n[i]})+b});
for(var i=0;i<P.length;i++){var m=P[i][0].exec(t);if(m){var q=P[i][1].match(/\{\w\}/g),w=U[P[i][1]];q.forEach(function(x,j){w=w.split(x).join(m[j+1])});return w}}return s}window.RoninT=T;
function W(n){if(n.nodeType==3){var p=n.parentNode;if(p&&/^(SCRIPT|STYLE|TEXTAREA|CODE)$/.test(p.nodeName))return;var v=T(n.data);if(v!==n.data)n.data=v}else if(n.nodeType==1)for(var c=n.firstChild;c;c=c.nextSibling)W(c)}
new MutationObserver(function(l){l.forEach(function(m){if(m.type=='characterData')W(m.target);else[].forEach.call(m.addedNodes,W)})}).observe(document.documentElement,{childList:true,subtree:true,characterData:true})})()</script>"""
def heads(h, l, p):
    alt = ''.join(f'<link rel="alternate" hreflang="{c}" href="https://ron1n.cc{url(c, p)}">' for c, _ in LANGS) + f'<link rel="alternate" hreflang="x-default" href="https://ron1n.cc{url("en", p)}">'
    h = h.replace('</head>', alt + CSS + '</head>', 1); return re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + button(l, p), h, count=1)
def build():
    """after the English pages are written: the language button on every translated page, then one folder for each language"""
    P = pages(); miss = {}; v = json.load(open(PUB + '/assets/ref.json'))['v']; mv = json.load(open(H + '/macros.json'))['version']
    if v != mv: raise SystemExit('assets/ref.json is %s, the macros are %s: run ronin-source/tools/gen_ref.py' % (v, mv))
    S = set(P); n = 0
    src = {p: open(PUB + '/' + p, encoding='utf-8').read() for p in P}
    for p in P: open(PUB + '/' + p, 'w', encoding='utf-8').write(heads(src[p], 'en', p))
    for l, _ in LANGS[1:]:
        for p in P:
            M = set()
            def f(t):
                k, D, N = key(t); v = tr(l, k, M)
                return None if v is None else fill(l, v, D, N) if v != k or D else None
            h = walk(nodes(src[p]), f)
            for k in M: miss.setdefault(k, set()).add(l)
            h = h.replace('<html lang="en">', f'<html lang="{l}">', 1).replace(f'<link rel="canonical" href="https://ron1n.cc{url("en", p)}">', f'<link rel="canonical" href="https://ron1n.cc{url(l, p)}">').replace(f'property="og:url" content="https://ron1n.cc{url("en", p)}"', f'property="og:url" content="https://ron1n.cc{url(l, p)}"')
            def link(m):
                u = m.group(2); a = u.split('#')[0].split('?')[0].lstrip('/')
                return m.group(1) + '/' + l + u + m.group(3) if u == '/' or u.startswith('/#') or a in S else m.group()
            h = re.sub(r'(href=")(/[^"]*)(")', link, h)
            for q in S: h = h.replace("'/" + q, "'/" + l + '/' + q).replace('"/' + q + '?', '"/' + l + '/' + q + '?')
            h = h.replace("'/class/'+", "'/" + l + "/class/'+")
            assert '</footer>' in h or p == 'report.html', p
            h = h.replace('</footer>', f'<p style="text-align:center;margin:0;padding:0 16px 22px"><a style="display:inline-block;padding:12px" href="/{l}/report.html">{MIST[l]}</a>{"<br>" + COUNTS[l] if p in LEGAL else ""}</p></footer>', 1)
            h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + rt(l, p), h, count=1); h = heads(h, l, p)
            d = os.path.join(PUB, l, p); os.makedirs(os.path.dirname(d), exist_ok=True); open(d, 'w', encoding='utf-8').write(h); n += 1
    if miss:
        for k, v in list(miss.items()): print('NOT TRANSLATED', ','.join(sorted(v)), '|', k)
        raise SystemExit('%d texts are not translated (tools/lang/<code>.json)' % len(miss))
    sm = open(PUB + '/sitemap.xml').read(); add = ''.join(f'<url><loc>https://ron1n.cc{url(l, p)}</loc></url>\n' for l, _ in LANGS[1:] for p in P)
    open(PUB + '/sitemap.xml', 'w').write(re.sub(r'<url><loc>https://ron1n\.cc/(de|fr|es|it|pt|ro)/[^<]*</loc></url>\n', '', sm).replace('</urlset>', add + '</urlset>'))
    print('languages:', len(LANGS), '·', n, 'translated pages, every text translated')
if __name__ == '__main__':
    U = {}
    for p in pages():
        def f(t):
            k = key(t)[0]
            if LET.search(re.sub(r'<[^>]*>|\{\w+\}', '', k)): U.setdefault(k, p)
        walk(nodes(open(PUB + '/' + p).read()), f)
    json.dump(U, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print(len(U), sum(len(re.sub(r'<[^>]*>', '', k).split()) for k in U))
