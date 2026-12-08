# Installare fewade IPTV sulla TV Samsung da PC o Mac

Un programma con un solo pulsante: trova la TV in casa, scarica l'app e la installa.
Non servono Tizen Studio, Docker o comandi. Si fa **una volta sola**: dopo, l'app si aggiorna da sola.

Serve:
- una TV Samsung Smart TV con Tizen (dal 2017 in poi);
- un PC Windows 10/11 o un Mac (macOS 11 o più recente) **collegato alla stessa rete di casa** della TV.

> Provato da Mac su una TV Samsung del 2017 (installazione in circa 5 secondi); su Windows non ancora provato.
> Se qualcosa non va, la pagina mostra cosa ha risposto la TV.

---

## 1. Scarica il programma

| Computer | File |
|---|---|
| **Windows** | [fewade-installatore-windows.exe](https://github.com/oremic/fewade-feed/releases/download/installatore/fewade-installatore-windows.exe) |
| **Mac** | [fewade-installatore-mac.zip](https://github.com/oremic/fewade-feed/releases/download/installatore/fewade-installatore-mac.zip) |

## 2. Aprilo

Il programma non è firmato da Microsoft o Apple, quindi la prima volta il sistema chiede conferma.

### Su Windows
1. Fai doppio clic su `fewade-installatore-windows.exe`.
2. Se compare la finestra blu **«Windows ha protetto il PC»**: clicca **Ulteriori informazioni**, poi **Esegui comunque**.
3. Se Windows chiede il permesso per la rete, scegli **Consenti** (reti private).
4. Si apre da sola una pagina nel browser: è l'installatore.

### Su Mac
1. Fai doppio clic su `fewade-installatore-mac.zip`: compare **Installa fewade**.
2. Fai doppio clic su **Installa fewade**.
3. Se il Mac dice che **non può verificare lo sviluppatore** (o che l'app «non può essere aperta»): premi **Fine/OK**,
   poi apri **Impostazioni di Sistema › Privacy e sicurezza**, scorri in basso e clicca **Apri comunque** accanto a «Installa fewade»,
   conferma con la password del Mac.
   (Su macOS più vecchi basta: clic destro su **Installa fewade** › **Apri** › **Apri**.)
4. Si apre da sola una pagina nel browser: è l'installatore.

Il programma non installa niente sul computer: quando chiudi la pagina si chiude da solo entro un minuto.

## 3. Prepara la TV (una volta sola)

La pagina cerca subito le TV Samsung di casa e in alto mostra **l'IP di questo computer** da scrivere sulla TV:

![Pagina dell'installatore: TV trovata, modalità sviluppatore da attivare](img/installatore-preparare.png)

Sulla TV, col telecomando:
1. Apri **App** (o **APPS**).
2. Digita **1 2 3 4 5**. Sullo Smart Remote senza numeri premi il tasto **123** per il tastierino a schermo.
3. Nella finestra **Modalità sviluppatore** metti **Attivato** e scrivi come IP quello mostrato dalla pagina (nell'esempio `192.168.1.10`). Premi **OK**.
4. **Stacca la spina della TV** per 10 secondi e riaccendila (con il solo telecomando l'impostazione non viene presa).

Poi nella pagina premi **Cerca di nuovo**: accanto alla TV deve comparire **✔ Pronta per l'installazione**.

![Pagina dell'installatore: TV pronta](img/installatore-pronta.png)

Se la TV non compare: controlla che sia accesa e sulla stessa rete, oppure scrivi il suo IP nel riquadro
«IP della TV» e premi **Controlla** (lo trovi sulla TV in Impostazioni › Generali › Rete › Stato rete › Impostazioni IP).

## 4. Installa

Premi **Installa** accanto alla TV. Il programma:
1. scarica l'ultima versione di fewade IPTV da questo sito;
2. la manda alla TV e la installa (meno di un minuto);
3. apre l'app sulla TV.

Quando la pagina scrive **✔ Fatto!** puoi chiuderla.

Per avere l'app nella barra in basso della TV: **App** › tieni premuto **OK** su *fewade IPTV* › **Aggiungi alla Home**.

## Problemi frequenti

| Messaggio | Cosa fare |
|---|---|
| «Modalità sviluppatore spenta» | Rifai il punto 3. |
| «…attiva ma con un altro IP» | Sulla TV scrivi l'IP che mostra la pagina e stacca di nuovo la spina. Succede se il computer ha cambiato indirizzo. |
| «La TV non accetta il collegamento» | La TV non è stata riavviata dalla spina dopo aver scritto l'IP, oppure l'IP è diverso. |
| «Download non riuscito» | Il computer non è collegato a internet. |
| Nessuna TV trovata | TV spenta o su un'altra rete (es. rete ospiti del Wi-Fi). Prova a scrivere l'IP a mano. |

## Dopo

- Gli **aggiornamenti** arrivano da soli all'avvio dell'app: non serve rifare niente.
- La modalità sviluppatore può restare attiva: non dà fastidio e serve solo se un giorno bisogna reinstallare.
- Come si usa l'app: [guida dell'app](../tizen/README.md).
