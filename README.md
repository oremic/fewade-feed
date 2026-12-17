# fewade — canale aggiornamenti e firmware

fewade è un firmware leggero per decoder satellitari/terrestri con Linux:
interfaccia **dm-ui** (telecomando e pagina web) sopra **Tvheadend** e **OSCam**,
con IPTV, guida a griglia, registrazioni e disco condiviso in rete.

Qui ci sono solo i pacchetti compilati e le immagini da installare.
Si usa a proprio rischio: tenere sempre un backup del firmware originale.

## Firmware (Releases)

Le immagini complete sono nella pagina **Releases** di questo repository.

| Decoder | File | Come si installa |
|---|---|---|
| Dreambox DM820 | `fewade-dm820-<data>.zip` | Rescue Loader: box spento, tieni premuto il tasto sul frontale e accendi; apri `http://<ip-del-box>/` e carica `dm820/rootfs.tar.bz2` dallo zip |
| Zgemma Star H2 (sh1) | `fewade-sh1-<data>_usb.zip` | Scompatta lo zip in una pennetta FAT32; box spento, pennetta davanti, accendi; quando il display mostra **USB** premi Power sul frontale (**Flash**) |
| Dreambox DM800se | — | Sperimentale, non ancora pubblicato |

Dopo l'installazione: pagina web su `http://<ip-del-box>/`, utente `root` senza
password (impostala subito da «Disco condiviso e password»). La rete parte in DHCP.

## Aggiornamenti OTA

Le immagini sono già collegate al canale. Su un box installato prima basta:

```
echo "src/gz fewade https://raw.githubusercontent.com/oremic/fewade-feed/main/dm820" > /etc/opkg/dmhybrid-feed.conf
```

(sostituisci `dm820` con `sh1` o `dm800se`), poi Menu › Aggiornamenti oppure
`opkg update && opkg upgrade`.

Cartelle: `dm820/`, `sh1/`, `dm800se/` — pacchetti `.ipk` e indice opkg (`Packages.gz`).

## Lista di prova: canali italiani in chiaro

Lista m3u con i canali italiani gratuiti (numerazione LCN), da mettere nelle app fewade
(Apple TV, Samsung, LG, Fire TV) in Impostazioni → Link, oppure dal telefono con il QR.
Premi il pulsante di copia a destra del link:

```
https://raw.githubusercontent.com/oremic/fewade-feed/main/tizen/canali-italia.m3u
```

## App per Fire TV

`fire/fewade-iptv.apk`: app IPTV per Fire TV Stick (Live/Film/Serie dal decoder di casa, canali italiani in chiaro nei Preferiti).
Si installa la prima volta con Downloader; poi l'app controlla `fire/versione.json` all'avvio e propone da sola gli aggiornamenti.

## App per TV Samsung (Tizen)

`tizen/fewade-iptv.wgt`: app IPTV per TV Samsung (canali Italia LCN con guida, Live/Film/Serie dalla tua lista, ricerca, riprendi).
Si installa una volta in modalità sviluppatore; poi si aggiorna da sola controllando `tizen/versione.json` all'avvio.
**Installazione facile da PC o Mac con un pulsante:** [installatore/README.md](installatore/README.md).
Guida completa (installazione e uso di ogni sezione): [tizen/README.md](tizen/README.md).

## App per TV LG (webOS)

`webos/fewade-iptv.ipk`: la stessa app della TV Samsung per TV LG con webOS. **Non ancora provata su una TV LG vera.**
Si installa una volta in modalità sviluppatore (con il programma gratuito webOS Dev Manager, senza comandi); poi si aggiorna da sola controllando `webos/versione.json` all'avvio.
Guida (installazione e differenze rispetto a Samsung): [webos/README.md](webos/README.md).
