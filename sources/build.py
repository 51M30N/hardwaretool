"""Fabrique ../index.html. Pour mettre à jour une version ou un lien : modifier MACHINES puis python3 build.py"""
import base64, io, re
from pathlib import Path
from PIL import Image
doc = lambda i: f"https://docs.google.com/document/d/{i}/edit"
dos = lambda i: f"https://drive.google.com/drive/folders/{i}"
BF, FU = "1V7UcG4fO5JKfW5OckyokcB4fdcZknoMb6PfB5cKdY9Q", "1hGr_jZmhP6lXwGEv5cpzuof2zNu1Azi4g1BFMoQc71A"
# nom, description, notices [(titre, id)], dossier firmware, version
MACHINES = [
 ("Contrôleurs", [
  ("BOITACLIK", "contrôleur OSC paramétrable (2 encodeurs, 3 boutons, batterie)", [("Notice", BF)], "1rtDrB-rfXUey0-kK_a1oy997pKMjmwok", "5b05"),
  ("FS8", "8 encodeurs 8 boutons et 8 touches, WiFi ou Ethernet", [("Notice", BF), ("Mise à jour", FU)], "1WBYe2-EgwIcaKxarJHJGPIBvbN8VleKb", "1b21 (cartes ESP32-POE2 et ESP32-POE)")]),
 ("Serveurs", [
  ("EOS server app", "interface web pour ETC Eos / Nomad", [("Notice", "1ZO5Nh9KIFouZD4u9znW32gCrUVJGfYvioZFMnf6G8Ts")], "13aNWtLGPT6cqBSRxf7BBwinND8uUf9Xq", "4b08"),
  ("Sniffer OSC", "découverte des appareils, journal, séquences, mode AP / STA", [("Notice", "1s1eLggHmEP6661k2Mn7JHhSVCKhngUm9V8BG_Zwrtx4")], "1msvEJPKIigPIAmnAyyLI9w1r85RlA8Za", "sniffer-v0b24")]),
 ("Audio et DMX", [
  ("BOITADMX", "un univers DMX 512 canaux, fondus, 16 mémoires, submasters, forward", [("Notice", "1894YcSENLi6fFafZts3hgQwQXjlmLj3glep0yru9FAA")], "1IfNmwJkjRCGF-wg-j4GhRrDhzWrOwY2k", "1b02"),
  ("BOITAMP3", "lecteur audio MP3 / WAV sur carte SD", [("Notice", "1CCvYc99WCN7HDTSr20ZnwYe7PrXG-uCrzB3zI8_Kvew")], "1m2tbUgDgEZYAaCVuF_fCqirJKX_pIfYr", "1b02")]),
 ("LED et moteurs", [
  ("PixLed", "pixels WS2812B / WS2811, 512 pixels, entrée univers DMX", [("Notice", "1IgjYM6nkeZoZr8Nos1WmDHiCEqbNzqHpGHnGjO6pT2s")], "1s0YbNgCkHGDjHkafMXwDCJay3Z7gOkmc", "0b20 (PIXLED réseau existant, PIXLED_AP réseau propre)"),
  ("Steppers", "2 moteurs pas à pas A4988, retours de position, butées facultatives", [("Notice", "1c00yPn23BJasgS5IWnEyVyJK6DFKH9MMlRPgjyIllrE")], "1sdCfMpaj3bvKPT3bDonCLovg4AeSWdFg", "010"),
  ("VIBROSC", "mini moteur vibrant", [("Notice", "1GxicoXPcDBkj65ObOfXmMkqqdFCXwMytx-gTkTGD8aA")], "1XrQ8aA6OuNFibaZXDyb5pbn07c1fgG8O", "1-1")]),
 ("Capteurs", [
  ("Sonar", "capteur de distance HC-SR04", [("Notice", "1Lb3c7rILomnUauG2dmBDXGVexxSYq2stiRotT6w_WlU")], "1yDH0XmfNHBoQSZ-c5SfUjzpFuKIJynCg", "1b01")]),
]
AUTRES = [
 ("Firmware & FlashESP", "flasher un ESP8266 (adresse 0x00000)", doc("1WMMMUVm-vofyOW6z_pZhVmGJgImZjA5kqUo38viGZmo")),
 ("FS8 Update firmware", "mise à jour de la FS8 (ESP32, adresse 0x10000)", doc(FU)),
 ("Alimentation batterie LiPo / Li-Ion", "", doc("1qfn22HvZfgdCMXZGJ0vvy8n-FxIECahC2yhF0FB3X20")),
 ("dmx2osc", "notice d'utilisation (Windows et Mac)", doc("1N5K3pIDzy5hSG9_8OIqXB5lRro3EOYkHBp8C39Hibr8")),
 ("00-PUBLICATION", "le dossier de toutes les ressources", dos("1E5M9_LInxftDzM36pVX1PheYn_o75Ibl")),
]
e = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
def png(f, w):
    i = Image.open(f).convert("RGBA"); i.thumbnail((w, w)); b = io.BytesIO(); i.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
m = ""
for cat, l in MACHINES:
    m += f'<h3>{cat}</h3><ul class="lignes">'
    for n, d, nots, f, v in l:
        liens = "".join(f'<a href="{doc(i)}" aria-label="{t} {n}">{t}</a>' for t, i in nots)
        m += f'<li><div><b>{n}</b><span>{e(d)}</span><small>version {e(v)}</small></div><div class="liens">{liens}<a href="{dos(f)}" aria-label="Firmware {n}">Firmware</a></div></li>'
    m += "</ul>"
m += '<h3>Firmware, flash et autres</h3><ul class="lignes">' + "".join(
    f'<li><div><a href="{u}">{e(n)}</a><span>{e(d)}</span></div></li>' for n, d, u in AUTRES) + "</ul>"
h = Path("modele.html").read_text()
# chaque <h3> et ce qui le suit devient un bloc repliable
plier = lambda t: re.sub(r"<h3>(.*?)</h3>(.*?)(?=<h3>|\Z)", r'<details class="cat"><summary><h3>\1</h3></summary>\2</details>', t, flags=re.S)
for k, v in {"@@LOGO@@": png("logo.png", 720), "@@ICONE@@": png("picto.png", 64), "@@MACHINES@@": plier(m), "@@SYSTEME@@": plier(Path("systeme.html").read_text())}.items():
    h = h.replace(k, v)
Path("../index.html").write_text(h)
