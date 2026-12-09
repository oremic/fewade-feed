# fewade IPTV per TV LG (webOS)

> ⚠️ **Non ancora provata su una TV LG vera.** È la stessa app della TV Samsung, adattata a webOS
> e provata solo nel browser del computer. Se la installi, facci sapere cosa funziona e cosa no.

App per TV LG con webOS: canali italiani in chiaro con numerazione LCN e guida TV, più la **tua** lista IPTV
(Xtream o m3u) divisa in Live, Film e Serie, e i canali dei decoder fewade di casa.

La lista personale resta solo sulla TV: non passa da questo repository né da altri server.
Qui ci sono solo l'app da installare e i file compressi degli aggiornamenti automatici: il sorgente non è pubblico.

## Installazione (una volta sola)

L'app non è nello store LG. Ci sono due modi:

| | **A. Root + Homebrew Channel** | **B. Modalità sviluppatore LG** |
|---|---|---|
| Cosa serve | una pennetta USB | un computer e un account LG gratuito |
| Funziona su | solo alcune TV/firmware (si controlla prima) | tutte le TV LG webOS |
| Scadenza | **nessuna** | 50 ore, da allungare |
| Aggiornamenti dell'app | da soli, e anche dalla TV col telecomando | da soli |
| Ufficiale | **no** | sì (strumento LG per sviluppatori) |

Se la tua TV si può sbloccare conviene **A**; altrimenti **B**.

## Metodo A: root con pennetta USB e Homebrew Channel

> ⚠️ **Non è un metodo ufficiale LG.** Usa una falla del sistema della TV per sbloccarla («root») e installare
> **Homebrew Channel**, un negozio di app libero. Lo fai a tuo rischio: LG può non riconoscere la garanzia
> per problemi legati allo sblocco. Di solito la TV funziona come prima e un ripristino di fabbrica
> o un aggiornamento LG tolgono lo sblocco.

### A1. Controlla se la tua TV si può sbloccare

1. Sulla TV: **Impostazioni › Tutte le impostazioni › Generali › Informazioni su questa TV**:
   annota **modello** e **versione del software** (firmware).
2. Sul computer o sul telefono apri [CanI.RootMy.TV](https://cani.rootmy.tv/), scrivi il firmware
   e guarda quale metodo indica:
   - **DejaVuln** → segui A2 (pennetta USB, niente computer);
   - **faultmanager** → serve prima la modalità sviluppatore (metodo B) e qualche comando via SSH:
     istruzioni su [faultmanager-autoroot](https://github.com/throwaway96/faultmanager-autoroot);
   - nessuno → la tua TV non si può sbloccare: usa il metodo B.
3. **Non aggiornare il software della TV** prima di sbloccarla: gli aggiornamenti LG chiudono la falla.

### A2. Sblocca con la pennetta (DejaVuln)

1. Scarica `dejavuln-autoroot-….zip` (non i file «Source code») dalla
   [pagina dei download](https://github.com/throwaway96/dejavuln-autoroot/releases/latest).
2. Usa una pennetta USB **FAT32 o NTFS con una sola partizione** e scompatta lo zip
   **direttamente nella pennetta** (il file `autoroot.sh` deve stare subito dentro, non in una cartella in più).
3. Se sulla TV c'è l'app **Developer Mode**, **disinstallala** (non va mai tenuta su una TV sbloccata).
4. Inserisci la pennetta nella TV (dev'essere l'unica collegata).
5. Apri l'app **Musica** (o *Lettore multimediale*), entra nella pennetta e apri l'unica cartella strana che vedi.
6. Prova a riprodurre il file **.mp3** che c'è dentro: è normale che la TV dica che non può riprodurlo.
7. Aspetta i messaggi in basso: quando dicono che lo sblocco è completo (*Rooting complete*), togli la pennetta.
8. Compare l'app **Homebrew Channel**. Se non la vedi, riavvia la TV
   (e in **Generali** spegni **Accensione rapida+ / Quick Start+**).

Se qualcosa non va, i dettagli e la risoluzione dei problemi sono nella pagina di
[dejavuln-autoroot](https://github.com/throwaway96/dejavuln-autoroot) (in inglese).

### A3. Aggiungi l'elenco fewade a Homebrew Channel

Così fewade IPTV si installa e si aggiorna dalla TV col telecomando.

1. Apri **Homebrew Channel** sulla TV.
2. Vai in **Settings** (impostazioni, l'icona dell'ingranaggio).
3. Scorri fino a **Repositories** e scegli **Add repository**.
4. Scrivi questo indirizzo e conferma:
   ```
   https://raw.githubusercontent.com/oremic/fewade-feed/main/webos/apps.json
   ```
5. Torna all'elenco delle app: compare **fewade IPTV**. Aprila e premi **Install**.

Quando esce una versione nuova, Homebrew Channel la mostra con **Update**. (L'app comunque si aggiorna
anche da sola all'avvio, come nel metodo B.)

## Metodo B: modalità sviluppatore LG (tutte le TV)

Si installa da un computer nella stessa rete della TV, con un programma gratuito già pronto,
**webOS Dev Manager**. Non servono comandi.

Serve:
- una TV LG con webOS (Smart TV LG dal 2014 in poi);
- un PC Windows 10/11 o un Mac, **collegato alla stessa rete di casa** della TV;
- un **account LG Developer** gratuito (serve solo per attivare la modalità sviluppatore).

### B1. Crea l'account LG Developer (dal computer)

1. Vai su [webostv.developer.lge.com](https://webostv.developer.lge.com) e scegli **Sign In › Create Account**.
2. Completa la registrazione e conferma l'email.

### B2. Attiva la modalità sviluppatore (sulla TV)

1. Sulla TV apri **LG Content Store** (o *Apps*), cerca **Developer Mode** e installala.
2. Apri **Developer Mode** e accedi con l'account appena creato.
3. Metti **Dev Mode Status** su **ON**: la TV si riavvia da sola.
4. Riapri **Developer Mode** e metti **Key Server** su **ON**.
5. Lascia l'app aperta: in alto ci sono l'**IP della TV** e la **Passphrase** (6 lettere/numeri), servono al punto 4.

La modalità sviluppatore dura **50 ore** (lo dice *Remain Session*). Si allunga dall'app Developer Mode
con **EXTEND**; webOS Dev Manager la può allungare da solo quando è collegato alla TV.
Se scade, l'app fewade sparisce dalla TV e va reinstallata.

### B3. Scarica l'app e il programma (sul computer)

| Cosa | File |
|---|---|
| App fewade per LG | [fewade-iptv.ipk](https://github.com/oremic/fewade-feed/raw/main/webos/fewade-iptv.ipk) |
| webOS Dev Manager per **Windows** | `webOS.Dev.Manager_…_x64_en-US.msi` dalla [pagina dei download](https://github.com/webosbrew/dev-manager-desktop/releases/latest) |
| webOS Dev Manager per **Mac** | `webOS.Dev.Manager_…_universal.dmg` dalla [stessa pagina](https://github.com/webosbrew/dev-manager-desktop/releases/latest) |

Installa webOS Dev Manager come un programma normale. Se Windows mostra **«Windows ha protetto il PC»**:
**Ulteriori informazioni › Esegui comunque**. Se il Mac dice che non può verificare lo sviluppatore:
**Impostazioni di Sistema › Privacy e sicurezza › Apri comunque**.

### B4. Collega la TV e installa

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

Sulle TV con **Homebrew Channel** (TV sbloccate) conviene invece il metodo A, senza scadenza.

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
