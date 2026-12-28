# Progress

## Core 0.13.18 — 2026-12-28

- Spec 014 §31, file JSON versionato, validazione di identificativo e URL,
  supporto a file esterni nella factory ufficiale e regressioni per formati
  sconosciuti, file invalidi e link discordanti.

## Core 0.13.17 — 2026-12-28

- Spec 014 §30 e regressioni per la determina DAGR, date e link incoerenti
  e formati sconosciuti. Verificato il conteggio dell’indice ARERA completo.

## Acquisizione annuale ARERA — 2026-12-05

- Spec 014 §29 aggiornata con la richiesta `numelements=1000` e la
  validazione degli identificativi e del totale annunciato per anno.
- Regressioni per richiesta unica, totale incoerente e gestione di più
  pagine, incluse voci duplicate e righe inattese.

## Filtro della coda normativa per canale — 2026-12-05

- Spec 014 aggiornata e regressioni per completezza indipendente degli indici,
  indice tariffario vuoto e collegamenti Gazzetta da finding Normattiva
  conservati tra due scansioni.
- La policy di perimetro 1.1.0 conserva tutti gli snapshot e i record di
  origine. Un canale incompleto conserva il suo motivo di blocco e non
  impedisce l’applicazione delle regole sugli altri canali completi.
- Core 0.13.15 pubblicato e distribuito in beta. La scansione ha
  portato le richieste aperte da 127 a zero.

## Core 0.13.14 pubblicato — 2026-11-23

- Commit `e91e50a3a19bc9a110db75fa6c15b218924eb36f`, tag `v0.13.14`.
  1.058 test locali, coverage 95,07%, CI main e tag verde.
- La Platform ha verificato digest e attestazione PyPI della wheel.
  Il replay con il catalogo ufficiale del 22 novembre è passato per Torino,
  Aosta, Bolzano e Trento su snapshot nuovi e già acquisiti.

## Filtro territoriale Mercato Libero corretto — 2026-11-23

- Spec 008 aggiornata con il mapping SII v5.0 e il recupero dei codici per
  cataloghi XML già acquisiti.
- Il parser v7 importa `ZoneOfferta` e il normalizzatore v3 esclude con
  `territory_not_covered` quando nessuna zona dichiarata copre la fornitura.
- Aggiunte otto regressioni per cataloghi nuovi e persistiti. La modifica
  richiede una release Core e l'adozione nella Platform per arrivare alla beta.

## Core 0.13.13 pubblicato — 2026-11-21

- Commit `31f34b811348cda0381febf66da7f60e2a72f123`, tag `v0.13.13`. CI
  Python 3.12–3.14 riuscita su main e sul tag. Trusted Publishing
  [44955777923](https://github.com/giulios123/italian-energy-core/actions/runs/44955777923)
  riuscito su [PyPI](https://pypi.org/project/italian-energy/0.13.13/).
- Wheel SHA-256 `fee68a39d7ff169450ec774a2db9598b802a3aefd610a551ed08444e1a85fbca`,
  verificata con attestazione dalla Platform. Localmente 1.050 test con
  copertura 95,08%, Ruff, mypy e build wheel/sdist riusciti.
- Il normalizzatore applica al consumo totale il singolo prezzo energia in
  fascia `01` quando il Mercato Libero dichiara esplicitamente lo schema
  monorario `01`. La provenance conserva il record originale.
- La regressione sul tracciato Dolomiti Fisso Luce 36 Web verifica il confronto
  con consumo totale e F1/F2/F3. Replay del record ufficiale del 21 novembre
  riuscito per entrambi i profili.
- La versione della normalizzazione entra nel digest di import. Il tracciato
  e gli schemi pubblici restano gli stessi.

## Core 0.13.12 pubblicato — 2026-11-21

- Commit 69c03e8a007f255d4564dc260d1384591834681d, tag v0.13.12; CI main/tag
  Python 3.12–3.14 e Trusted Publishing 44902102003 riusciti.
- Wheel SHA-256 7e80736d3c9b5d141bf9bea9e08f77815d854801f03aa98a8c742b8be1b8db6d;
  digest e attestazione verificati dalla Platform. 1.048 test / 95,08%, statici,
  due golden privati, build e import isolato passati.
- Capability generica `regulatory_act_review`, coverage v3/report v4; nessuna
  approvazione normativa live. Adozione/deploy Platform distinti dalla release.
- Evidenza: docs/release-0.13.12-publication.md.


## Core 0.13.11 — correzione preflight approvazioni — 2026-11-05

- Individuato sul runtime Azure il secondo confronto dei digest che ignorava
  decisioni V2 approvate; source gate falso senza reason code nonostante
  coverage normativa valida. Regressione riprodotta prima della correzione.
- Completezza V2 delegata allo stesso validatore digest/decisione, senza
  cambiare i confronti legacy o accettare una versione successiva non approvata.
- 1.027 test / 95,03%, Ruff/mypy, golden e build passati. Core v0.13.11
  pubblicato su GitHub/PyPI (CI 42117160944, Trusted Publishing 42117515098).
  Wheel 5bcd44780496fe1aadc08dff1c08e592e5ecce6929cb1f6045cba8170fb4603e
  verificata dalla Platform. Adozione Azure documentata separatamente.


## Core 0.13.10 pubblicato — 2026-11-05

- Commit 0d68f6662234909fc57320096570b70e4a990619, tag v0.13.10.
- CI main/tag Python 3.12–3.14 e Trusted Publishing 42027581962 riusciti.
- Wheel PyPI/GitHub SHA-256
  437f6c126c01bff47d3c6539429813c0b45f2460dc189c08f0021259466c5603,
  attestazione verificata dalla Platform. 382 test Platform sulla wheel passati.
- Nessuna approvazione admin della fonte IVA live; deploy Platform separato.
- Evidenza: docs/release-0.13.10-publication.md.


## Core 0.13.10 — revisione fonti pronta — 2026-11-05

- Spec 022 e ADR 0017 D31: richiesta e decisione canoniche per una nuova
  versione di fonte nota; nessuna mutazione degli anchor o dei confronti salvati.
- Test-first delle regole economiche e regressioni su decisioni errate,
  valori diversi rilevati successivamente e coverage offline falsificata.
- 1.027 test passati, coverage con rami 95,03%; Ruff e mypy superati.
- Nuove capability/schema additive; pubblicazione e adozione Platform ancora
  da verificare. Nessuna approvazione amministrativa del documento IVA live.


## Core 0.13.9 pubblicato — 2026-11-04

- Release commit a024eddedbbed7aed6511c80ee4095be663e703d, tag v0.13.9.
- CI main/tag su Python 3.12–3.14 e Trusted Publishing 41855934897 riusciti.
- Wheel PyPI/GitHub verificata anche dalla Platform con attestazione; SHA-256
  fd574a9eb31c8fded6d0843633d7ef78312f81194a0ceda4a6332905e0f00a07.
- Platform locale persistente: scansione completa rivaluta le decisioni
  precedenti; catalogo 2026-11-04 verificato, confronti abilitati, reason_codes vuoti.
- Lo stato nuovo conserva il blocco su una pagina IVA con hash diverso dal seed.
  Nessun bypass, modifica agli storici o deploy Azure.
- Evidenza: docs/release-0.13.9-publication.md.

## Core 0.13.9 — correzione locale pronta — 2026-11-04

- Spec 021 e ADR 0017 D30 scritte prima della correzione. Cinque regressioni
  inizialmente falliscono; ora 989 test passati / 95,04% branch coverage.
- Discovery coerente fra decorrenza tariffaria, pubblicazione anticipata,
  filtro e finestre sovrapposte; decorrenza mancante e fonte mutata bloccano.
- Regole esatte per decreto 26A05715 e aggiornamento TUA collegato; nessuna
  variazione a tariffe, schema pubblici o policy generali di scope.
- Ruff/mypy, lock offline, golden privati e build superati. Pubblicazione e
  adozione Platform ancora da verificare. Prova fresh: 5 canali completi,
  zero review; rimane un hash IVA Normattiva diverso dal seed incluso.
- Dettagli: docs/release-0.13.9-preparation.md.


## Core 0.13.8 pubblicato — 2026-11-01

- Spec 016 e ADR 0018 aggiornati prima dei test e del codice; Spec 013 e ADR
  0016 allineati. Le regressioni test-first hanno fallito sul codice 0.13.7.
- Acquisizione GME conserva PDF primario e fallback annuale solo dopo HTTP 404;
  la selezione alternativa richiede incompletezza documentata, dodici mesi
  consecutivi VERIFIED e provenance ufficiale. Ritardo massimo: un mese.
  Errori di rete, integrità, copertura o provenance restano bloccanti.
- 961 test passati, branch coverage 95,03%; Ruff check/format, mypy, lock,
  pre-commit, due golden privati, build wheel/sdist e smoke isolato superati.
  Hash e limiti: `docs/release-0.13.8-preparation.md`.
- Commit/tag pubblicati: `c11fe6cfe313c78e411c8284e33888e502bf739c` /
  `v0.13.8`. CI main/tag Python 3.12–3.14 e workflow Publish to PyPI
  #41314193152 passati; wheel e sdist disponibili su GitHub e PyPI con
  attestazioni verificate da PyPI. SHA-256 coincidenti tra i due registry.
- Invariati i limiti di verifica: nessuna acquisizione GME live e nessuna
  integrazione Platform. Platform non modificata né aggiornata. La Platform
  dovrà modificare `_public_market_reference` per validare la selezione Core e
  il ritardo ammesso, anziché imporre il mese immediatamente precedente.
- Dettaglio release, hash, CI e prove: `docs/release-0.13.8-publication.md`.
  Preparazione e copertura: `docs/release-0.13.8-preparation.md`.

## Core 0.13.7 pubblicato — 2026-10-25

- Release commit `53b1e94948b5b7910fde0c188b70cb7800907776`, tag annotato
  `v0.13.7`; GitHub Release e PyPI pubblicati. CI main/tag su Python
  3.12–3.14 e workflow Publish to PyPI tutti riusciti.
- Wheel `0a07154623c86d77d6e9d05f28e2f07f6270f745fc555545aa1c97f386093b13`;
  sdist `109836c2efb8677d42fa24366074ac15a9264e94d5587c0119035f9dbde08a7a`.
  Byte/hash identici GitHub/PyPI/build locale; attestazioni repository OK.
- Installazione isolata da PyPI conferma 0.13.7 e contratto v1. Gate locali:
  939 test, 95,12% con branch, Ruff/mypy/pre-commit e due golden privati.
- La Platform usa ancora il mount sorgente locale e metadata installata
  0.13.6; la wheel nuova non è stata adottata. Nessun deployment o mutazione
  dei confronti/fonti. Evidenze: docs/release-0.13.7-publication.md.


## Preparazione Core 0.13.7 — 2026-10-25

Rilascio richiesto dall'utente per le Specs 019/020, preservando contratti e
risultati. Versione package, lock, note e workflow aggiornati; 939 test / 95,12%,
Ruff, mypy, pre-commit, golden privati, build e smoke isolato superati.
CI remota e pubblicazione ancora da verificare.
L'adozione della wheel nella Platform resta distinta dal mount sorgente locale.


## Core 0.13.6 pubblicato — 2026-10-23, verificato 2026-10-24

- Commit/tag `8b0d147`/`v0.13.6`; CI main/tag Python 3.12–3.14 tutte verdi.
- GitHub Release e PyPI pubblicati tramite workflow Trusted Publishing
  40029005191 riuscito, con attestazioni digitali. Wheel e sdist scaricati:
  SHA-256 GitHub/SHA256SUMS/PyPI coincidono. Nessun golden privato incluso.
- Wheel `b557d28fe8776ccae3fa43fe38053d26e082daf3de57c745153910083115e37a`.
- Platform ha verificato PEP 740 e installato la wheel host; immagine locale
  0.13.6 costruita. Accettazione HTTP/fonti correnti registrata separatamente
  nel repository Platform, non dedotta dalla pubblicazione o dallo smoke Q4.
- Evidenze: `docs/release-0.13.6-publication.md`. Nessun deployment produzione.


## Preparazione Core 0.13.6 — 2026-10-23

- Release GitHub/PyPI e adozione Platform autorizzate esplicitamente. Ambito:
  Specs 016/017/018, canale ALL della 008, correzioni ARERA e significato
  energia indicizzata già presenti su main.
- Package/lock/workflow dispatch aggiornati a 0.13.6; altre dipendenze invariate.
- Verificati 924 test, branch coverage 95,08%, Ruff check/format, mypy,
  pre-commit all-files, due golden privati, build wheel/sdist e import isolato.
- Pubblicazione non ancora verificata a questo checkpoint; evidenza locale
  in `docs/release-0.13.6-preparation.md`. La Platform deve adottare la wheel
  pubblicata con digest/provenance, separatamente dal mount sorgente locale.


## Riuso delle tariffe fisse fra scenari — verificato localmente 2026-10-23

- **Scritta e implementata:** Spec 018. Cache locale a ogni `compare()`,
  keyed dall'intero contratto immutabile; pricing/billing fissi condivisi fra
  low/base/high, indicizzati e differenze economiche ricalcolati per scenario.
  Nessuna cache persistente, riuso fra richieste o memorizzazione di errori.
- **Verificata:** cinque nuove regressioni, 924 test totali / 95,08% branch,
  Ruff check/format e mypy `src tests` superati. JSON/raccomandazione identici
  al percorso senza cache; verificati cambio consumi, gate, ID uguale con
  contenuto diverso, errori e alternative indicizzate.
- Replay Platform offline dello stesso job `6027d0b8-d989-4792-8697-6c40ce9c3054`:
  950 offerte; fisse riuscite nei tre scenari 174 → 58, 1.392 mensili evitate;
  indicizzate tentate 2.724 invariate, risultato pubblico e due digest identici,
  951 bollette base coerenti. Una coppia locale misura 193,315 → 175,433 s;
  è variabile, non una garanzia di latenza. Nessun nuovo job o storico riscritto.
- API/worker locali riavviati sul mount sorgente esistente dopo assenza di
  job attivi. Nessun commit/push, nuova wheel o deployment. Evidenze Platform:
  `docs/fixed-scenario-reuse-2026-10-23/verification.md`.

## Nessuna preferenza del canale — verificato localmente 2026-10-23

- **Scritta:** Spec 008 distingue la preferenza di ricerca `ALL` dal codice
  fonte `02` (Qualsiasi canale); allineamento al selettore ufficiale del Portale.
- **Implementata:** solo `activation_method=ALL` salta il filtro del canale;
  `02`, assenza del dato, pagamento e altri vincoli restano invariati.
- **Verificata:** quattro regressioni inizialmente fallite; dopo la correzione
  45 test importer e 919 test totali, copertura branch 95,07%, Ruff check/format
  e mypy `src tests` superati. Nuovi casi coprono anche pagamento e dato assente.
- Replay Platform in sola lettura dello storico Torino/catalogo 22 ottobre:
  33 record Alperia; `02` dà 0 ammissibili, `01` dà Smile Easy, `ALL` ne dà 15.
  Si verifica ammissibilità, non ranking o pricing. Platform: 49 test web,
  build e browser mobile superati; storici e preferenze salvate invariati.
- Runtime locale aggiornato dal mount sorgente; nessuna nuova wheel, modifica
  pin, pubblicazione o commit/push. Evidenze nel repository Platform:
  `docs/alperia-activation-filter-2026-10-23/verification.md`.

## Significato energia indicizzata — verificato localmente 2026-10-23

- **Scritto:** addendum Spec 003 per `energy:<band>` con `meaning=energy_price`
  prima del billing, senza modifiche a formule, prezzi o snapshot storici.
- **Implementato:** l'evaluator indexed assegna il significato come il fixed;
  il billing non ricade più su `commercial_charge` per l'energia indicizzata.
- **Verificato:** regressione prima falliva con significato assente; dopo
  911 test, copertura branch 95,07%, Ruff check/format, mypy `src tests` e
  diff check passano. Test distingue energia e quota commerciale nello stesso
  risultato, ne conserva importi/totale e verifica la serializzazione.
- Platform locale: 43 test web/build; lo storico FraM conserva integralmente
  il payload API e ora mostra energia 110,04/207,49 EUR separata dalla quota
  72/36 EUR. Browser desktop/mobile senza errori o mutazioni. UI ricostruita;
  API/worker riavviati sul mount sorgente read-only, senza confronti attivi.
- Modifiche concorrenti preservate; nessun ricalcolo, wheel, pin aggiornato,
  commit/push o deployment. La correzione è solo nel sorgente/runtime locale.


## Refresh ARERA con ID compatto — verificato localmente 2026-10-23

- **Scritto:** Spec 014 §28 documenta il record ufficiale `5-26dicu` del
  22 ottobre che interrompeva l'indice generale e i controlli di identità.
- **Implementato:** `AreraActsIndexAdapter` 1.2.0 riconosce il formato compatto
  preservando ID, data e URL esatti. Nessuna modifica a scope, fonti, valori
  economici o policy di promozione. Sette regressioni coprono ID e metadati
  discordanti, paginazione e mancato avanzamento del cursore su errore.
- **Verificato:** 910 test, branch coverage 95,07%, Ruff check/format, mypy
  `src tests` e diff check passano sul checkout completo. La regressione del
  formato fallisce sul codice originale e passa dopo la correzione. Replay
  del raw ufficiale SHA-256
  `2d9641c0ae0e498e8a9bad5a548e894bdb3a06586cea1828e4ad331cc1e2ba2f`
  passato: dieci righe nella prima pagina, totale 463 su 47 pagine.
- **Runtime Platform locale:** tutti i cinque canali completati, 47 pagine
  ARERA, coverage/preflight corrente ready con motivi vuoti. I 69 finding
  Gazzetta rimasti in review durante il guasto sono risolti dalle regole di
  scope già esistenti; non sono state aggiunte esclusioni per titolo.
  Anchor corrente e digest invariati. Successore futuro ancora separatamente
  bloccato per `incomplete_coverage`, senza promozione.
- **Accettazione locale:** catalogo 2026-10-23
  `1c5146b5-0b02-41d9-b7b4-3adfbc521131`, verified e confronti abilitati;
  GET preflight del profilo Torino salvato ready con 265 offerte ammissibili;
  browser senza avviso fonti, errori o mutazioni. La Platform usa un override
  Compose locale ignorato da Git che monta questo sorgente in sola lettura
  su API, comparison worker, regulatory worker e catalog worker.
- **Confini:** modifiche preesistenti conservate, nessun nuovo confronto,
  commit, push, wheel pubblicata o deployment di produzione. Il pin wheel
  0.13.5 resta distinto dall'esecuzione del sorgente locale corretto.


## Confronto tariffa fissa e indicizzata PUN — locale, 2026-10-20

- Spec 016/ADR 0018 e Spec 017 sono scritte e implementate: Core usa l'ultimo
  mese PUN completo sui dodici mesi stimati e applica la formula/delta dichiarati;
  le offerte BF1/BF23 applicano BF23 ai consumi F2+F3, mantenendo le righe
  aggregate e fallendo chiuso con fasce incomplete.
- Regressioni per valori PUN storici distinti, spread, copertura mensile, fuso
  civile, retrocompatibilità, riferimenti incompleti, prezzi biorari e confronto
  prospettico fisso triorario↔fisso biorario sullo stesso profilo.
- Verificato: 903 test, 95,02% branch coverage, Ruff check/format, mypy e
  `git diff --check` passano. API e comparison worker Platform sono stati
  riavviati con mount read-only del Core sorgente e importano i file aggiornati;
  readiness DB/API è healthy.
- Non verificato economicamente via HTTP: catalogo 2026-10-19 non abilitato
  (`source_validation_failed`, `regulatory_coverage_unconfirmed`). Nessun
  refresh live, commit, push, release o deployment.

## Core 0.13.5 — pubblicazione completata, 2026-10-19

- Tag `v0.13.5`, GitHub Release e package PyPI pubblicati dal commit
  `6220db76f88085ae1e759774b985ce7b8f544c87`. Release workflow
  `39289896115` completato con successo, inclusi Trusted Publishing e build.
- Digest wheel e sdist coincidono tra PyPI e GitHub Release; Platform ha
  verificato digest, manifest, provenance PEP 740 e identità repository.
- Suite Core: 895 test e 95,00% branch coverage; Ruff, format, mypy, lock check,
  build wheel/sdist e smoke isolato passano.
- L'adozione runtime/catalogo e il deployment Platform restano milestone
  separate. Evidenza: `docs/release-0.13.5-publication.md`.

## Core 0.13.5 — adesione e durata, preparata 2026-10-18

- **Scritto:** Spec 008 v0.8.4, Spec 013, ADR 0012/0016; DATA_FINE limita
  l'adesione inclusiva, non la validità economica successiva all'attivazione.
- **Implementato:** parser v6/mapping v2, contesto economico prospettico,
  economic_terms e capability portal_offer_economic_validity; prezzi default,
  durate esplicite, scadenze autonome e sconti mantengono significati distinti.
  I nodi Sconto non modellati non vengono più ignorati nel percorso proiettato.
- **Verificato:** 895 test / 95,00%, Ruff, mypy e lock check passano; quota
  annua 84/120, differenza IVA inclusa 39,60 EUR, ranking e sconto semestrale
  sono attesi indipendenti. Replay ufficiale: 257 candidate invece di otto,
  con 57 durate oltre un anno; è normalizzazione, non live billing/regolazione.
- **Aperto separatamente:** pubblicazione, artefatto adottato da Platform,
  nuovo refresh v6, collaudo HTTP/worker/browser e deployment. Nessun
  commit/push/tag incluso. Report: `docs/offer-economic-validity-0.13.5.md`.

## Release Core 0.13.4 — pubblicata 2026-10-18

- Commit `b4de15af1561eb3cef33910bca7e60bc4ead1bdb` e tag `v0.13.4` pubblicati
  su GitHub. La [Release](https://github.com/giulios123/italian-energy-core/releases/tag/v0.13.4)
  è verde su CI `main` e tag, Python 3.12–3.14 (run `39145299869` e
  `39145469387`).
- Trusted Publishing `39145646425` è riuscito; [PyPI](https://pypi.org/project/italian-energy/0.13.4/)
  espone wheel e sdist `0.13.4`. Digest coincidenti con gli asset GitHub:
  wheel `b353a9510d1d216d27d36b1f23deb79028fcb1513fd5d59f9f26bd80b914deca`,
  sdist `3f656573fff136f948c99eff46c5eaf2431885db3ab333edc02240a143f945b9`.
- Gate locale: 842 test, 95,05% branch coverage, Ruff check/format, mypy,
  pre-commit, lock check, build wheel/sdist, smoke isolati e `git diff --check`
  passano. Il runtime Platform non è stato aggiornato.
- Limite aperto: l'audit del filtro temporale non conferma la validità
  economica delle tariffe per l'intero anno. Le otto offerte che superano il
  filtro non provano copertura dei dodici mesi.

## Release Core 0.13.3 — pubblicata 2026-10-18

- Commit `e2226e63c4ae3e7ab8431409c1fbba2c9e1cd05e` e tag `v0.13.3` pubblicati su GitHub. La [Release](https://github.com/giulios123/italian-energy-core/releases/tag/v0.13.3) è stata pubblicata dopo CI verde su `main` e sul tag, Python 3.12–3.14 (run `39119112136` e `39119175159`).
- Il workflow Trusted Publishing `39119298409` è riuscito; [PyPI](https://pypi.org/project/italian-energy/0.13.3/) espone wheel e sdist `0.13.3`.
- Gli SHA-256 PyPI coincidono con gli asset GitHub: wheel `3df0bee7a3519dc739591e78bf10b6590db055c078f079c17b1198cd7863cd5c`, sdist `0eb59d4d86d7c4f89ed2f62d0f4a9730e978d160789274cd027544078b82bc7c`.
- Gate locale: 801 test, 95,21% branch coverage, Ruff check/format, mypy, pre-commit, lock check, golden privato, wheel/sdist, smoke isolato e `git diff --check` passano. L'adozione Platform è separata.

## Portale Offerte — riferimento CdispD aggregato, 2026-10-18

- **Scritto:** Spec 008 addendum v0.8.2 introduce il contratto
  `italian-energy/cdispd-reference-snapshot/v1` e la capability
  `portal_cdispd_reference_pricing`, preservando il mapping v0.8.1.
- **Implementato:** Core costruisce lo snapshot immutabile solo da bundle ARERA
  verificato. Per `TIPO_DISPACCIAMENTO=14` applica un unico addebito aggregato
  CdispD, con tariffa mensile e profilo residente/non residente; conserva
  validità, locator e provenance. Righe CDISPD inattese, doppioni o dati
  incompleti invalidano l'artefatto. Non fa split, carry-forward, stima a zero
  o maggiorazione perdite. Il codice 99 resta invariato. Preflight e confronto
  escludono la singola offerta non coperta, senza rendere globalmente non valido
  il catalogo se restano alternative complete; ID e digest dello snapshot sono
  inclusi negli input verificati e nel digest del risultato.
- **Verificato:** suite completa 814 test, branch coverage 95,06%, Ruff check e
  format, mypy `src tests` e `git diff --check` passano. Le regressioni coprono
  importi attesi indipendenti, entrambi i profili, intervalli mensili
  half-open, righe CDISPD non supportate, copertura incompleta e codice 99.
- **Limite aperto:** i valori disponibili non coprono novembre 2026–ottobre
  2027; le offerte con codice 14 restano escluse dalla proiezione annuale finché
  non esiste uno snapshot verificato che copra ogni mese. Non è stata eseguita
  acquisizione HTTP live, release Core o adozione Platform.


## Portale Offerte — esclusione temporanea tipo `04` — 2026-10-16

- Decisione esplicita dell'utente registrata in Spec 008, ADR 0012 e
  `memory-bank/decisions.md`: ignorare economicamente solo il valore esatto
  `TIPO_OFFERTA=04`, conservando record e provenance e continuando il catalogo.
- Aggiunti il tipo sorgente `unsupported` e il codice di esclusione
  `unsupported_offer_type`. Il normalizzatore lo registra prima del mapping
  tariffario; raw fields e locator restano auditabili nei conteggi. Il parser
  v2 non interpreta i prezzi del record escluso. Tipi diversi sconosciuti e
  metadati obbligatori mancanti continuano a produrre errore.
- Test prima del fix: due regressioni fallite sul parser. Dopo il fix:
  29 test dell'importer e suite Core completa 770 passati, branch coverage
  95,04%, Ruff check/format e mypy `src tests` passati.
- Replay offline sul file Mercato Libero ufficiale del 14 ottobre, digest
  `7de4c0df3fc0dcc22589a4d28e43ac09dd75ed088bdad3da2af1e3f27f627dee`:
  3.540 record letti (646 fixed, 2.893 indexed, uno unsupported), byte
  originali invariati. Il record escluso è Alperia Power Eco Neves,
  `000368ESVML01XX5015672X261011XVE`. Non è un'acquisizione live corrente.
- Release Core 0.13.2 pubblicata su GitHub/PyPI il 2026-10-16. Il tag
  `v0.13.2` punta al commit `d8ac5c0bacf04f607e962571133ea72a751b76e8`;
  Trusted Publishing `38883880466` e CI su Python 3.12–3.14 per `main` e tag
  sono verdi.
- PyPI espone wheel e sdist; i digest coincidono con GitHub `SHA256SUMS`:
  wheel `bbdc5b429ea367c9159ca5830b240c3b28cead124e5a73574565bef0fce40dbe`,
  sdist `3a15585851aea318558be7f714f45fd0044e822a73d6a700ea198905df2d4a6e`.
  L'installazione isolata dalla release PyPI importa la versione `0.13.2`.
- La wheel Platform resta alla 0.13.1 e l'adozione è separata; nessun
  controllo normativo è stato modificato.

## M22 — rubrica ufficiale Gazzetta e replay live — 2026-10-08

- L'adapter Gazzetta ora conserva la rubrica canonica letta dal markup
  `span.rubrica`. Rubrica mancante, vuota o con struttura annidata non
  supportata genera errore Core e non produce una scansione completa.
- Aggiunta una regola versionata solo per la rubrica esatta
  `ESTRATTI, SUNTI E COMUNICATI`; le altre rubriche restano review salvo policy
  puntuali. Nessun filtro per titolo o keyword.
- Rieseguito `refresh_regulatory_state` live al 2026-10-08 con tutti i cinque
  canali. Risultato: 1011 record, 3 `SUPPORTED`, 364
  `IRRELEVANT_BY_VERSIONED_RULE`, 644 `REVIEW_REQUIRED` (39 ARERA, 556
  Gazzetta, 49 Normattiva). La policy riduce di 358 i finding Gazzetta; il
  numero residuo descrive record d'indice non collegati, non altrettante
  modifiche ai valori Q4.
- Candidate Q4 ricostruito con ID
  `regulatory-anchor-candidate:8171d18ee60eac067092ee0e7653c475499da9966fdbcfda55c8770846337e1e`
  e SHA-256
  `902354107ae452185c3a3a7d9d83dab9b2886c27a287378619b8debea0d107db`;
  validazione 13 fatti/11 decisioni superata. Coverage non pronta per
  `unsupported_regulatory_source`; nessuno stage o promotion e
  `source_preflight.ready=false`.
- Conclusione M22: il candidato esiste e i valori sono validati dal parser,
  ma Q4 non è attivo. Non serve classificare i 644 record a mano. M23 deve
  implementare il grafo versionato delle fonti per campo e collegare gli atti
  modificanti con identificatori ufficiali; record nuovi o ambigui restano
  fail-closed. Poi servono replay live, coverage, stage/promotion e comparison
  offline.
- Gate Core: 678 test, 95,00% branch coverage, Ruff check/format, mypy su
  `src tests` e `git diff --check` passati. Docker/PostgreSQL/DB test esclusi
  su richiesta. Nessun commit/tag/push/release.

## M21 — relazione Normattiva→atto modificante verificata — 2026-10-08

- Interrogata in sola lettura l'API ufficiale Normattiva con TLS verificato.
  La risposta attribuisce l'aggiornamento del TUA `095G0523` del 2026-09-25
  all'atto modificante `26G00184`.
- Verificati la Legge 166/2026 in Gazzetta e il testo coordinato ufficiale del
  DL 133/2026: la misura modifica temporaneamente l'accisa del gasolio e scade
  il 2026-09-05, quindi non cambia l'accisa domestica elettrica del Q4.
- Aggiunto `latest_amending_act_ids` al record Core; l'adapter Normattiva ora
  preserva gli identificatori ufficiali. Classifier e test riconoscono solo la
  relazione esatta TUA→26G00184 e il corrispondente record Gazzetta.
- Test mirati: 4 passati. Il report live completo non è stato rieseguito; il
  precedente conteggio review resta l'ultimo report certificato e Q4 rimane
  `UNVERIFIED`, non staged/promosso. M21 chiude un caso preciso, non l'intera
  certificazione.
- Replay diagnostico dei record completi della scansione stateless, aggiornati
  con la risposta Normattiva live e le nuove regole: 1011 record, 3
  `SUPPORTED`, 1002 `REVIEW_REQUIRED`, 6 `IRRELEVANT_BY_VERSIONED_RULE`.
  Review residue: 39 ARERA, 914 Gazzetta, 49 Normattiva. Non è un report del
  workflow né prova di coverage pronta.
- Non sono state usate euristiche su titolo/keyword. Docker/PostgreSQL/DB test,
  commit, tag, push e release restano esclusi.
- Gate Core M21: 674 test passati con 95,00% di branch coverage, Ruff check e
  format, mypy su `src tests` e `git diff --check` passati.

## M20 — Scomposizione live della coda review — 2026-10-08

- Ricostruita da zero, con fonti ufficiali e TLS verificato, una scansione
  diagnostica completa dal 2026-09-01 all'08/10. I cinque canali hanno
  restituito 1011 record: ARERA atti 41, ARERA tariffe 1, ADM 2, Gazzetta 917,
  Normattiva 50. La scansione non ha riusato cursori o snapshot precedenti e
  non sostituisce il report del workflow usato per il candidate.
- Disposizioni nella scansione diagnostica: 3 `SUPPORTED`, 1004
  `REVIEW_REQUIRED`, 4 `IRRELEVANT_BY_VERSIONED_RULE`. Review per canale:
  ARERA atti 39, Gazzetta 915, Normattiva 50. Il singolo record di differenza
  rispetto al report M19 va riconciliato confrontando i report e i relativi
  input prima di trattare i due totali come equivalenti.
- Identificato il problema strutturale: l'adapter Gazzetta appiattisce ogni
  sommario di Serie Generale a codice/titolo/data/URL; non registra il legame
  dell'atto alle disposizioni dell'anchor. La coda da 915 non significa 915
  modifiche tariffarie. La lista Normattiva contiene anche il TUA delle
  accise e non può essere ignorata in blocco. Gli atti ARERA richiedono scope
  legato ai settori/campi, non alle parole del titolo.
- Prossimo lavoro Core: fonti e disposizioni esplicite per campo Q4; relazioni
  ufficiali fra atti e fonti monitorate; parser solo per gli atti che toccano
  tali disposizioni; replay completo, coverage, stage, promotion e preflight.
  Nessuna review massiva manuale. Fino al completamento il Q4 resta non attivo.

## M19 — Candidate Q4 aggiornato e classificazioni esatte — 2026-10-08

- Eseguita la discovery live completa dei cinque canali. Il Core ha acquisito
  nuovamente le due disposizioni IVA Normattiva con vigenza `2026-10-08` e
  verificato il 10% IVA. I due digest sono `3131100857ef19810e425b0330d2521fb698391419c5c5068ba72dd4b8cf148c`
  e `8aa066590d1e5e86e6a539367743a3563ec97e73b5c8047e72d74da2215b361e`.
- Esaminati PDF e workbook ufficiali ARERA 338/2026/R/eel. Aggiunta la regola
  puntuale `arera-338-sale-terms-out-of-projection-anchor` v1.0.0: i campi
  aggiornati (vendita maggior tutela/STG e fasce orarie) non appartengono allo
  scope del `DomesticProjectionAnchor` corrente. La regola non dichiara quei
  dati irrilevanti per altri prodotti Core.
- Aggiunte regole esatte/versionate per le due pubblicazioni ADM Q4 e per le
  due edizioni ADM storiche supersedute. Gli atti diversi o con metadati
  discordanti restano review; non sono usati filtri per titolo o keyword.
- Rigenerato attraverso `refresh_regulatory_state` il candidate canonico Q4
  in `src/italian_energy/data/billing/arera-domestic-bt-projection-anchor-2026-q4-candidate.json`.
  ID `regulatory-anchor-candidate:8171d18ee60eac067092ee0e7653c475499da9966fdbcfda55c8770846337e1e`,
  SHA-256 `902354107ae452185c3a3a7d9d83dab9b2886c27a287378619b8debea0d107db`;
  snapshot 2026-10-08, validità `[2026-10-01, 2027-01-01)`, 13 fatti e 11
  decisioni con mapping validato. Non è un anchor attivo: è `UNVERIFIED`.
- La discovery è completa ma riporta 3 `SUPPORTED`, 1003
  `REVIEW_REQUIRED` e record ulteriori risolti da regole di irrilevanza
  versionate. Coverage fallita con `UNSUPPORTED_REGULATORY_SOURCE`; nessuno
  stage/promotion, `source_preflight.ready=false`. Q3 resta scaduto e immutato.
- Modificati i classifier e i test di discovery/candidate; test mirati: 45
  passati. Gate Core completo: 669 test, 95,02% branch coverage, Ruff check e
  format, mypy su 104 file e `git diff --check` passano.
- Docker, PostgreSQL e DB di test saltati su richiesta. La 0.13.0 non è
  certificata né rilasciata. Nessun commit/tag/push.

## M18 — candidate anchor Q4 da fonti ufficiali live — 2026-10-07

- Acquisiti e parsati da Core ARERA 343, i PDF ADM aggiornati il 26/09 e
  06/10/2026 e le due versioni Normattiva DPR 633/1972 datate 07/10/2026.
  Il parser ADM produce `0.0227 EUR/kWh` in entrambe le edizioni; Normattiva
  produce IVA `10%`; ARERA 343 genera quattro conferme esplicite per ASOS,
  ARIM, UC3 e UC6.
- Riacquisito il workbook annuale ARERA 575: digest SHA-256 identico a quello
  nel Q3; supporta la validità annuale dei componenti di rete già riferiti
  dall'anchor precedente.
- Creato il candidate canonico Q4
  `src/italian_energy/data/billing/arera-domestic-bt-projection-anchor-2026-q4-candidate.json`,
  ID `regulatory-anchor-candidate:bf9c64b03f7ac59c2ba30c3f4532841cadc8cedb533c77d60cd6b0aee4abd0dc`.
  Contiene 9 oneri, accisa e IVA; validità `[2026-10-01, 2027-01-01)` e
  snapshot `2026-10-07`. Canonical round-trip e validation mapping passano.
- Il candidate resta `UNVERIFIED`: la discovery completa non è stata risolta
  e non sono stati eseguiti coverage verification, stage o promotion. Il
  preflight rimane chiuso; il Q3 storico resta immutato.
- Esaminate la delibera ARERA 338/2026/R/eel e le sue tabelle ufficiali
  (digest `d97489dac8a3c5e0682a5f9fc462d647e43adcd08549cab059c8e0ad2f61bc4a`
  e `3edb84c7e1f8f779167f906e5b8cceca19090ae1f183e2e866a05269dda53736`).
  I corrispettivi PE/PD/PED/PPE, CCM/CPSTG e fasce TIV non sono campi del
  modello anchor corrente; il finding resta aperto finché non viene registrata
  una decisione d'ambito versionata o aggiunto il mapping pertinente.
- Test contrattuale offline aggiunto per il candidate. Gate Core: 664 test,
  95,01% branch coverage, Ruff check/format, mypy e `git diff --check` verdi.
  Docker/PostgreSQL e test DB saltati su richiesta. Nessun commit/tag/push/
  release; la 0.13.0 resta distinta dal candidate e non è certificata.

## M16 — TLS, adapter live e timestamp del rollover — 2026-10-07

- Il trasporto Core usa il trust store nativo con verifica certificato e
  hostname attiva. I test verificano i flag TLS; le richieste live ai cinque
  registri e al PDF ARERA 343 sono riuscite senza bypass TLS.
- Gli adapter deduplicano la stessa delibera ARERA quando ID/data/URL
  coincidono e accettano il separatore con spazio osservato nel nome del PDF
  ADM; conflitti di metadati restano errori tipizzati.
- Regression test TDD: il candidate era timestampato all'avvio, prima dei byte
  acquisiti. Il Core ora registra candidate, digest evidence, stage e promotion
  dopo le operazioni che attestano. Il test mirato passa e il nuovo run non
  restituisce più il falso `SOURCE_CHANGED_UNEXPECTEDLY`.
- Certificazione live aggiornata: tutti i cinque canali completi il 2026-10-07,
  970 record; 1 `SUPPORTED`, 966 `REVIEW_REQUIRED`, 3 irrilevanze versionate.
  Candidate non costruito per `INCOMPLETE_COVERAGE`/atti non risolti; l'anchor
  Q3 è scaduto il 2026-10-01; `source_preflight.ready=false`. La 338/2026/R/eel
  e gli update ADM/Gazzetta/Normattiva non hanno ancora mapping/prove Core
  sufficienti. Il run è in-memory e non certifica store e worker Platform.
- Gate Core dopo M16: 663 test passati, 95,01% branch coverage, Ruff check e
  format, mypy su 103 file, `uv lock --check --offline` e `git diff --check`
  passano. Wheel e sdist 0.13.0 costruite; smoke in ambiente isolato conferma
  versione, import della factory e TLS `CERT_REQUIRED`/hostname attivi.

## M17 — Piano residuo e gate Platform ripetuto — 2026-10-07

- Spec 014 §24 ora elenca i cinque passaggi residui con file, gate e criteri
  d'uscita. La risoluzione dei 966 finding è impostata come chiusura del
  perimetro tramite relazioni normative ufficiali/versionate; non come review
  manuale indiscriminata né classificazione euristica.
- Verifica non-integration Platform ripetuta: Ruff check/format, mypy su
  `src tests`, lint architetturale, controllo licenze, `git diff --check` e
  233 test passano, coverage 90,10%.
- La suite PostgreSQL 17 non è stata eseguita: l'ambiente non ha
  `ENERGY_PLATFORM_DATABASE_URL` configurato e Docker non è disponibile.
- Nessun nuovo candidate live, promozione o release: il preflight resta chiuso
  finché la coverage fiscale/regolatoria del Q4 non è verificata.
- La release 0.13.0 resta bloccata dal gate live e dall'end-to-end Platform;
  non sono stati creati commit, tag o push.

## Parser e mapping della delibera ARERA 343 — 2026-10-07

- L'utente ha fornito il PDF ufficiale ARERA 343 nel path locale privato. Replay
  offline: 427.425 byte, SHA-256
  `685691673341be23f479823c61b18c37fe24360f629ff3f8b3c5c847888db30e`; il
  documento non è stato copiato nel repository o nelle fixture.
- Aggiunto `arera-343-q4-confirmation` v1.0.0, vincolato a documento, URL, atto,
  date, otto pagine e clausole attese. Emette solo quattro assertion
  non numeriche per ASOS, ARIM, UC3 e UC6; clausole o layout inattesi producono
  review. Il mapper le lega ai valori/fact dell'anchor precedente attraverso
  `confirm_value`, valida periodi e fonti precedenti e richiede la fonte
  annuale `arera_575` per `network_total`. Nessun importo è estratto o copiato
  implicitamente.
- Acquisition conserva distinti URL del record ARERA e URL del PDF effettivo.
  Coverage ammette l'assertion futura fuori dalla validità Q3 e richiede la
  materializzazione esplicita quando il periodo si sovrappone. Il workflow
  sintetico verifica staging il 30/09, promozione il 01/10, preflight pronto e
  nessuna rete durante il confronto.
- Test aggiunti per replay, parser malformato/layout/clausole variate, mapping,
  provenienza e validazione del modello assertion. Gate Core: 657 test,
  95,01% branch coverage, Ruff check/format, mypy `src tests` e
  `git diff --check` verdi.
- Non è stato eseguito un nuovo job live. Il report della discovery live del
  2026-10-05 contava 853 finding prima dell'aggiunta del parser; il conteggio
  non è stato ricalcolato dopo la classificazione locale della 343. Nessun candidate Q4 reale è stato
  costruito o promosso, l'anchor incluso è scaduto e il preflight reale resta
  false. Il parser della 343 non chiude gli altri finding o certifica il job
  Platform end-to-end. Nessuna release 0.13.0, commit, tag o push.

## Parser ufficiali ADM e Normattiva per il rollover — 2026-10-05

- Aggiunto `AdmDomesticExcisePdfParser` v1.0.0 per il layout ADM nazionale
  esatto: pagina 5/11, data italiana verificata contro il record ADM, riga
  domestica associata al token con coordinate del PDF, unità EUR/kWh e
  riferimento D.M. 30/12/2011. L'acquisitore assegna layout e `source_id`
  solo per record ufficiali con ID/data/path coerenti. Il parser fail-closed
  su PDF cifrato/malformato, layout inatteso, riga o importo ambiguo e richiede
  `pypdf` nell'extra `arera`.
- Replay offline end-to-end `OfficialRegulatoryDocumentAcquirer` → registry sul
  PDF ADM conservato privatamente: un fatto `0.0227 EUR/kWh`, con digest
  `4bd14b283e63a3a6c7518795010f9e1ac2ff96c9c8d52deee99e03a5631c0d33`, uguale
  alla fonte nell'anchor incluso. Il file non è stato copiato nel repository e
  questa tranche non ha fatto un nuovo fetch live. Il `date.max` usato come
  estremo tecnico “fino a sostituzione” resta subordinato a discovery ADM
  completa e ricontrollo al cutoff; non attesta da solo validità futura.
- Registrati i parser VAT esatti per Tabella A Parte III n. 103 e DPR 633/1972
  art. 16 AKN datato. Test sintetici provano valori/fatti/provenance, layout
  alterati, date invalide/non applicabili, clausole diverse, MIME/identità
  sconosciuti e parsing PDF non disponibile. README, Spec 014, ADR 0017 e
  `active-context.md` allineati; manifest, schema API e anchor pubblicato non
  cambiano.
- Gate Core: 626 test, 95,01% branch coverage, Ruff check/format, mypy su
  `src tests`, `uv lock --check --offline` e `git diff --check` verdi. Il
  confronto resta offline. Nessun candidate Q4 è stato costruito o promosso e
  `source_preflight.ready` resta false: la delibera ARERA 343 e la catena dei
  suoi effetti non sono verificabili senza il PDF, che l'utente aggiungerà
  appena disponibile; restano inoltre finding fiscali da interpretare.
  Nessun commit, tag, push o release.

## Verifica live dei cinque registri e classifier Gazzetta — 2026-10-05

- Discovery delimitata `2026-09-04`–`2026-10-05`: cinque canali completi —
  ARERA atti 43 pagine/29 record, ARERA tariffe 1, ADM 1, Gazzetta 775,
  Normattiva 1 pagina/49 atti. Il report ha `scans_complete=true` e 853 finding
  da interpretare/classificare; questo prova la lettura degli indici, non
  l'assenza di atti pertinenti o la loro applicabilità.
- Il client urllib Python locale non valida la catena Normattiva. La stessa
  richiesta è riuscita via macOS SecureTransport mantenendo TLS attivo
  (`http 200`, verifica 0); i byte JSON (44.680) digest
  `3f580e212d8e5761dcb5bb6a8cafe93e1dc93fd67257a809e1a11b77fcd40142` sono stati
  passati all'adapter Core e validati. Non si è ignorato o disabilitato TLS.
- Il registro Gazzetta usa il path case-sensitive
  `/atto/serie_generale/caricaDettaglioAtto/originario`. Il classifier
  attendeva il path minuscolo e lasciava `26A04702` e `26A04766` in review
  generica. Allineati i matcher e i test ai metadati ufficiali osservati;
  replay offline dei due record ora restituisce le rispettive regole
  `IRRELEVANT_BY_VERSIONED_RULE`. Gli atti non generano facts.
- Le pagine ufficiali ARERA di riepilogo indicano conferme Q4 per le famiglie
  A_SOS/A_RIM/UC3/UC6 e GS/RS/UG1/RE/UG3, ma non sostituiscono il body 343 e la
  disposizione puntuale per ogni fact richiesta da Spec 014 §19. Non sono stati
  trasformati in effects o candidate.
- TDD: i due test con URL live fallivano prima della correzione; dopo passano
  con il test dei lookalike (3/3). Gate Core completo: Ruff check/format, mypy
  su 103 file, 591 test, 95,05% branch coverage e `git diff --check` verdi.
  `343/2026/R/com` resta review; PDF ufficiale ancora HTTP 502. Nessun candidate
  Q4 reale, promozione o preflight ready. Nessun commit/tag/push/release.

## Classificazione puntuale del D.Lgs. 148/2026 — 2026-10-05

- Il testo ufficiale Gazzetta degli [artt. 12](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=26A04702&art.dataPubblicazioneGazzetta=2026-09-04&art.flagTipoArticolo=0&art.idArticolo=12&art.idGruppo=9&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1) e [32](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=26A04702&art.dataPubblicazioneGazzetta=2026-09-04&art.flagTipoArticolo=0&art.idArticolo=32&art.idGruppo=14&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1) è stato verificato rispetto ai soli tassi fiscali dell'anchor elettrico domestico: il primo riguarda termini di detrazione IVA, il secondo gas e casi specifici relativi a produttori/usi; non cambia le aliquote modellate.
- Spec 014 §20 e ADR D17 registrano la regola Core esatta `gazzetta-dl148-domestic-electricity-rates-out-of-scope/v1.0.0`. Solo il record `26A04702` con canale/date/URL attesi è irrilevante per questo perimetro; non produce facts, mentre lookalike e altri atti restano review.
- TDD: il test della regola falliva prima del classifier; dopo l'implementazione la suite discovery passa (39 test). Gate Core: 591 test, 95,05% branch coverage, Ruff check/format, mypy `src tests` e `git diff --check` verdi. Nessuna migration o variazione API/schema; la scansione live limitata e incompleta successiva è documentata sopra, candidate Q4 e preflight ancora bloccati. Nessun commit/tag/push/release.

## Verifica del materiale ARERA 343 per il parser — 2026-10-05

- La [scheda ufficiale ARERA 343/2026/R/com](https://www.arera.it/atti-e-provvedimenti/dettaglio/26/343-26)
  conferma pubblicazione il 29/09 ed efficacia dal 01/10. La [pagina operatore
  delle componenti](https://www.arera.it/en/area-operatori/prezzi-e-tariffe/oneri-generali-di-sistema-e-ulteriori-componenti)
  conferma alcune serie precedenti; il [comunicato Q4](https://www.arera.it/comunicati-stampa/dettaglio/elettricita-maggior-tutela-373-nel-iv-trimestre-2026-per-i-clienti-vulnerabili)
  contiene totali bolletta aggregati, non i 12 fatti Core per profilo/quota.
- Dal sorgente HTML della scheda è stato estratto l'URL esatto
  `https://www.arera.it/fileadmin/allegati/docs/26/343-2026-R-com.pdf`; il
  fetch via client Core, curl con retry e browser ha restituito HTTP 502
  (`nginx/1.28.0`). Non è stato acquisito né hashato il PDF.
- Acquisite le pagine tariffarie ufficiali: oneri, 183.257 byte,
  SHA-256 `8510582e29e18c908ccc030729c0db6fab5c785ae3f41cc78d6126e6c98ad8a7`
  (A_SOS conferma valori dal 01/07/2026; A_RIM dal 01/01/2026); tariffe gas,
  169.407 byte, SHA-256
  `69edbde3f83dee3bee3ea2fc1b90ded7229a237cd63d752851143742bf14c0f8`
  (GS/RS/UG1 da Q1 2026, RE da Q3 2025, UG3 da Q2 2024). Sono conferme
  ufficiali circoscritte ma non producono da sole tutti i facts profilo/quota.
- Riacquisito il workbook ARERA 227/Q3 esatto: 50.308 byte, digest uguale a
  quello congelato nell'anchor. Questo verifica i byte del predecessore, non
  prova l'effetto normativo Q4. La discovery live non è stata ripetuta e il
  finding 343 resta `REVIEW_REQUIRED`; nessun candidate reale e
  `source_preflight.ready == false`.

## Irrilevanza versionata del decreto diesel fuori Q4 — 2026-10-05

- Dopo la consultazione del testo ufficiale integrale, `26A04766` è stato
  classificato dal Core con `gazzetta-diesel-excise-out-of-scope/v1.0.0` e
  `IRRELEVANT_BY_VERSIONED_RULE`. L'art. 1 riguarda gasolio carburante dal 6
  al 10 settembre 2026, prima del Q4 elettrico che inizia il 1° ottobre.
- La regola richiede Gazzetta, ID atto/documento, date e URL esatti; un
  lookalike o metadati discordanti restano review generica. Non estrae né cambia
  valori e non si estende ad altre disposizioni fiscali. ADR D16 registra
  decisione, alternative, motivazione e conseguenze; D15 rimane come scelta
  iniziale esplicitamente superata per questo solo atto.
- Test TDD: l'atteso esito `IRRELEVANT_BY_VERSIONED_RULE` falliva prima della
  regola; dopo l'implementazione la suite discovery mirata passa (39 test).
  Gate Core dopo la modifica: 591 test, 95,05% branch coverage, Ruff check e
  format, mypy `src tests` e `git diff --check` verdi. Nessuna migration,
  release, commit, tag o push.
- La regola elimina un falso blocker noto ma non crea facts, candidate o
  promotion. `source_preflight.ready` rimane false per i restanti blocker; non
  è stata ripetuta la scansione live.

## Classificazione del decreto accise 26A04766 — 2026-10-05

- Discovery predefinita ora assegna ai metadati Gazzetta esatti del decreto
  MEF `26A04766` la regola Core `known-q4-excise-act-review/v1.0.0`. L'esito
  resta `REVIEW_REQUIRED`; un ID uguale con data o URL discordanti resta review
  generica. Non viene estratto né applicato alcun valore.
- Il testo ufficiale consultato riguarda gasolio usato come carburante dal 6 al
  10 settembre 2026. Poiché il classifier vede solo metadati e manca un parser/
  mapping fiscale che leghi contenuto, prodotto e validità ai facts elettrici,
  non deduce né variazione né irrilevanza per l'anchor.
- Test regression aggiunto prima della modifica: la regola falliva perché
  mancava; dopo l'implementazione `tests/unit/test_regulatory_discovery.py`
  passa (39 test). Gate Core completo: 591 test, 95,05% branch coverage, Ruff
  check/format, mypy su `src tests` e `git diff --check` verdi.
- Nessuna migration o modifica all'API pubblica. Q4 resta senza candidate reale
  o promozione e `source_preflight.ready` resta false. Decisione registrata in
  Spec 014 e ADR 0017 D15.

## Classificazione predefinita esatta degli atti noti — 2026-10-05

- Aggiunto `arera/rollover_classification.py`. In assenza di un classifier
  esplicito, discovery riconosce soltanto i metadati esatti già osservati per
  ARERA `343/2026/R/com` e Gazzetta `26A04702`, applicando
  `known-q4-act-review/v1.0.0`; l'esito resta `REVIEW_REQUIRED` finché non sono
  certificati parser, mapping ed effetto applicabile.
- Un ID identico con canale/URL/date/document ID diversi non prende la regola;
  qualsiasi record sconosciuto continua a richiedere review. Il classifier
  iniettato da test/replay conserva precedenza. Nessuna euristica, valore o
  fallback è stato introdotto.
- Aggiunti test per i due record esatti, metadati discordanti, record ignoti e
  override. Test discovery + rollover service: 73 passati. Gate Core completo:
  590 passati, 95,06% branch coverage, Ruff check/format, mypy `src tests`,
  `uv lock --check --offline` e `git diff --check` verdi. Il lock check ha usato
  una cache locale temporanea per rispettare il sandbox.
- Gate regolatorio invariato: nessun candidate Q4 reale né promozione;
  `source_preflight.ready == false`. Questa tranche migliora la decisione
  auditabile dei finding, non chiude la review.

## Regulatory rollover implementation locale e gate — 2026-10-04

- Verifica documentale live aggiuntiva: il PDF ADM ufficiale del 18 settembre
  (digest `4bd14b283e63a3a6c7518795010f9e1ac2ff96c9c8d52deee99e03a5631c0d33`)
  mostra a pagina 5, verificata visivamente, l'accisa domestica `0,0227
  EUR/kWh`. La pagina ARERA indica l'efficacia Q4 della delibera
  343/2026/R/com e conferme per componenti, ma il Core non emette ancora
  effects/facts completi con intervalli, profili e catene di provenance. Il
  D.Lgs. 148/2026 e gli altri finding fiscali restano da classificare. Il dato
  ADM uguale al Q3 non prova da solo validità futura; nessun candidate/promozione
  Q4, preflight ancora false.
- Non è stato aggiunto un fallback né un parser euristico: l'esito corretto per
  le fonti documentali non completamente mappate rimane `REVIEW_REQUIRED`.

- Core M1–M8 e Platform Spec 013 P1 sono presenti localmente. Core gate:
  `587 passed`, 95,06% branch coverage, Ruff check/format, mypy,
  `uv lock --check --offline` e `git diff --check` verdi.
- I cinque adapter ufficiali hanno completato una scansione live degli indici
  il 2026-10-04 e prodotto snapshot completi: ARERA atti 29 record/43 pagine;
  ARERA tariffe 1/1; ADM 1/1; Gazzetta 840/1; Normattiva 48/1. Il report Core
  risulta `REVIEW_REQUIRED`, 919 finding, nessun candidate e codici
  `current_anchor_expired`, `stale_coverage_evidence`,
  `unsupported_regulatory_source`, `incomplete_coverage`. Discovery completa
  non equivale a interpretazione regolatoria completa.
- ARERA ha pubblicato `343/2026/R/com` con effetto 2026-10-01 e la pagina
  ufficiale descrive conferme di componenti. Il Core non ha ancora un parser e
  mapping certificati per quegli effetti; il parser ufficiale disponibile resta
  il workbook ARERA Spec 005. I documenti fiscali nuovi e l'applicabilità del
  D.Lgs. 148/2026 restano in review. Nessun valore è stato copiato o inventato;
  nessun anchor Q4 è stato promosso e il preflight rimane false.
- Platform: 233 test unitari passati, coverage 90,10%;
  Ruff, format, strict mypy, architecture scan, Compose config e diff check
  passano. I sei test PostgreSQL 17 passano con `PYTHONPATH` sul sorgente Core
  locale; migration up/down/up verificata. Container locale costruito con
  wheel Core 0.13.0 e contract smoke passato. PyPI 0.12.0 resta incompatibile
  col pin Platform `>=0.13.0,<0.14.0`.
- Regressione PostgreSQL Platform v2 rieseguita sul database PostgreSQL 17
  dedicato: 2 test del repository passano. La suite verifica che il run v2 sia
  idempotente e che uno snapshot di discovery incompleto non sostituisca
  l'ultimo checkpoint completo; le letture storiche v1 restano supportate.
- `pyproject.toml` Core riporta 0.13.0 localmente. I risultati locali non
  certificano un wheel pubblicato, dati Q4, deploy o release. Nessun commit,
  tag, push o release.

## Follow-through discovery v2 e checkpoint — 2026-10-04

- Core: `DiscoverySnapshot` persiste decisione versionata, record ufficiale e
  completezza della classificazione. I finding di review seguono gli atti oltre
  la finestra di overlap; cambi dei metadati attivano review anche senza
  sovrapposizione. Acquisition può usare la provenance del finding storico.
  Snapshot v1 si caricano come non completamente classificati.
- Il worker non apre un candidato solo perché ripete finding `SUPPORTED`:
  verifica che i facts coprano il prossimo `valid_from`; i failure di
  acquisition restano retryabili. La regressione A→B prova che, dopo la
  promotion, i facts già attivi non generano un candidate futuro spurio.
- Platform produce il report rollover v2, richiede discovery/report v2 per il
  contratto corrente, continua a leggere run v1 persistiti e seleziona come
  cursore soltanto l'ultimo snapshot completo per canale.
- Gate Core completo: 587 test, 95,06% branch coverage, Ruff, format, mypy,
  lock offline e diff check verdi. Gate Platform: 233 unit test, 90,10%
  coverage, Ruff/format/mypy/architecture/Compose verdi; i due test PostgreSQL
  17 rilevanti passano.
- La discovery live resta `REVIEW_REQUIRED` con 919 finding. Mancano i parser e
  mapping fiscali Q4 e la conferma ARERA verificata; anchor Q4 non costruito né
  promosso, preflight false. Nessuna release, commit, tag o push.

## Completato

- Spec 014 / M8 — compatibilità e contract integration: aggiunta la capability
  `regulatory_anchor_rollover` e registrati schema IDs per candidate, coverage,
  discovery, attempt, state, event, report e preflight. Envelope canonici,
  façade Python e compare con `RegulatoryAnchorCoverageEvidence` verificati;
  il contratto legacy `refresh_regulatory_anchor` e il CLI `--refresh-anchor`
  restano invariati. ADR D9 registra perché non c'è `--rollover` CLI senza
  adapter live e repository durevole. Nessun version bump, build o release.
- Spec 014 / M7 — orchestrazione Core: `RegulatoryRolloverService` esegue
  refresh coverage, discovery, parsing/mapping esatti, candidate, verifica,
  staging e promotion; `source_preflight` e `resolve_active` sono offline.
  Test sintetici A→B 30/09→01/10 verificano anche rerun, outage temporaneo,
  digest mutato, atti/layout ignoti, review e compare senza rete. Gate finale
  M7–M8: 498 test, 95,09% branch coverage, Ruff, format, mypy e
  `git diff --check` verdi. Adapter live, parser fiscali, repository durevole e
  promozione reale non sono verificati; Platform P1 è la milestone residua.
- Spec 014 / M6 — repository/stage/promotion: aggiunti Protocol e store in-memory thread-safe con current/staged/history; put-if-absent verifica identità semantica e conserva il primo snapshot; attempt snapshots e audit ledger append-only. `stage`, `promote` e `revoke_staged` usano CAS sulla generation, richiedono adiacenza e coverage fresca alla data, e sono idempotenti; due worker concorrenti producono un solo effetto. Test: 28 casi state/repository; gate completo 465 test, 95,30% branch coverage, Ruff/format/mypy/`git diff --check` verdi. DB Platform differito a P1; nessun anchor reale promosso.
- Spec 014 / M5 — verification coverage e manual review auditabile: `RegulatoryCandidateCoverageResult` richiede scansioni complete per tutti i canali, source-check freschi per ogni documento del candidate e controlli digest per gli artefatti review. Differenzia `SOURCE_UNAVAILABLE`, digest mutato, coverage incompleta/stale e atto non supportato; le review di atti cambiati sono bound al digest osservato. Aggiunto `refresh_regulatory_coverage`; `refresh_regulatory_anchor` resta source-compatible e non costruisce un successore. Test: 33 casi dedicati; gate completo 437 test, 95,13% branch coverage, Ruff/format/mypy/`git diff --check` verdi. M6–M8 restavano da completare al gate M5; nessuna review live o anchor successivo reale.
- Spec 014 / M4 — mapping e candidate immutabile: composizione versionata delle
  12 charge richieste (due profili, network/system, tre quote), accisa e VAT;
  tutte le partizioni half-open devono avere copertura continua, stessa unità
  e unico valore `Decimal`. Candidate v2 rimane `UNVERIFIED`, contiene facts,
  provenance, decisioni di mapping, validazione e build key. Rifiuta valori
  mensili diversi nel periodo, gap, fonti fiscali mancanti, non contiguità con
  A, provenance incoerente e fatto duplicato con payload diverso. Rerun cambia
  artifact digest solo per tempi operativi, non build key/ID semantico. Test:
  17 casi candidate; gate completo 404 test, 95,04% branch coverage,
  Ruff/format/mypy/`git diff --check` verdi. M5–M8 restavano da completare al gate M4;
  nessun anchor reale è verificato.
- Spec 014 / M3 — parser/facts normalizzati: registry seleziona solo il tuple
  esatto canale/tipo documento/layout e non fa fallback; aggiunto il parser
  ARERA XLSX Spec 005, con verifica MIME e digest, `Decimal`, due profili,
  validità mensile, URL, fetched_at, pubblicazione, atto, parser/versione,
  cella e token OOXML originale. Formati fiscali PDF e layout non certificati
  sono `UNSUPPORTED_REGULATORY_SOURCE` o `PARSER_FAILURE` e non emettono fatti
  parziali. Test: 6 parser dedicati; gate completo 387 test, 95,08% branch
  coverage, Ruff/format/mypy/`git diff --check` verdi. Nessun anchor reale
  generato; M4–M8 erano ancora da completare al gate M3.
- Spec 014 / M2 — motore di discovery regolatoria implementato localmente:
  adapter versionati per ARERA atti, ARERA tariffe, ADM, Gazzetta Serie
  Generale e Normattiva; scan multipagina, periodi sovrapposti, provenance per
  URL/fetched_at/digest di ogni pagina, digest composito verificabile, cursori
  solo su scansioni complete e finding/review tipizzati. Test offline: 33 test
  discovery/acquisition; gate completo 381 test, 95,27% branch coverage,
  Ruff/format/mypy/`git diff --check` verdi. Non esistono ancora adapter live
  certificati; i canali non configurati falliscono chiuso. M3–M8 restano da
  completare e nessun anchor successivo reale è stato prodotto.
- Spec 014 / M1 — contratto e identità Regulatory Anchor Rollover:
  implementato localmente `RegulatoryFact`, `RolloverPolicy`, reason codes,
  canonicalizzazione/build key, digest artefatto, anchor schema v2 con snapshot
  anticipabile, schema/envelope v2. Il digest Q3 v1 resta fissato dal golden
  `13d106…dc9a9`; nessun valore o anchor successivo reale è stato costruito.
  Gate: 349 test, 95,32% branch coverage, Ruff check/format, mypy e
  `git diff --check` verdi. M2–M8 restano da implementare; nessun commit, tag,
  push o release.
- Refresh esplicito dell’anchor prospettico: aggiunti API/Core capability,
  envelope `RegulatoryAnchorRefreshResult` e CLI `--refresh-anchor` per
  riscaricare/controllare i digest degli otto documenti del package senza
  acquisire catalogo o GME. Le date `anchor.as_of` e del refresh restano
  separate; fonti mutate, anchor fuori validità, revisione mancante/ambigua e
  atti applicabili falliscono chiusi. Il confronto resta offline.
- Correzione locale della copertura anchor prospettica 2026-09-29: Spec 013 e
  ADR 0016 distinguono data snapshot, validità e copertura attestata per la data
  di confronto. Aggiunti `RegulatoryCoverageEvidence`, source preflight
  riusabile offline, bundle fonti e modalità CLI live/offline; envelope
  prospettici scritti in v2 e v1 mantenuti leggibili. Il 27 e il 29 settembre
  sono coperti da test con evidenza; il 1° ottobre scade questo anchor. Fonti
  alterate, revisione mancante/incerta o atto applicabile bloccano il gate.
  Nessuna revisione live dei registri è stata eseguita in questa milestone e la
  Platform resta da allineare. Gate locali: 321 test, branch coverage 95,42%,
  Ruff, format, mypy e `git diff --check` verdi; nessuna nuova release.
- Release Core `v0.12.0` del 2026-09-28: Spec 013 beta storica, importer GME,
  anchor regolatoria/fiscale, servizio e envelope prospettici inclusi. GitHub
  Release con wheel/sdist/`SHA256SUMS`; PyPI pubblicato tramite Trusted
  Publishing OIDC. La Platform non è stata modificata.
- Struttura repository, packaging e CI definiti.
- Spec 001 e ADR iniziali scritti.
- Domain core, test unitari e property-based implementati localmente.
- Spec 002, `FixedPricingEngine` e test fixed implementati localmente.
- Spec 003, `IndexedPricingEngine` e test di validazione implementati localmente.
- Spec 004, `RegulatoryBillingEngine`, modelli ruleset, riconciliazione e fixture
  sintetiche implementati localmente.
- Ruleset pubblico domestico BT residente per il periodo 2026-05-01/2026-07-01,
  con provenance ufficiale, fixture di test sintetica e scenario tecnico privato
  sanitizzato preparati.
- `scripts/verify_private_golden.py` esegue il percorso completo
  `PricingRequest → FixedPricingEngine → RegulatoryBillingEngine` e verifica
  stabilità di `bill_id`, chiavi, provenance e riconciliazione.
- Spec 005, ADR 0009 e importer ARERA domestico 2026 implementati localmente:
  raw snapshot immutabili, fetch allowlisted, parser XLSX sicuro, Decimal da
  token OOXML, bundle source-faithful e diagnostiche fail-closed.
- Spec 006 Billing Coverage Expansion v0.6.0 implementata localmente: composer
  deterministico per i due segmenti BT domestici, fiscalità ufficiale versionata,
  proratazione TIT mensile, locator di provenance, ruleset/matrice JSON e loader
  senza dipendenza XLSX.
- Spec 007 Comparison Engine v0.7.0 implementata localmente: confronto all-in,
  `as_of` esplicito, matrice obbligatoria, ranking stabile, esclusioni candidate
  motivate e partite esterne visibili ma escluse.
- Spec 008 Portale Offerte Importer e integrazione frontend specificata come
  milestone locale v0.8.0 implementata: download open-data ufficiale allowlisted,
  snapshot/provenance, parser XML/CSV, indici storici, normalizzazione elettrica
  domestica BT, validità relativa/corrispettivi annuali e orchestrazione verso la
  007 con ledger completo delle esclusioni.
- Documentazione riallineata allo stato reale delle release: `v0.4.0` è una
  release GitHub pubblicata, il golden residente storico è riconciliato e
  `v0.6.0` resta locale e non pubblicata.
- Spec 009 Recommendation Engine v0.9.0 implementata localmente: policy hard,
  evidenze verificate, shortlist/decisione `switch` o `stay_current`, ID
  content-addressed e adapter dal risultato Portale 008.
- Spec 010 Contratto d'integrazione Core–Platform v0.10.0 implementata
  localmente: manifest/capability, façade storica domestica BT, envelope JSON
  versionati e `CoreContractError` con codici stabili; nessuna modifica alla
  repository Platform.
- Release Core `v0.11.1` completata: preflight tipizzato specificato, testato e
  pubblicato; 235 test passano con 95,16% branch coverage e tutti i gate locali
  sono verdi. Tag e release GitHub pubblicati, wheel/sdist/`SHA256SUMS` allegati,
  Trusted Publishing OIDC riuscito, hash PyPI riconciliati e installazione
  isolata verificata. L'accettazione staging Platform resta separata.
- Corretto il setup CI/dev della suite ARERA: `openpyxl` è dichiarato nel
  gruppo `dev` oltre che nell'extra opzionale `arera`, senza aggiungerlo alle
  dipendenze della wheel base.
- Preparata la Spec 011 v0.11.0 e ADR 0015 per il confronto prospettico:
  orizzonte da attivazione, input futuri tracciati, scenari base/stress,
  congelamento regolatorio esplicito e recommendation robusta; milestone
  documentale senza codice o bump di versione.

## Verificato

- Gate della sessione documentale 2026-09-30: Ruff check, Ruff format check,
  mypy `src tests`, 326 test e branch coverage 95,27% passano sullo stato locale
  preesistente; `git diff --check` è pulito. Questi gate non implementano la
  Spec 014 e non attestano discovery o anchor successivi live.
- Refresh anchor/API: 326 test passano con branch coverage 95,27%; Ruff check,
  format-check, mypy src/tests e `git diff --check` passano su Python 3.12.
  I test usano fetcher sintetici; la rete non è stata usata per attestare una
  copertura regolatoria reale.
- Il baseline della v0.4.0 aveva 91 test; la milestone 006 aggiunge test per
  composer, proratazione, matrice, artefatti e due profili sintetici.
- La suite corrente conta 138 test con branch coverage package 95,36% e
  `fail-under=95`.
- Ruff check/format, mypy strict e pre-commit passano localmente.
- Wheel, sdist, smoke install base/extra e smoke live del workbook ufficiale 2026
  passano localmente.
- `git diff --check` è pulito.
- La verifica privata passa per entrambi i golden reali: il percorso completo
  produce Bill stabili e riconcilia tutte le chiavi entro 0,01 EUR per voce e
  totale; la matrice espone il bimestre non residente come `golden_reconciled`.
- Il parser ARERA ha
  fixture sintetiche per residenti/non residenti, fiducia, layout, sicurezza
  ZIP, precisione e failure mode.
- La suite corrente conta 152 test con branch coverage package 95,56%; i test
  Comparison coprono fixed/indexed, baseline globale, esclusioni, percentuali,
  stabilità degli ID, matrice e partite esterne.
- La suite corrente conta 179 test con branch coverage package 95,11%; i test
  Portal coprono acquisizione allowlisted, schema drift, digest, BOM/encoding,
  validità relativa, applicabilità, duplicati, multi-indice e confronto end-to-end.
- Smoke live Portale eseguito separatamente con data esplicita `2026-09-08`:
  snapshot VERIFIED, 4.472 record e 156 punti indice; digest snapshot
  `67577e044c0b257e3b11cbf1ce3f346218c6e932279e9845098b35ea2bb0d23d`.
- La suite corrente conta 188 test; i 9 test Recommendation coprono soglie,
  rischio, durata, sconti, compatibilità legacy, invarianti d'ordine e adapter
  Portale.
- La suite corrente conta 218 test e branch coverage package 95,36%; i test
  d'integrazione coprono manifest, nove aggregati JSON, errori fail-closed,
  selezione degli artefatti residente/non residente, orizzonte storico e
  recommendation senza ricalcolo.
- Wheel e sdist `0.10.0` costruite; metadata, `__version__`, manifest e
  `CORE_SCHEMA_IDS` coincidono. Smoke in ambienti puliti: base con Portale e
  import ARERA lazy senza `openpyxl`, extra `arera` con importer XLSX.
- Dopo la correzione CI, `uv sync --locked --dev` installa `openpyxl==3.1.5`;
  la suite completa passa su Python 3.12.13 e 3.13.12 con 218 test e branch
  coverage 95,36%. Ruff check/format, mypy strict e `git diff --check` passano;
  Python 3.14 resta affidato alla matrice GitHub perché non è installato
  localmente.
- Smoke live separati verificati: ARERA snapshot
  `b43ac3fa4b96335634785e26ac68d27191e2a6a770ea8ebf51bdf88fce1d5f7b`;
  Portale dataset `2026-09-08`, 4.472 record, 156 punti indice, snapshot
  `67577e044c0b257e3b11cbf1ce3f346218c6e932279e9845098b35ea2bb0d23d`.

## Da completare

- Certificare parser/mapping Core per le fonti Q4 conservate, includendo gli
  effetti ARERA e l'applicabilità fiscale; costruire facts completi, verificare
  coverage, produrre il candidate Q4 e promuoverlo solo con il job Platform.
  Conservare intatto l'anchor Q3 legacy e l'esito fail-closed fino a quel gate.
- Il job e l'archivio Platform esistono localmente e il job chiama il workflow
  Core. Restano da verificare il replay end-to-end dei raw bytes dal Blob,
  l'esito `source_preflight.ready` con un anchor reale e l'uso di un wheel Core
  pubblicato compatibile; nessuna release è stata eseguita.
- Nessuna azione tecnica residua nella Spec 005; commit, tag, push e release
  restano esclusi e richiedono autorizzazione separata.
- Commit, tag, push e release della v0.6.0 restano esclusi e richiedono
  autorizzazione separata.
- Commit, tag, push e release della v0.7.0 restano esclusi e richiedono
  autorizzazione separata.
- Commit, tag, push e release della v0.8.0 restano esclusi e richiedono
  autorizzazione separata; lo smoke live del Portale non blocca la suite offline.
- Commit, tag, push e release della v0.9.0 restano esclusi e richiedono
  autorizzazione separata.
- Commit, tag, push e release della v0.10.0 restano esclusi e richiedono
  autorizzazione separata; l'allineamento della Platform è fuori milestone.
- L'implementazione della Spec 011, il rinnovo dell'anchor ARERA alla
  `quote_date`, i nuovi envelope/capability e l'allineamento della Platform
  restano milestone successive con autorizzazione separata.
- Verifica locale 2026-09-13: aggiunti test per acquisizione catalogo, scenari
  low/base/high, validazioni fail-closed, copertura billing e recommendation;
  232 test Core passano con 95,29% di branch coverage. Ruff check/format, mypy
  strict e `git diff --check` passano; nessun valore regolatorio è stato
  inventato.
- Preparato il workflow dedicato `.github/workflows/release.yml` per Trusted
  Publishing su PyPI: build wheel/sdist, smoke import, artifact condiviso e
  publish OIDC nell'environment GitHub `pypi`, con dispatch manuale per `v0.11.0`.
- Workflow `Publish to PyPI` eseguito con successo per `v0.11.0`: wheel e sdist
  sono presenti su PyPI; API metadata 200 e smoke import isolato da PyPI
  restituisce `italian_energy.__version__ == 0.11.0`.

## Catalogo reale — 2026-09-27

- Comando di acquisizione esatta con riepilogo JSON e errori Core espliciti,
  specificato nell'addendum operativo della Spec 008.
- Live Portale: 4.478 record, 156 punti indice, cinque file ufficiali; PUN e PE
  coprono gennaio 2020–giugno 2026. Persistenza nella Platform verificata tramite
  rilettura dei cinque file e validazione dei digest.
- Live ARERA: VERIFIED, stesso digest congelato, periodo 2026-01-01/2026-09-01.
- Scelta utente: beta con scenari storici base/-20%/+20%; acquisizione del
  catalogo e copertura economica restano verifiche separate.
- Verifica finale: 240 test passano, branch coverage 95,21%; Ruff check,
  format-check, mypy src/tests e git diff --check passano. Il nuovo comando è
  stato eseguito anche sul catalogo live 2026-09-27. Nessun commit, cambio di
  versione o pubblicazione.

## Specifica beta storica — 2026-09-27

- Risolto il doppio uso di 011: il Current Domestic Advisor rilasciato resta
  Spec 011; proposta forward e robusta rinumerata Spec 012 e differita.
- Aggiunte Spec 013 e ADR 0016 con confronto dei 12 mesi recenti e consecutivi,
  ripetizione sullo stesso mese, indici x0,80/x1,00/x1,20, anchor ARERA/fiscale
  puntuale e recommendation solo base.
- Il lavoro comprende importer GME e fonti regolatorie/fiscali correnti,
  output stimato additivo, CLI live, test dedicati e gate Core; è incluso nella
  release Core `v0.12.0`.
- Verifica live ufficiale: `projection_cli --date 2026-09-27 --verify-sources`
  ha restituito `verified`. Catalogo Portale: 4.478 offerte e 156 punti indice;
  snapshot `portal-snapshot:d425ff802cf6233ff1e86711718e91848b6d4664f1ddd129446376324e351d86`.
- GME: PUN Index GME mensile MGP Baseload, unità EUR/MWh convertita con
  `Decimal` in EUR/kWh, esattamente settembre 2025–agosto 2026; dodici mesi
  consecutivi senza buchi o duplicati. Prezzi medi GME per fascia di luglio e
  agosto 2026 acquisiti e verificati come serie distinta, senza auto-mapping
  alle offerte.
- Anchor: fonti 575/2025, 588/2025 e 227/2026 ARERA, ADM 18 settembre 2026,
  TUA D.Lgs. 43/2025 e decreto 26A01335, DPR 633/1972 Tabella A e art. 16
  Normattiva fissati al 27 settembre 2026. Otto digest live corrispondono;
  validità dell'anchor 2026-09-01/2026-10-01, usata in futuro solo come
  assunzione. L'aliquota IVA domestica del 10% è supportata separatamente da
  Tabella A n. 103 e art. 16.
- Verifica sintetica e gate: 311 test passano, branch coverage 95,22%, Ruff
  check/format, mypy e `git diff --check` verdi. Entrambi i golden privati e
  smoke dipendenze opzionali (`openpyxl` 3.1.5, `pypdf` 6.19.0) passano.
- La CLI live ha verificato le fonti, non una bolletta personale: nessun
  `ProjectedDomesticComparisonRequest` con dati utente è stato fornito. La
  Platform non è stata modificata.

## Regulatory Anchor Rollover — M23: anchor Q4 creato e promosso localmente — 2026-10-08

- La matrice Core `scope_domestic_projection_discovery` v1.0.0 correla i campi
  modellati agli indici ufficiali completi ARERA, ADM e alle relazioni Normattiva
  verso TUA `095G0523` e DPR 633/1972 `072U0633`. Le scansioni incomplete e i
  finding rimasti collegati o incerti continuano a bloccare la coverage.
- Replay deterministico del rapporto live completo acquisito il 2026-10-08;
  candidate coverage pronta. Repository Core in-memory: stage riuscito, una
  promotion da Q3 a Q4, anchor coverage pronta e `source_preflight.ready=true`.
- Anchor verificato: `regulatory-anchor:8171d18ee60eac067092ee0e7653c475499da9966fdbcfda55c8770846337e1e`,
  digest `641c71a677d98cefe6ec562fd5665a54d3620059e61d70c6a00c397238073ddf`,
  snapshot 2026-10-08, validità `[2026-10-01, 2027-01-01)`. Artefatto:
  `src/italian_energy/data/billing/arera-domestic-bt-projection-anchor-2026-q4.json`.
- Copertura datata ed evento di promozione sono persistiti in JSON versionati
  accanto all'anchor. Il loader e il CLI risolvono l'anchor con `as_of` e
  selezione half-open, preservando il loader no-argument Q3 per compatibilità.
- Confronto sintetico Q4 completato con tre scenari e rete disabilitata; stime
  future restano esplicitamente stime. I test dedicati Q4 verificano anchor,
  digest coverage, evento di promozione e confronto offline.
- Gate Core finale: 689 test, 95,05% branch coverage; Ruff check, Ruff format
  check, mypy `src tests` e `git diff --check` tutti verdi.
- Docker/PostgreSQL e DB di test esclusi su richiesta. L'evidenza è per
  `as_of=2026-10-08` e va rinnovata per date successive. Nessun commit, tag,
  push o release; la 0.13.0 non è pubblicata.

## Release Core 0.13.0 — pubblicata 2026-10-08

- Aggiornati changelog, README, Spec 014 §26 e stato roadmap per separare il
  rilascio del package Core dal gate persistente Platform, escluso su richiesta.
- Gate locale Core: 689 test passati, 95,05% branch coverage, Ruff check e
  format, mypy `src tests`, lock check e `git diff --check` passati.
- Commit/tag sorgente `e8306161d8b5056135a18f2c594cd56c1550bde9` /
  `v0.13.0` spinti; `bc97423095b87610250f9e02e7d4ceea0bedee23` corregge
  l'input del workflow dispatch sul branch `main` senza alterare il tag.
- CI GitHub verde su Python 3.12, 3.13 e 3.14; workflow Trusted Publishing
  `37806544781` completato con build, asset GitHub, smoke e publish PyPI.
- API PyPI conferma `italian-energy==0.13.0`. Hash pubblicati: wheel
  `a3cc6c11e93b9d398aa8c2f8c83c65614765eb6ea447f84b06e05fa7b3ab8518`, sdist
  `b65c065572f8c8f6d883d04ef4f0cd88f03d08142c41c6ffb3b49290f8aee327`;
  corrispondono agli asset GitHub. Installazione isolata PyPI conferma versione,
  capability `regulatory_anchor_rollover`, anchor Q4 e coverage pronta per
  `as_of=2026-10-08`.
- PostgreSQL, job persistente e accettazione Platform non sono inclusi; la
  coverage packaged è datata e va aggiornata per confronti successivi.

## Dependabot — aggiornamento virtualenv — 2026-10-08

- Risolti localmente i quattro finding Dependabot su virtualenv 21.7.8:
  GHSA-p58f-9548-mpm2 (corretto da 21.7.13), GHSA-x78j-v8h9-3j2q
  (21.7.12), GHSA-94p9-xgh2-xp45 (21.7.12), GHSA-9h9j-4vrj-gf7g (21.7.11).
- `uv lock --upgrade-package virtualenv` ha aggiornato `virtualenv` a 21.14.6
  e `python-discovery` a 1.6.1, salvando i digest PyPI in `uv.lock`. Il reverse
  dependency tree conferma che virtualenv è usato solo dal gruppo `dev` tramite
  pre-commit; i metadati di `pyproject.toml` e la versione applicativa restano
  invariati.
- Verifiche: `uv lock --check --offline`, Ruff check, Ruff format check, mypy
  `src tests`, `pytest --cov=italian_energy --cov-branch` (689 passati,
  95,05% branch coverage) e `git diff --check` verdi.
- Il lockfile è locale e non committato. GitHub potrà chiudere gli alert dopo
  aver acquisito la modifica sul branch predefinito; non è stato pubblicato un
  nuovo rilascio Core.

## Core 0.13.1 — fallback storico mensile PUN GME — pubblicata 2026-10-14

- Estesa la Spec 013 e l'ADR 0016 prima dell'implementazione. Il PDF mensile
  resta primario; solo HTTP 404 esplicito attiva lo ZIP annuale ufficiale.
  Errori di rete, integrità, layout e parsing non attivano il fallback. `_15`
  è la sola serie calcolata; `_60` resta controllo e non è un sostituto.
- Il parser OOXML usa ZIP standard e `defusedxml` già dipendenza base, risolve
  `Prezzi-Prices` tramite relazioni, legge solo data/ora/periodo/PUN e mantiene
  i token `Decimal`. Media a precisione interna 50, conversione EUR/MWh a
  EUR/kWh dividendo per 1.000, completezza giornaliera in `Europe/Rome`, digest
  SHA-256 e locator OOXML per la provenance. Nessuna dipendenza XLSX runtime.
- La verifica live dello ZIP `Anno2026.zip` del 2026-10-08 registra URL
  ufficiale, 23.672.630 byte, digest
  `55a8e0fc7efe71ab4830a42991802415e0b03bc11fa434e444a59a9385a686a0` e
  settembre `D23326:D26205` (2.880 periodi), media
  `207.54221705555555556979166666666666666666666666667 EUR/MWh`. La finestra
  `as_of=2026-10-08` live ha prodotto dodici mesi, ottobre 2025–settembre 2026.
- Il calcolo _15 coincide alla precisione esposta nei PDF GME di ottobre 2025
  (`111,04`), giugno 2026 (`132,50`), luglio (`157,04`) e agosto (`180,00`).
  Non si attribuisce al GME una regola di arrotondamento non documentata.
- Verifiche locali: 764 test passati, 95,04% branch coverage, Ruff check e
  format, mypy `src tests`, pre-commit, lock check offline e diff check
  passati. Wheel e sdist costruiti; smoke del wheel installato in venv separato
  conferma 0.13.1, 19 capability, 46 schema ID, dipendenze runtime senza
  `openpyxl` e `uv pip check` pulito.
- Commit/tag `4f507ae28775e96b19ff3d2e67334abb8f2d2012` / `v0.13.1` pubblicati
  su GitHub. CI verde sui run `38526576472` (main) e `38526575943` (tag).
- Release GitHub: https://github.com/giulios123/italian-energy-core/releases/tag/v0.13.1
  con wheel, sdist e `SHA256SUMS`. Workflow Trusted Publishing
  `38526766297` completato; PyPI conferma `italian-energy==0.13.1`, Trusted
  Publishing e attestazione GitHub Actions.
- SHA-256 pubblicati e verificati identici su PyPI e GitHub: wheel
  `3796f74fce84d3e121b00c235abf86eb50f25cdd3085d32b2e24f58fbd53edf8`, sdist
  `d2e7f30d0e5cd5dd93cd2797eceee8e76fc617caaf57615669a4361882659a90`.
- Handoff Platform: non modificata; mantenere
  `required-version = ">=0.13.0,<0.14.0"`. Per l'accettazione aggiornare pin
  puntuale/hash, verificatori artefatto/runtime e path del Dockerfile, poi
  ripetere i gate Platform inclusi PostgreSQL e worker. Lo storico GME non
  attesta catalogo o copertura ARERA.

## Correzione refresh giornaliero — 2026-10-17

- Individuate due cause del blocco del refresh: la coverage rivalutava come
  ambigua una assertion ARERA già recepita nell'anchor; l'indice tariffario
  incrementale vuoto poteva perdere gli act ID attestati dai finding supportati.
- Core ora lega il riuso dell'assertion a fonte/digest, atto, URL, intervallo e
  locator esatti dell'anchor, e usa i finding `SUPPORTED` presenti negli
  snapshot tariffari corrente/precedente per costruire lo scope.
- Refresh operativo con sorgente Core locale: snapshot
  `89b8a00c-2b3a-407a-98da-49bac1752d64`, data 2026-10-17,
  `comparisons_enabled=true`, `reason_codes=[]`. Il successore Q1 2027 resta
  bloccato da `incomplete_coverage`; non è stato promosso.
- Verificati `git diff --check` e parsing AST dei moduli modificati. Nessuna
  suite automatizzata eseguita in questa correzione.
- Questa modifica sorgente non è una release e non aggiorna i worker Platform;
  serve una successiva pubblicazione e adozione del Core aggiornato.


## Componenti attuali e motivazione accise — 2026-10-17

- **Scritto:** Spec 013 documenta la continuità della quota fissa annuale e le
  finestre `applied_periods`; la nuova Spec 015 definisce la dichiarazione
  `current_component_coverage`, i codici fail-closed, la semantica pubblica e la
  motivazione verificata per accise zero.
- **Implementato:** Core estende soltanto le quote annuali ordinarie marcate
  `follow_tariff`; mantiene autonome scadenze di promo; aggiunge componenti
  correnti separate per perdite e dispacciamento/capacità solo con tariffa
  esplicita; conserva periodo effettivo, significato e trattamento in
  `CostComponent`. L'output proiettato congela `current_component_coverage`.
  `monthly_resident_exemption` è emesso soltanto da regola residente verificata,
  aliquota e consumo imponibili nulli ma consumo mensile positivo.
- **Verificato:** 55 test mirati in `test_projected_service.py`,
  `test_projected_contract.py` e `test_billing_artifacts.py`; Ruff e mypy
  mirati passano. Nessuna suite completa, API HTTP Platform o artefatto Core
  aggiornato verificati.
- **Limite aperto al momento della verifica:** il passaggio dei metadati dei
  componenti Portal importati a `Bill.components` è un slice distinto assegnato
  a `core_offer_charges`; CdispD senza tariffa verificata non è un importo e
  non deve essere proiettato.
- Nessun commit, release o deployment.


### Chiusura integrazione Portal → Bill — 2026-10-17

- Il slice importer completato propaga i metadati supportati (`meaning`,
  `pricing_treatment`, `losses_included`, `included_semantics`, `validity` e
  provenance) da `PortalEconomicComponent` attraverso `ChargeRule` fino a
  `Bill.components`. Il test mirato conferma code 99 → bolletta, 31,68 EUR su
  3.600 kWh con metadati. Verificati 34/34 test mirati del slice.
- CdispD, codice 14, resta un riferimento aggregato senza importo diretto nel
  dataset e blocca la completezza del confronto; nessuna ripartizione o tariffa
  è stata inventata.
- Nessun rilascio Core.

## CdispD corrente per la stima annuale — 2026-10-18

- **Scritto:** Spec 008 addendum v0.8.3, Spec 013 e ADR 0012/0016 adottano il
  criterio ufficiale Portale v4.2: CdispD del trimestre corrente × consumo
  annuo. È corretta la precedente pretesa di avere i consuntivi di tutti i
  mesi futuri per poter stimare l'anno.
- **Implementato:** parametro `cdispd` estratto dal CSV giornaliero già
  acquisito; snapshot tipizzato con provenance/digest persistibile; parser v4;
  assunzione prospettica `portal_current_parameter_constant`, conservata nel
  risultato e nel digest con `future_values_verified=false`. Nessuna nuova
  acquisizione in preflight/compare, nessuna estensione dei dati storici,
  nessun doppio conteggio o secondo fattore perdite. Dato mancante/errato
  esclude le sole offerte dipendenti; altre offerte complete restano valide.
- **Verificato:** test economici scritti ed eseguiti in errore prima della
  correzione. Suite finale **842 passed**, branch coverage **95,05%** (gate
  95% passato); Ruff check e format, mypy `src tests` passano. Regressioni per
  entrambi i profili, 12 mesi, IVA indipendente (EUR 72 + EUR 7,20), scenari,
  hydration senza bytes raw, fonte/data/digest/unità e input non validi.
- **Fonte live:** 4.550 offerte ufficiali del 18 ottobre; parametro riga 52
  EUR 0,016776/kWh, digest
  `801bb798d551656be3e7e9db45431d81fc0bb5df147dfb4f94b722e577e639d0`.
  Stesso profilo Roma non residente e modalità 01/01: da 0 a 369 offerte
  normalizzate; otto superano il filtro annuale corrente, ma non sono verificate
  come copertura economica novembre 2026–ottobre 2027. L'audit ha trovato che
  il filtro riusa la fine della sottoscrizione come validità tariffaria e
  ancora la durata a `as_of` anziché all'attivazione simulata. Verifica Core
  HTTP acquisizione → envelope/hydration → normalizzazione offline.
- **Release e limiti:** inclusa in Core `v0.13.4` pubblicata su GitHub/PyPI;
  CI `main`/tag e Trusted Publishing passano. Non è un collaudo economico HTTP
  della Platform: il runtime Platform non è stato aggiornato. L'adozione
  richiede artefatto nuovo e refresh del catalogo, senza mutazioni in lettura
  dei vecchi snapshot. Il gate di copertura annuale resta aperto e nessun
  numero di offerte effettivamente confrontabili è verificato.


### Rettifica conteggio annuale — 2026-10-18

Il numero 8 del collaudo CdispD era il solo esito del filtro temporale Core,
non la prova di otto sole offerte annuali reali. L'audit sullo stesso snapshot
ha trovato 289 offerte limitate dalla fine sottoscrizione nonostante durata
letta >=12 mesi, 24 con durata 12 mesi calcolata da `as_of` invece che dal
1° novembre, 47 senza durata utilizzabile nel campo letto, una con durata di
un mese e otto che passano. Importer e normalizer confondono validità di
sottoscrizione e validità tariffa; la durata generale del contratto va inoltre
verificata separatamente dalle durate delle componenti economiche. Nessun
nuovo numero di offerte realmente confrontabili è ancora verificato. La
correzione CdispD resta verificata, ma questo ulteriore bug temporale è aperto.
Solo documentazione aggiornata; nessuna modifica del calcolo in questo audit.


### Prestazioni confronto proiettato — 2026-10-25

- Spec 019/020 implementate: riuso della serializzazione/provenance nello
  scope della compare() e delle sole componenti regolatorie lineari con
  dipendenze identiche. Preflight, controlli, scenari, IVA e soglie restano attivi.
- Gate finale: 939 test, coverage con rami 95,12%, Ruff check/format, mypy e
  diff check passano. Regole variate, consumo/potenza/residenza, misure,
  periodo, rounding e provenance dei parametri confrontati con motore uncached.
- Replay storico Platform 950 offerte: risultati pubblici e due digest identici,
  951 bollette coerenti; tempo iniziale 169,943 s e prime misure della
  configurazione finale 57,121 / 60,189 s. Non è una garanzia per ogni carico.
- API/worker locali adottano le sorgenti in sola lettura; metadata wheel
  ancora 0.13.6. Nessun commit/push/release/deployment. Rapporto e prove in
  Platform docs/comparison-performance-2026-10-25/verification.md.

Conferma finale nel worker senza suite parallele: 57,148 s; mediana
57,148 s su tre prove finali (57,121 / 60,189 / 57,148), -66,37%.


## Revisione amministrativa degli atti — 2026-11-21, sorgenti locali

- Spec 023 e ADR 0017 D33: richieste e decisioni generiche per i finding
  discovery non supportati. Il record ufficiale completo, i bytes acquisiti,
  l'anchor e il periodo identificano la versione; timestamp diversi non
  generano nuove richieste, nuove versioni riaprono la revisione.
- Conferma amministrativa di non incidenza, aggiornamento economico richiesto,
  rifiuto e revoca. Senza bytes non si approva. Coverage v3/report v4 conservano
  evidenze verificabili nei preflight normativo e proiettato; i gate indipendenti
  restano chiusi e i successori non sono promossi da queste decisioni.
- Test-first: 1.048 test passati, coverage con rami 95,08%, Ruff/format, mypy
  e diff check passano. Test sintetico refresh→richiesta→decisione→preflight
  corrente pronto→nuovi bytes bloccati; storico anchor invariato.
- Platform integra la coda esistente e ha superato 410 test backend / 90,20%,
  50 Vitest e controlli browser desktop/mobile. Nessuna decisione su fonti live.
- Lavoro non pubblicato: versione/wheel accettata rimane 0.13.11. Nessun
  commit/push/release PyPI o deployment Azure. Serve una release e la successiva
  adozione Platform per usare la capability in produzione.


## Preparazione release 0.13.12 — 2026-11-21

Commit, push e nuova release autorizzati dall’utente. Versione package/lock/default
workflow e changelog aggiornati; branch allineato alle sole modifiche remote
del lockfile. Gate, CI e pubblicazione da confermare sui rispettivi esiti.

Gate release locali conclusi: 1.048 test / 95,08%, statici, lock, due golden
privati, build e smoke wheel isolato passati. Pubblicazione remota da verificare.
