"""Segnala formule generiche e incoerenze di stile in un CV o in una lettera.

Uso, dalla radice del progetto:
  python scripts/verifica_testo.py CV.md
  python scripts/verifica_testo.py CV.md --en
  python scripts/verifica_testo.py LETTERA.md --lettera

Lavora sul Markdown, prima dell'impaginazione. Gli errori danno codice 1, gli
avvisi vanno valutati. Non è un rilevatore di testi AI: controlla regole di stile
descritte in .agents/skills/cv-e-lavori/references/scrittura.md.
"""
import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

RIFERIMENTI = Path(__file__).resolve().parents[1] / '.agents/skills/cv-e-lavori/references'
MAX_PROFILO = 430  # caratteri: circa tre righe in una pagina A4 a una colonna
MAX_TITOLO = 85  # caratteri: circa una riga
MIN_VOCABOLARIO = 2  # una parola sola può essere un caso
GERUNDI = (
    'dimostrando', 'contribuendo', 'garantendo', 'migliorando', 'ottimizzando', 'favorendo',
    'permettendo', 'consentendo', 'assicurando', 'consolidando', 'rafforzando', 'evidenziando',
    'sottolineando', 'valorizzando', 'generando', 'apportando', 'promuovendo', 'potenziando',
    'riflettendo', 'facilitando', 'supportando', 'mettendo in luce', 'mettendo in evidenza',
    'demonstrating', 'showcasing', 'highlighting', 'ensuring', 'contributing', 'driving',
    'enabling', 'fostering', 'underscoring', 'reflecting', 'resulting', 'delivering', 'boosting',
    'enhancing', 'emphasizing', 'cultivating', 'symbolizing', 'encompassing', 'reinforcing',
)
CONTRAPPOSIZIONI = r'\b(anziché|piuttosto che|invece di|invece che|rather than|instead of)\b'
ELEMENTO = r"[\w'’]+(?: [\w'’]+){0,3}"
PREPOSIZIONI = r'(?:con|senza|per|di|da|in|su|tra|fra|a|with|without|for|by|from|to)\b'


def carica_lista(nome):
    righe = (RIFERIMENTI / nome).read_text(encoding='utf-8').splitlines()
    return [r.strip() for r in righe if r.strip() and not r.lstrip().startswith('#')]


def trova(termine, testo):
    return re.search(r'(?<!\w)' + re.escape(termine) + r'(?!\w)', testo, re.I)


def sezione(testo, titoli):
    inizio = re.search(r'^## (?:' + '|'.join(titoli) + r')\s*$', testo, re.M | re.I)
    if not inizio:
        return None
    resto = testo[inizio.end():]
    fine = re.search(r'^## ', resto, re.M)
    return resto[:fine.start()] if fine else resto


def pulisci(riga):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', riga).replace('**', '').strip()


def frasi(testo):
    return [f.strip() for f in re.split(r'(?<=[.;])\s+', testo) if len(f.strip()) > 3]


def terne(testo, inglese=False):
    """Elenchi «X, Y e Z»; esclusi nomi propri o strumenti e complementi."""
    unione = 'and' if inglese else '(?:e|ed)'
    trovate = []
    for m in re.finditer(rf'({ELEMENTO}), ({ELEMENTO}),? {unione} ({ELEMENTO})', testo):
        if all(re.match(r'[A-Z0-9]', m[i]) for i in (2, 3)) or re.match(PREPOSIZIONI, m[2], re.I):
            continue
        trovate.append(m[0])
    return trovate


def gerundio_di_commento(frase):
    """Chiusura «, garantendo …» senza un numero che la trasformi in un fatto."""
    m = re.search(r',\s+(?:' + '|'.join(GERUNDI) + r')\b([^.;]*)[.;]?$', frase, re.I)
    return bool(m) and not re.search(r'\d', m[1])


def tipo_data(titolo):
    """Formato delle date in fondo a un titolo «Ruolo - Organizzazione | date»."""
    data = titolo.rsplit('|', 1)[-1].strip() if '|' in titolo else ''
    fine = r'(?:\s*-\s*(?:{}|oggi|in corso|present))?'
    for nome, base in (('anni', r'\d{4}'), ('MM/AAAA', r'\d{2}/\d{4}')):
        if re.fullmatch(base + fine.replace('{}', base), data, re.I):
            return nome
    return 'altro' if data else 'assente'


def ritmo_uniforme(punti):
    lunghezze = [len(f.split()) for p in punti for f in frasi(p)]
    if len(lunghezze) < 6:
        return False
    variazione = statistics.pstdev(lunghezze) / statistics.mean(lunghezze)
    banda = sum(8 <= n <= 20 for n in lunghezze) / len(lunghezze)
    return variazione < 0.25 or (variazione < 0.35 and banda >= 0.9)


def controlla(testo, inglese=False, lettera=False):
    corpo = testo.split("## Note d'uso")[0]
    if not corpo.strip():
        raise ValueError('Testo vuoto')
    righe = corpo.splitlines()
    piano = '\n'.join(pulisci(r) for r in righe)
    errori, avvisi = [], []

    vietate = carica_lista('parole-vietate.txt')
    errori += [f'Formula generica: «{t}»' for t in vietate if trova(t, piano)]
    if '—' in piano or re.search(r'\s–\s', piano):
        errori.append('Trattino lungo: usare virgola, due punti o punto')
    if '!' in piano:
        avvisi.append('Punto esclamativo presente')
    avvisi += [f'Contrapposizione «{m[1]}»: tenerla solo se è un fatto'
               for m in re.finditer(CONTRAPPOSIZIONI, piano, re.I)]
    vocabolario = [t for t in carica_lista('vocabolario-ai.txt') if t not in vietate and trova(t, piano)]
    if len(vocabolario) >= MIN_VOCABOLARIO:
        avvisi.append('Accumulo di parole tipiche dei modelli: ' + ', '.join(vocabolario))

    punti = [pulisci(r[2:]) for r in righe if r.startswith('- ')]
    if any(re.match(r'^- \*\*[^*]+:\*\*', r) for r in righe):
        avvisi.append('Punti con etichetta in grassetto: scrivere il fatto senza etichetta')
    attacchi = Counter(p.split()[0].lower().strip(',:') for p in punti if p.split())
    avvisi += [f'{n} punti iniziano con «{parola}»' for parola, n in attacchi.items() if n >= 3]
    avvisi += [f'Chiusura di commento: «{f[:70]}»' for p in punti for f in frasi(p) if gerundio_di_commento(f)]
    if ritmo_uniforme(punti):
        avvisi.append('Frasi quasi tutte della stessa lunghezza')
    if lettera:
        return errori, avvisi

    titoli = [pulisci(r[4:]) for r in righe if r.startswith('### ')]
    if any(len(t) > MAX_TITOLO for t in titoli):
        avvisi.append(f'Titolo di esperienza oltre {MAX_TITOLO} caratteri: può andare a capo')
    formati = {tipo_data(t) for t in titoli}
    if formati & {'altro', 'assente'}:
        errori.append('Date dei titoli: usare «| 2020 - 2023» oppure «| 02/2020 - 11/2023»')
    elif len(formati) > 1:
        errori.append('Date dei titoli in formati diversi: usarne uno solo')

    profilo = sezione(corpo, ('Profilo', 'Profile'))
    if profilo is None:
        errori.append('Manca la sezione Profilo / Profile')
    else:
        testo_profilo = ' '.join(pulisci(r) for r in profilo.splitlines() if r.strip())
        if len(testo_profilo) > MAX_PROFILO:
            avvisi.append(f'Profilo oltre {MAX_PROFILO} caratteri')
        if len(terne(testo_profilo, inglese)) >= 2:
            avvisi.append('Più elenchi di tre nel profilo: tenerne al massimo uno')
    return errori, avvisi


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('markdown', type=Path)
    parser.add_argument('--en', action='store_true', help='testo in inglese')
    parser.add_argument('--lettera', action='store_true', help='salta i controlli di struttura del CV')
    args = parser.parse_args()
    try:
        errori, avvisi = controlla(args.markdown.read_text(encoding='utf-8'), args.en, args.lettera)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Input non valido: {type(error).__name__}.\n')
    for voce in avvisi:
        print('AVVISO:', voce)
    for voce in errori:
        print('ERRORE:', voce)
    print('ESITO:', 'non superato' if errori else 'superato')
    raise SystemExit(bool(errori))


if __name__ == '__main__':
    main()
