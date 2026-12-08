# fewade IPTV per TV LG (webOS)

> ⚠️ **Non ancora provata su una TV LG vera.** È la stessa app della TV Samsung, adattata a webOS
> e provata solo nel browser del computer. Se la installi, facci sapere cosa funziona e cosa no.

App per TV LG con webOS: canali italiani in chiaro con numerazione LCN e guida TV, più la **tua** lista IPTV
(Xtream o m3u) divisa in Live, Film e Serie, e i canali dei decoder fewade di casa.

La lista personale resta solo sulla TV: non passa da questo repository né da altri server.
Qui ci sono solo l'app da installare e i file compressi degli aggiornamenti automatici: il sorgente non è pubblico.

## Installazione (una volta sola)

L'app non è nello store LG: si installa in **modalità sviluppatore** da un computer nella stessa rete della TV,
con un programma gratuito già pronto, **webOS Dev Manager**. Non servono comandi.

Serve:
- una TV LG con webOS (Smart TV LG dal 2014 in poi);
- un PC Windows 10/11 o un Mac, **collegato alla stessa rete di casa** della TV;
- un **account LG Developer** gratuito (serve solo per attivare la modalità sviluppatore).

### 1. Crea l'account LG Developer (dal computer)

1. Vai su [webostv.developer.lge.com](https://webostv.developer.lge.com) e scegli **Sign In › Create Account**.
2. Completa la registrazione e conferma l'email.

### 2. Attiva la modalità sviluppatore (sulla TV)

1. Sulla TV apri **LG Content Store** (o *Apps*), cerca **Developer Mode** e installala.
2. Apri **Developer Mode** e accedi con l'account appena creato.
3. Metti **Dev Mode Status** su **ON**: la TV si riavvia da sola.
4. Riapri **Developer Mode** e metti **Key Server** su **ON**.
5. Lascia l'app aperta: in alto ci sono l'**IP della TV** e la **Passphrase** (6 lettere/numeri), servono al punto 4.

La modalità sviluppatore dura **50 ore** (lo dice *Remain Session*). Si allunga dall'app Developer Mode
con **EXTEND**; webOS Dev Manager la può allungare da solo quando è collegato alla TV.
Se scade, l'app fewade sparisce dalla TV e va reinstallata.

### 3. Scarica l'app e il programma (sul computer)

| Cosa | File |
|---|---|
| App fewade per LG | [fewade-iptv.ipk](https://github.com/oremic/fewade-feed/raw/main/webos/fewade-iptv.ipk) |
| webOS Dev Manager per **Windows** | `webOS.Dev.Manager_…_x64_en-US.msi` dalla [pagina dei download](https://github.com/webosbrew/dev-manager-desktop/releases/latest) |
| webOS Dev Manager per **Mac** | `webOS.Dev.Manager_…_universal.dmg` dalla [stessa pagina](https://github.com/webosbrew/dev-manager-desktop/releases/latest) |

Installa webOS Dev Manager come un programma normale. Se Windows mostra **«Windows ha protetto il PC»**:
**Ulteriori informazioni › Esegui comunque**. Se il Mac dice che non può verificare lo sviluppatore:
**Impostazioni di Sistema › Privacy e sicurezza › Apri comunque**.

### 4. Collega la TV e installa

1. Apri **webOS Dev Manager** e scegli **Add Device** (aggiungi dispositivo).
2. Scrivi:
   - **Name**: un nome a piacere, es. `TV salotto`;
   - **IP address**: l'IP mostrato dall'app Developer Mode;
   - **Developer Mode** come tipo di collegamento (porta 9922, utente `prisoner`: di solito già scritti);
   - **Passphrase**: quella mostrata dall'app Developer Mode.
3. Conferma: la TV compare nell'elenco.
4. Vai nella sezione **Apps** e premi **Install** (oppure trascina il file nella finestra), scegli `fewade-iptv.ipk`.
5. Dopo pochi secondi *fewade IPTV* compare tra le app della TV.

Per averla nella barra in basso: apri l'elenco app della TV e sposta *fewade IPTV* dove vuoi (tieni premuto OK › **Modifica**/**Sposta**).

Consiglio: dal router assegna alla TV un **indirizzo fisso** (prenotazione DHCP), così non devi cambiarlo in Dev Manager.

**Per esperti, con l'SDK LG (ares-cli):**
```
ares-setup-device -a tv -i "{'host':'IP_TV','port':'9922','username':'prisoner'}"
ares-novacom --getkey -d tv          # chiede la Passphrase
ares-install -d tv fewade-iptv.ipk
ares-launch -d tv it.fewade.iptv
```

Sulle TV con **Homebrew Channel** (TV sbloccate) si può installare il file `.ipk` anche da lì, senza scadenza.

### Problemi frequenti

| Problema | Cosa fare |
|---|---|
| Dev Manager non si collega | Key Server spento, Passphrase sbagliata o IP cambiato: riapri Developer Mode sulla TV e ricontrolla. |
| La TV non compare | TV e computer su reti diverse (es. rete ospiti del Wi-Fi). |
| L'app è sparita dalla TV | La modalità sviluppatore è scaduta: allungala (EXTEND) e reinstalla il `.ipk`. |

### Aggiornamenti

Non serve reinstallare: a ogni avvio l'app controlla `webos/versione.json` in questo repository e,
se c'è una versione nuova, scarica da sola i file e si ricarica (se stai guardando qualcosa,
la usa alla prossima apertura). Controllo a mano: Impostazioni › Aggiornamento app › *Cerca aggiornamenti*.

## Prima configurazione: la tua lista

Impostazioni › **Lista IPTV (link o Xtream)** oppure › **Impostazioni avanzate**. Tre modi:

- **Dal telefono (codice QR)**: inquadra il QR, incolla il link della lista e premi *Invia alla TV*; poi **Salva** sulla TV.
- **Da un apparecchio fewade di casa** (decoder DM820, DM800se, Zgemma Star H2 o qualsiasi box con fewade):
  Impostazioni avanzate › *Prendi lista dal decoder* (IP vuoto = cerca da solo nella rete di casa).
- **A mano**: link m3u o `get.php?username=…`, oppure server, utente e password Xtream, poi **Salva**.

**Togli lista** cancella lista e decoder.

## Come si usa

È uguale all'app Samsung: schede **Italia LCN · Live · Film · Serie · TV decoder · Cerca · Impostazioni**,
guida TV, anteprima, preferiti, vista a card per Film e Serie, riprendi, timeshift sui canali del decoder.
La spiegazione di ogni sezione è nella [guida dell'app Samsung](../tizen/README.md).

Differenze sulla TV LG:
- **Lingua e sottotitoli** di film ed episodi non si possono ancora scegliere.
- L'app si usa con le **frecce** e **OK**: il puntatore del Magic Remote non fa niente.
- Sul **Magic Remote** senza tasti colorati e senza ⏯, i tasti colorati si trovano di solito nel tastierino a schermo (tasto **123** o **…**).

## Tasti in breve

| Tasto | Cosa fa |
|---|---|
| Frecce / OK | muoversi / scegliere |
| INDIETRO (↶) | livello precedente; dalle schede in alto: *Uscire da fewade IPTV?* |
| OK tenuto 1 s | su un titolo: ★ preferiti; altrove: Impostazioni |
| CH+ / CH− (P+ / P−) | pagina precedente/successiva; in visione: canale precedente/successivo |
| Numeri | canale LCN |
| Rosso / Giallo | Film e Serie: elenco ↔ card |
| Blu | ordine dell'elenco |
| Verde | Cerca |
| ⏯ o Giallo (canale del decoder) | pausa sulla diretta (timeshift) |
