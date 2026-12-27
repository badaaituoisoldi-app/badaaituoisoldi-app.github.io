# Tre serie di dati finti per le schermate: it2 (€), us (inglese, $), in (inglese, ₹, per la scheda en-IN).
# Parte da seed-it.json e seed-en.json (seed.py) e scrive seed-<serie>.json ed estratto2-<serie>.csv.
# Negozi inventati, icone diverse agli obiettivi, alcune categorie dei negozi già imparate (l'importazione compila quelle, le altre restano da scegliere).
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
INR = 40  # 1.850 → 74.000: uno stipendio plausibile in rupie
USD = 2.5  # 1.850 → 4.625: lo stesso in dollari

NEGOZI = {
    'it2': [('SUPERMERCATO VERDE', 'food.groceries', ('02/11/2026', '09/11/2026'), (64.30, 31.15)),
            ('DISTRIBUTORE CENTRALE', 'transport.fuel_recharge', ('05/11/2026',), (61.40,)),
            ('PIZZERIA DA MARIO', 'food.dinner', ('07/11/2026',), (34.50,)),
            ('NEGOZIO ONLINE', 'personal.online_shopping', ('12/11/2026',), (29.90,)),
            ('TV IN STREAMING', 'personal.digital_subscriptions', ('15/11/2026',), (12.99,))],
    'us': [('GREEN MARKET', 'food.groceries', ('02/11/2026', '09/11/2026'), (64.30, 31.15)),
           ('CITY GAS STATION', 'transport.fuel_recharge', ('05/11/2026',), (61.40,)),
           ('MARIOS PIZZERIA', 'food.dinner', ('07/11/2026',), (34.50,)),
           ('CORNER ONLINE STORE', 'personal.online_shopping', ('12/11/2026',), (29.90,)),
           ('STREAMING PLUS', 'personal.digital_subscriptions', ('15/11/2026',), (12.99,))],
    'in': [('GREEN MART', 'food.groceries', ('02/11/2026', '09/11/2026'), (2572, 1246)),
           ('CITY FUEL STATION', 'transport.fuel_recharge', ('05/11/2026',), (2456,)),
           ('SPICE KITCHEN', 'food.dinner', ('07/11/2026',), (1380,)),
           ('CORNER ONLINE STORE', 'personal.online_shopping', ('12/11/2026',), (1196,)),
           ('STREAMING PLUS', 'personal.digital_subscriptions', ('15/11/2026',), (519,))],
}
ICONE = {'g1': 'suitcase', 'g2': 'wallet', 'g3': 'phone'}
NOMI = {'us': {'g1': 'Vacation in Greece'}, 'in': {'g1': 'Holiday in Goa'}}


def scala(d, f):
    """Moltiplica per f ogni importo (la percentuale del margine nelle preferenze resta)."""
    m = lambda x: round(x * f, 2)
    p = d['prefs']
    for r in p['recurringIncomes'] + p['fixedExpenses']:
        r['importo'] = m(r['importo'])
    for g in p['goals']:
        for k in ('importoTarget', 'quotaMensile', 'accumulato'):
            g[k] = m(g[k])
        for mv in g['movements']:
            mv['amount'] = m(mv['amount'])
    for b in p['ritmo']['budgets']:
        b['groups'] = {k: m(v) for k, v in b['groups'].items()}
        b['necessary'] = m(b['necessary'])
    for k, mese in d['year'].items():
        if k == '_schemaVersion':
            continue
        for r in mese['entrateList'] + mese['registro']:
            r['importo'] = m(r['importo'])
        mese['speseFisseByCategoryId'] = {c: m(v) for c, v in mese['speseFisseByCategoryId'].items()}
        mese['safetyMarginValue'] = m(mese['safetyMarginValue'])


def colleziona(r):
    """Il gioco da gennaio, con quarzo e ametista presi: la pagina dei badge ha colore."""
    r['startMonth'] = '2026-01'
    r['budgets'].insert(0, {'from': '2026-01', 'groups': {k: v * 20 for k, v in r['budgets'][0]['groups'].items()},
                            'necessary': r['budgets'][0]['necessary']})
    for mese in range(1, 8):
        for n, giorno in enumerate((8, 15, 22, 28), 1):
            r['weeks'][f'2026-{mese:02d}-{n}'] = {'quarters': 4, 'ok': [True] * 3, 'confirmedOn': f'2026-{mese:02d}-{giorno:02d}'}
    altri = [('sharp_eye', 2), ('easy_evenings', 4), ('treats_in_check', 4), ('true_to_word', 4), ('comeback', 4),
             ('busy_ant', 4), ('hat_trick', 2), ('piggy_bank', 2)]   # prezzi ribassati: nei dati finti il saldo non va sotto zero
    for i, (nome, prezzo) in enumerate(altri):
        r['badges'].append({'id': nome, 'date': f'2026-11-{i + 1:02d}', 'price': prezzo})


NEGOZI['eu'] = NEGOZI['us']
for serie, base, valuta in (('it2', 'it', 'EUR'), ('eu', 'en', 'EUR')):
    d = json.load(open(os.path.join(HERE, f'seed-{base}.json'), encoding='utf8'))
    d['prefs']['currency'] = valuta
    colleziona(d['prefs']['ritmo'])
    # Fondo emergenze: rate tutte uguali, cosi' versamento, totale e traguardo tornano fra loro.
    fondo = next(g for g in d['prefs']['goals'] if g['id'] == 'g2')
    fondo.update(quotaMensile=187.5, accumulato=375)
    for mossa in fondo['movements']:
        mossa.update(amount=187.5, source='monthly-confirmation')
    fattore = {'us': USD, 'in': INR}.get(serie, 1)
    if fattore != 1:
        scala(d, fattore)
    for g in d['prefs']['goals']:
        g['icona'] = ICONE[g['id']]
        g['nome'] = NOMI.get(serie, {}).get(g['id'], g['nome'])
    d['prefs']['csvCategoryByMerchant'] = {nome: cat for nome, cat, _, _ in NEGOZI[serie][::2]}
    json.dump(d, open(os.path.join(HERE, f'seed-{serie}.json'), 'w', encoding='utf8'), ensure_ascii=False)

    it = serie == 'it2'
    righe = ['Data;Descrizione;Importo' if it else 'Date;Description;Amount']
    for nome, _, date, importi in NEGOZI[serie]:
        for data, x in zip(date, importi):
            v = f'-{x * (USD if serie == "us" else 1):.2f}'
            righe.append(f'{data};{nome};{v.replace(".", ",") if it else v}')
    open(os.path.join(HERE, f'estratto2-{serie}.csv'), 'w', encoding='utf8').write('\n'.join(righe) + '\n')

    nov = d['year']['10']
    uscite = sum(r['importo'] for r in nov['registro']) + sum(nov['speseFisseByCategoryId'].values())
    print(serie, valuta, 'entrate', sum(r['importo'] for r in nov['entrateList']), 'uscite', round(uscite, 2))

# Varianti col tema scuro (e senza la proposta del widget) e copie degli estratti con lo stesso nome della serie.
for serie in ('it2', 'eu'):
    d = json.load(open(os.path.join(HERE, f'seed-{serie}.json'), encoding='utf8'))
    d['prefs'].update(theme='dark', widgetPromptDismissed=True)
    json.dump(d, open(os.path.join(HERE, f'seed-{serie}dk.json'), 'w', encoding='utf8'), ensure_ascii=False)
    righe = open(os.path.join(HERE, f'estratto2-{serie}.csv'), encoding='utf8').read()
    open(os.path.join(HERE, f'estratto2-{serie}dk.csv'), 'w', encoding='utf8').write(righe)
