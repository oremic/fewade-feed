# fewade IPTV per TV Samsung (Tizen)

App per TV Samsung Smart TV con Tizen (dal 2017 in poi; provata su UE65MU7000, Tizen 3):
canali italiani in chiaro con numerazione LCN e guida TV, più la **tua** lista IPTV
(Xtream o m3u) divisa in Live, Film e Serie.

La lista personale resta solo sulla TV: non passa da questo repository né da altri server.
Qui ci sono solo l'app da installare e i file compressi degli aggiornamenti automatici: il sorgente non è pubblico.

## Installazione (una volta sola)

L'app non è nello store Samsung: si installa in **modalità sviluppatore** da un computer
nella stessa rete della TV.

**Il modo facile (PC Windows o Mac, nessun comando):** usa l'installatore con un pulsante →
[guida passo passo con le schermate](../installatore/README.md).

**Per esperti (Docker o Tizen Studio):**

1. **Modalità sviluppatore sulla TV**
   - Apri **APPS** e digita `1 2 3 4 5` col telecomando (sullo Smart Remote: tasto **123** → tastierino a schermo).
   - Metti **Developer mode** su **On** e scrivi l'**IP del computer** da cui installerai.
   - Spegni e riaccendi la TV (meglio staccando la spina per 30 secondi).
2. **Scarica l'app** sul computer:
   ```
   curl -LO https://raw.githubusercontent.com/oremic/fewade-feed/main/tizen/fewade-iptv.wgt
   ```
3. **Installa** (serve Docker; sostituisci `IP_TV` con l'indirizzo della TV, lo trovi in
   Impostazioni › Generali › Rete › Stato rete):
   ```
   docker run --rm -v "$PWD":/app vitalets/tizen-webos-sdk sh -c \
     "sdb connect IP_TV && tizen install -n fewade-iptv.wgt -s IP_TV:26101 -- /app && tizen run -p FewadeIPTV.iptv -s IP_TV:26101"
   ```
   Con Tizen Studio installato al posto di Docker bastano gli stessi comandi `sdb connect` e `tizen install`.
4. Per averla nella barra in basso: **APPS** › tieni premuto **OK** su *fewade IPTV* › **Aggiungi alla Home**.

Consiglio: dal router assegna alla TV un **indirizzo fisso** (prenotazione DHCP), così il comando di installazione resta sempre lo stesso.

### Aggiornamenti

Non serve reinstallare: a ogni avvio l'app controlla `tizen/versione.json` in questo repository e,
se c'è una versione nuova, scarica da sola i file e si ricarica (se stai guardando qualcosa,
la usa alla prossima apertura). Controllo a mano: Impostazioni › Aggiornamento app › *Cerca aggiornamenti*.
Icona e nome dell'app cambiano solo reinstallando il `.wgt`.

## Prima configurazione: la tua lista

Impostazioni › **Lista IPTV (link o Xtream)** oppure › **Impostazioni avanzate**. Tre modi:

- **Dal telefono (codice QR)**: inquadra il QR, incolla il link della lista e premi *Invia alla TV*.
  Il link arriva cifrato (la chiave è solo nel QR) e compare nel campo: **premi Salva** per usarlo, altrimenti non cambia nulla.
- **Da un apparecchio fewade di casa** (decoder DM820, DM800se, Zgemma Star H2 o qualsiasi box con fewade): Impostazioni avanzate › *Prendi lista dal decoder* (IP vuoto = prova tutti gli apparecchi della rete e usa il primo con una lista). Sotto vedi da chi è stata presa e quali apparecchi fewade ci sono in casa. La lista si inserisce una volta sola dalla pagina web del decoder.
  *All'avvio dal decoder: SÌ/NO* decide se, senza lista salvata, l'app la prende da sola a ogni avvio.
- **A mano**: link m3u o `get.php?username=…` (diventa Xtream da solo), oppure server, utente e password Xtream, poi **Salva**.

**Togli lista** cancella lista e decoder e spegne il caricamento automatico.
Per Xtream, sotto «Lista salvata» compare la **scadenza** dell'abbonamento.

## Come si usa

In alto le schede: **Italia LCN · Live · Film · Serie · TV decoder · Cerca · Impostazioni** (sinistra/destra per cambiare, giù per entrare).
Ogni scheda ha i **gruppi** a sinistra; OK su un gruppo e l'elenco prende il posto dei gruppi; **INDIETRO** torna ai gruppi.
In elenchi e gruppi **CH+ / CH−** vanno alla pagina precedente/successiva.

### Italia LCN e Live
- Gruppi: *Tutti i canali*, *Canali principali (LCN)*, *Altri canali italiani*; in **Live** il primo gruppo è sempre *Canali italiani (LCN)*, seguito dai gruppi della tua lista.
- A destra la **guida TV** del canale selezionato.
- **Primo OK** su un canale: anteprima piccola sopra la guida (puoi continuare a scorrere). **Secondo OK** sullo stesso canale: tutto schermo. INDIETRO chiude l'anteprima.
- I **numeri** del telecomando portano al canale LCN (es. `5` = Canale 5).

### Durante la visione di un canale
- **CH+/CH−** o **su/giù**: canale precedente/successivo.
- **OK** o **sinistra/destra**: elenco canali sopra il video con il programma in onda.
  Nell'elenco CH+/CH− cambiano pagina; **primo OK** = anteprima piccola accanto all'elenco, **secondo OK** = tutto schermo.
- **INDIETRO**: torna alla lista.

### Preferiti, ordine e liste (come sul decoder e sulla Fire TV)
- **OK tenuto premuto** su un canale, film o serie: aggiunge o toglie dai **★ Preferiti** (gruppo in cima a Live, Film e Serie, stella accanto al titolo).
  Se la lista viene da un decoder fewade i preferiti si salvano **sul decoder**: sono gli stessi sulla Fire TV, sul decoder e sulle altre TV.
- **Tasto blu**: ordine dell'elenco (*ordine della lista*, *A-Z*, *ultimi inseriti*). **Tasto verde**: Cerca.
- Le categorie **escluse dalla pagina web del decoder** non compaiono; nemmeno quelle per adulti e le righe separatrici.
- Se sul decoder ci sono più liste: Impostazioni avanzate › *Lista del decoder* (OK passa alla successiva).

### TV decoder
- I canali **digitale terrestre e satellite** dei decoder fewade di casa (uno o più), con guida e anteprima come in Live.
- I decoder si trovano da soli quando prendi la lista (Impostazioni avanzate).

### Pausa sulla diretta (timeshift), canali della scheda TV decoder
- Durante un canale del decoder premi **⏯** (o il tasto **giallo**): l'immagine si ferma e il decoder registra il canale sul suo disco.
- **⏯ / OK** riprende da dove avevi fermato. Poi: **OK** pausa, **sinistra/destra** indietro/avanti (più premi, più salta),
  la barra dice quanto sei indietro rispetto alla diretta. **Avanti fino in fondo** = torni in diretta.
- **INDIETRO**, **CH+/CH−** o un altro canale chiudono il timeshift: la registrazione si cancella da sola
  (anche se la TV si spegne: dopo 2 minuti la toglie il decoder). Serve il decoder aggiornato (dm-ui r10 o successivo) con il disco.

### Film
- **Tasto rosso o giallo**: vista a **elenco** o a **card** con la copertina (anche da Impostazioni › Vista di Film e Serie).
- Vista a **card**: il primo **OK** apre la **scheda del film** (copertina, anno, durata, genere, voto, regia, cast e trama) con **Guarda** (o *Riprendi da … / Dall'inizio*) e **Chiudi**.
  Nella scheda **sinistra/destra** passano al film precedente/successivo, **su/giù** scelgono il pulsante.
- Vista a **elenco**: OK parte subito; se il film era lasciato a metà: *Riprendi da …* oppure *Dall'inizio*.

### Serie
- A destra della lista, per la serie selezionata:
  - **Stagione ▾** e **Episodio ▾**: sinistra/destra cambiano, OK apre l'elenco a tendina;
  - **Riprendi da … / Ricomincia** (oppure *Guarda* se non l'hai mai visto);
  - trama, durata e data dell'episodio.
- Vista a **card**: sinistra/destra scorrono tutte le serie in fila (a fine riga si passa alla riga dopo), **OK** apre stagioni ed episodi.
- Entrando in una serie il cursore è già sull'**ultimo episodio visto**; negli elenchi gli episodi a metà mostrano *riprende da …*.

### Durante film ed episodi
- **OK**: pausa / riprendi. In basso la barra con titolo, avanzamento e *tempo / durata*.
- **Sinistra/destra**: indietro/avanti; più premi di seguito, più salta (10 s, 20 s, 30 s, 1 min, 2 min, 5 min).
- **Giù**: riga **Lingua / Sottotitoli** (sinistra/destra per scegliere, OK per cambiare, INDIETRO chiude).
- **Riprendi** riparte un paio di fotogrammi chiave prima del punto lasciato.
- **Ultimi 20 secondi di un episodio**: in basso a destra *Prossimo: S… E…* con **Guarda il successivo** (OK). Se non fai niente, alla fine torni al menu della serie con il successivo già selezionato; INDIETRO chiude il riquadro.

### Cerca
- Giù e OK per scrivere con la tastiera della TV: cerca tra canali Italia, Live, Film e Serie (maiuscole e accenti non contano, anche più parole).
- Ogni risultato dice dove si trova (es. *Film › Commedia*); **OK** ti porta lì: scheda, gruppo e voce già selezionati.

### Impostazioni
Sezioni a sinistra: **Lista IPTV (link o Xtream)**, **Impostazioni avanzate**, **Vista di Film e Serie**, **Aggiornamento app**.
**OK tenuto premuto un secondo** apre le Impostazioni da qualsiasi punto.

### Uscire
INDIETRO fino alle schede in alto, poi ancora INDIETRO: compare *Uscire da fewade IPTV?* con **Esci / Annulla**.

## Tasti in breve

| Tasto | Cosa fa |
|---|---|
| Frecce / OK | muoversi / scegliere |
| INDIETRO | livello precedente, chiude anteprime ed elenchi |
| OK tenuto 1 s | su un titolo: ★ preferiti; altrove: Impostazioni |
| CH+ / CH− | pagina precedente/successiva; in visione: canale precedente/successivo |
| Numeri | canale LCN |
| Rosso / Giallo | Film e Serie: elenco ↔ card |
| Blu | ordine dell'elenco |
| Verde | Cerca |
| Giù (in visione film) | lingua e sottotitoli |
