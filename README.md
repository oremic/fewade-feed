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
| Dreambox DM820 | `dmhybrid-GCC-16.2-dm820_flash.zip` | Rescue Loader: box spento, tieni premuto il tasto sul frontale e accendi; apri `http://<ip-del-box>/` e carica `dm820/rootfs.tar.bz2` dallo zip |
| Zgemma Star H2 (sh1) | `fewade-sh1_usb.zip` | Scompatta lo zip in una pennetta FAT32; box spento, pennetta davanti, accendi; quando il display mostra **USB** premi Power sul frontale (**Flash**) |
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
