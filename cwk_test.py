# -*- coding: utf-8 -*-
"""Testdateien für den CW-Decoder erzeugen und die Zeichenfehlerrate (CER) messen.

Aufruf:  python cwk_test.py            → Testdateien neu erzeugen (Ordner „Testdateien“) und messen
         python cwk_test.py --messen   → nur messen (vorhandene Dateien)

Jede Testdatei ist eine WAV (12 kHz, mono, 16 Bit) mit einer gleichnamigen .txt (gesendeter Text).
Erzeugt werden: sauber, verrauscht (bis −16 dB in 2,5 kHz wie bei WSJT-X), QSB, Tempowechsel,
Handtastung, Farnsworth, sehr langsam/sehr schnell, Drift und Störer, Umlaute/Betriebszeichen und
reines Rauschen (darf nichts ergeben).
CER = Levenshtein-Abstand (Einfügen, Löschen, Ersetzen) / Länge des gesendeten Textes; Wortabstände
zählen mit, mehrere Leerzeichen und Zeilenwechsel gelten als ein Leerzeichen."""
import math
import os
import sys
import time
import zlib

import numpy as np

import cwk_morse as M

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = os.path.join(HIER, "Testdateien")
RATE = 12000

PRAEFIXE = ["DL", "DK", "DJ", "DO", "OE", "HB9", "F", "G", "M0", "I", "EA", "OK", "OM", "SP", "PA", "ON", "LA", "SM",
            "OH", "UA", "YO", "LZ", "S5", "9A", "JA", "W", "K", "VE", "VK", "ZL", "PY", "LU", "4X", "ZS", "EA8", "CT"]
WOERTER = ["TNX", "FER", "CALL", "UR", "RST", "NAME", "QTH", "HW", "CPY", "WX", "RIG", "ANT", "PWR", "W", "ES", "GL",
           "GM", "GA", "GE", "73", "CUAGN", "BK", "R", "OK", "FB", "OM", "DR", "HR", "SUNNY", "CLOUDY", "TEMP", "DIPOL",
           "YAGI", "IC7300", "100W", "5W", "QRP", "QSL", "VIA", "BURO", "LOTW", "PSE", "AGN", "SRI", "QRM", "QSB",
           "QRN", "SOLID", "COPY", "TU", "NR", "5NN", "599", "579", "559", "449", "MNI", "VY", "NICE", "QSO", "HPE"]
NAMEN = ["HANS", "PETER", "KLAUS", "JUAN", "TARO", "MIKE", "JOHN", "ANNA", "OLE", "PIOTR", "IVAN", "LUCA", "JEAN"]
ORTE = ["BERLIN", "MUNICH", "PARIS", "TOKYO", "OSLO", "PRAGUE", "VIENNA", "ROME", "MADRID", "WARSAW", "BAMBERG"]


def rufzeichen(rng):
    p = rng.choice(PRAEFIXE)
    z = str(rng.integers(0, 10)) if not p[-1].isdigit() else ""
    s = "".join(rng.choice(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), size=int(rng.integers(1, 4))))
    return p + z + s


def qso_text(rng, woerter=60):
    """Text wie in einem echten QSO: Anruf, Rapport, Name, QTH, freie Wörter, Gruß."""
    a, b = rufzeichen(rng), rufzeichen(rng)
    teile = ["CQ CQ DE %s %s K" % (a, a), "%s DE %s %s K" % (a, b, b),
             "%s DE %s GM TNX FER CALL = UR RST %s %s = NAME %s %s = QTH %s %s = HW? %s DE %s KN" % (
                 b, a, rng.choice(["599", "579", "559"]), rng.choice(["599", "579", "559"]), rng.choice(NAMEN),
                 rng.choice(NAMEN), rng.choice(ORTE), rng.choice(ORTE), b, a)]
    frei = " ".join(rng.choice(WOERTER) for _ in range(woerter))
    teile.append("%s DE %s R %s" % (a, b, frei))
    teile.append("%s DE %s TNX FER QSO 73 <SK> E E" % (a, b))
    return " ".join(teile)


# ---------------------------------------------------------------------------
# Signal
# ---------------------------------------------------------------------------
def zeiten(text, wpm, rng=None, zittern=0.0, strich=3.0, zeichenpause=3.0, wortpause=7.0, gewicht=0.0,
           farnsworth=None, tempo_wechsel=None):
    """Liste (an?, Sekunden). zittern: Streuung der Längen (Anteil), gewicht: Einheiten, um die Elemente
    länger und Pausen kürzer werden. tempo_wechsel: Liste (Anteil des Texts, WPM) für Tempowechsel."""
    rng = rng or np.random.default_rng(1)
    out = []
    woerter = M.zerlegen(text)
    gesamt = sum(len(w) for w in woerter)
    nr = 0
    for wi, wort in enumerate(woerter):
        for zi, z in enumerate(wort):
            w = wpm
            if tempo_wechsel:
                for anteil, ww in tempo_wechsel:
                    if nr / max(1, gesamt) >= anteil:
                        w = ww
            e = 1.2 / w
            m = M.zeichen_zu_muster(z) or ""
            for ei, el in enumerate(m):
                d = (1.0 if el == "." else strich) + gewicht
                out.append((True, e * d * (1 + zittern * rng.normal())))
                if ei < len(m) - 1:
                    out.append((False, e * max(0.3, (1.0 - gewicht) * (1 + zittern * rng.normal()))))
            nr += 1
            if zi < len(wort) - 1:
                f = farnsworth or 1.0
                out.append((False, e * f * max(1.5, (zeichenpause - gewicht) * (1 + zittern * rng.normal()))))
        if wi < len(woerter) - 1:
            e = 1.2 / wpm
            f = farnsworth or 1.0
            out.append((False, e * f * max(4.5, (wortpause - gewicht) * (1 + zittern * rng.normal()))))
    return [(a, max(0.004, d)) for a, d in out]


def signal(folge, pitch=700.0, drift_hz_s=0.0, flanke_ms=5.0, vorlauf=1.0, nachlauf=1.0):
    n = int((sum(d for _, d in folge) + vorlauf + nachlauf) * RATE)
    hk = np.zeros(n)
    pos = vorlauf
    for an, d in folge:
        if an:
            hk[int(pos * RATE):int((pos + d) * RATE)] = 1.0
        pos += d
    r = max(1, int(RATE * flanke_ms / 1000))
    k = np.hanning(2 * r + 1)
    hk = np.convolve(hk, k / k.sum(), mode="same")
    t = np.arange(n) / RATE
    f = pitch + drift_hz_s * t
    phase = 2 * np.pi * np.cumsum(f) / RATE
    return hk * np.sin(phase)


def rauschen_dazu(s, snr_db, rng):
    """SNR in 2500 Hz Bandbreite (wie WSJT-X): Signalleistung während der Taste gegen Rauschen in 2,5 kHz."""
    p_sig = 0.5                                    # Sinus mit Amplitude 1
    p_rausch_2500 = p_sig / (10 ** (snr_db / 10.0))
    sigma = math.sqrt(p_rausch_2500 * (RATE / 2.0) / 2500.0)
    return s + rng.normal(0, sigma, len(s))


def qsb(n, rng, tiefe_db=20.0, periode_s=6.0):
    """Schwund: langsames Auf und Ab (Sinus) mit zufälliger Beimischung."""
    t = np.arange(n) / RATE
    roh = np.sin(2 * np.pi * t / periode_s + rng.uniform(0, 6.28))
    zuf = np.convolve(rng.normal(0, 1, n // 600 + 3), np.ones(4) / 4, mode="same")
    zuf = np.interp(np.arange(n), np.linspace(0, n, len(zuf)), zuf)
    db = -tiefe_db / 2 * (1 - (0.75 * roh + 0.25 * np.clip(zuf, -1, 1)))
    return 10 ** (db / 20.0)


def durchlass(x, f1, f2, flanke=40.0):
    """Wie das Filter im Funkgerät: nur f1 … f2 Hz kommen durch (weiche Flanken)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / RATE)
    g = np.clip(np.minimum((f - f1) / flanke + 0.5, (f2 - f) / flanke + 0.5), 0, 1)
    return np.fft.irfft(X * g, n=len(x))


def speichern(name, x, text):
    os.makedirs(ORDNER, exist_ok=True)
    x = x / max(1e-9, np.max(np.abs(x))) * 0.7
    M.wav_schreiben(os.path.join(ORDNER, name + ".wav"), x)
    with open(os.path.join(ORDNER, name + ".txt"), "w", encoding="utf-8") as f:
        f.write(text)


def erzeugen():
    rng = np.random.default_rng(7300)
    faelle = []

    def fall(name, text, snr, wpm, **k):
        r = np.random.default_rng(zlib.crc32(name.encode()))
        pitch = k.pop("pitch", 700.0)
        drift = k.pop("drift", 0.0)
        schwund = k.pop("qsb", None)
        stoerer = k.pop("stoerer", None)
        folge = zeiten(text, wpm, r, **k)
        s = signal(folge, pitch, drift)
        if schwund:
            s = s * qsb(len(s), r, *schwund)
        if stoerer:
            f2, db, text2, wpm2 = stoerer
            s2 = signal(zeiten(text2, wpm2, r), f2)
            s2 = np.resize(s2, len(s)) * 10 ** (db / 20.0)
            s = s + s2
        s = rauschen_dazu(s, snr, r)
        speichern(name, s, text)
        faelle.append(name)

    fall("01_sauber_20wpm", qso_text(rng, 40), 20, 20)
    fall("02_sauber_35wpm", qso_text(rng, 50), 20, 35, pitch=820)
    fall("03_langsam_6wpm", qso_text(rng, 4), 10, 6, pitch=600)
    fall("04_schnell_45wpm", qso_text(rng, 60), 10, 45, pitch=750)
    fall("05_rauschen_-5dB", qso_text(rng, 40), -5, 22, pitch=650)
    fall("06_rauschen_-10dB", qso_text(rng, 40), -10, 22, pitch=680)
    fall("07_rauschen_-13dB", qso_text(rng, 40), -13, 22, pitch=720)
    fall("08_rauschen_-16dB", qso_text(rng, 40), -16, 22, pitch=700)
    # QSB: SNR gilt für die Spitzen, die Täler liegen 20 bzw. 26 dB tiefer
    fall("09_qsb_20dB", qso_text(rng, 50), 10, 25, qsb=(20.0, 6.0))
    fall("10_qsb_tief_schnell", qso_text(rng, 50), 8, 22, qsb=(26.0, 2.5), pitch=560)
    fall("11_tempowechsel", qso_text(rng, 60), 5, 12, tempo_wechsel=[(0.0, 12), (0.25, 30), (0.5, 18), (0.75, 40)])
    fall("12_handtastung", qso_text(rng, 35), 5, 16, zittern=0.18, strich=3.6, zeichenpause=4.2, wortpause=9.0,
         gewicht=0.25, pitch=640)
    fall("13_handtastung_schlecht", qso_text(rng, 30), 8, 13, zittern=0.28, strich=2.7, zeichenpause=4.8,
         wortpause=8.0, gewicht=0.4, pitch=590)
    fall("14_farnsworth", qso_text(rng, 30), 10, 20, farnsworth=2.2, pitch=600)
    fall("15_drift_und_stoerer", qso_text(rng, 40), 0, 24, pitch=470, drift=0.6,
         stoerer=(980.0, -8.0, qso_text(rng, 30), 28))
    fall("16_nachbar_60Hz", qso_text(rng, 40), 5, 24, pitch=700, stoerer=(760.0, -8.0, qso_text(rng, 30), 18))
    fall("17_umlaute_betriebszeichen", "DL1ABC DE DN9REH = NAME DIETMAR = QTH EBELSBACH = ÄRGER ÖL ÜBER = "
         "HW? <KN> DL1ABC DE DN9REH <AR> TU 73 <SK> <BT> A/B 1/2 ?", 15, 18)
    # Funkgerät mit schmalem CW-Filter (500 Hz): außerhalb fast Stille, daneben eine schwächere Station
    r = np.random.default_rng(19)
    t1 = qso_text(rng, 40)
    s1 = signal(zeiten(t1, 25, r), 600.0)
    s2 = np.resize(signal(zeiten(qso_text(rng, 30), 20, r), 520.0), len(s1)) * 10 ** (-12 / 20.0)
    x = durchlass(rauschen_dazu(s1 + s2, 0, r), 350, 850)
    speichern("19_funkgeraet_filter_500Hz", x, t1)
    faelle.append("19_funkgeraet_filter_500Hz")
    # Contest: zwei Stationen wechseln sich ab, etwas unterschiedliche Tonhöhe (AFC muss umspringen)
    r = np.random.default_rng(20)
    teile = [("CQ TEST YU4W YU4W", 600.0, 30), ("DL1ABC", 655.0, 28), ("DL1ABC 5NN 128", 600.0, 30),
             ("TU 5NN 15", 655.0, 28), ("TU YU4W TEST", 600.0, 30), ("OK2TJ", 560.0, 26),
             ("OK2TJ 5NN 129", 600.0, 30), ("R 5NN 22", 560.0, 26), ("TU YU4W TEST", 600.0, 30)]
    stuecke = []
    for text, f, w in teile:
        stuecke.append(signal(zeiten(text, w, r), f, vorlauf=0.0, nachlauf=0.9))
    x = np.concatenate([np.zeros(RATE)] + stuecke + [np.zeros(RATE)])
    x = durchlass(rauschen_dazu(x, 5, r), 300, 1000)
    speichern("20_contest_wechsel", x, " ".join(t for t, _, _ in teile))
    faelle.append("20_contest_wechsel")
    contest_schnell()
    faelle.append("21_contest_test_schnell")
    # reines Rauschen: darf (fast) nichts ergeben
    r = np.random.default_rng(99)
    speichern("18_nur_rauschen", rauschen_dazu(np.zeros(RATE * 30), 0, r), "")
    faelle.append("18_nur_rauschen")
    return faelle


def contest_schnell():
    """Contest-Station wie im Mitschnitt von EA3X: „TEST“ mit 60 WPM, dann das Rufzeichen mit 36 WPM, zwischen den
    Durchgängen 3 s Pause (Rauschen)."""
    r = np.random.default_rng(21)
    stuecke, texte = [np.zeros(RATE)], []
    for call in ("EA3X", "EA3X", "LZ4A", "EA3X"):
        stuecke.append(signal(zeiten("TEST", 60, r), 920.0, vorlauf=0.0, nachlauf=0.16))
        stuecke.append(signal(zeiten("%s %s" % (call, call), 36, r), 920.0, vorlauf=0.0, nachlauf=3.0))
        texte.append("TEST %s %s" % (call, call))
    x = durchlass(rauschen_dazu(np.concatenate(stuecke), 5, r), 300, 1500)
    speichern("21_contest_test_schnell", x, " ".join(texte))


# ---------------------------------------------------------------------------
# Messen
# ---------------------------------------------------------------------------
ERSATZ = {"<AR>": "①", "<SK>": "②", "<KN>": "③", "<AS>": "④", "<SN>": "⑤", "<KA>": "⑥", "<HH>": "⑦",
          "<SOS>": "⑧", "<CL>": "⑨", "<BK>": "⑩", "<BT>": "="}


def vereinfachen(text):
    t = " ".join((text or "").upper().split())
    for k, v in ERSATZ.items():
        t = t.replace(k, v)
    return t


def levenshtein(a, b):
    if not a:
        return len(b)
    if not b:
        return len(a)
    vor = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        akt = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            akt[j] = min(vor[j] + 1, akt[j - 1] + 1, vor[j - 1] + (ca != cb))
        vor = akt
    return vor[-1]


def cer(soll, ist):
    s, i = vereinfachen(soll), vereinfachen(ist)
    if not s:
        return None, len(i)
    return levenshtein(s, i) / len(s), levenshtein(s, i)


def messen(ausgabe=print, nur=None, modi=("eigen", "deepcw", "auto")):
    """Alle Testdateien dekodieren – je Decoder-Art (eigen, deepcw, auto) – und die CER ausgeben."""
    import cwk_decoder
    try:
        import cwk_deepcw
        deep = cwk_deepcw.DeepCw()
        deep.warten(60)
        if not deep.verfuegbar:
            ausgabe("DeepCW nicht verfügbar (%s) – gemessen wird nur der eigene Decoder." % deep.fehler)
            modi = ("eigen",)
    except Exception as e:
        ausgabe("DeepCW nicht verfügbar (%s)" % e)
        deep, modi = None, ("eigen",)
    namen = sorted(n[:-4] for n in os.listdir(ORDNER) if n.endswith(".wav"))
    ausgabe("%-28s %s" % ("Testdatei", "".join("%14s" % {"eigen": "eigener", "deepcw": "DeepCW", "auto": "automatisch"}[m]
                                                 for m in modi)))
    summen = {m: [] for m in modi}
    erg = {}
    for n in namen:
        if nur and nur not in n:
            continue
        soll = open(os.path.join(ORDNER, n + ".txt"), encoding="utf-8").read()
        zeile = "%-28s" % n
        for m in modi:
            d = cwk_decoder.Decoder(modus=m, deepcw=deep if m != "eigen" else None)
            if not soll:                       # reines Rauschen: Pitch fest vorgeben, nichts darf kommen
                d.pitch_setzen(700.0)
            ist, d = cwk_decoder.datei_dekodieren(os.path.join(ORDNER, n + ".wav"), decoder=d)
            c, fehler = cer(soll, ist)
            erg[(n, m)] = (c, fehler, ist)
            if c is None:
                zeile += "%14s" % ("%d Zeichen" % fehler)
            else:
                zeile += "%13.1f%%" % (100 * c)
                summen[m].append(c)
        ausgabe(zeile)
    zeile = "%-28s" % "Mittel"
    for m in modi:
        zeile += "%13.1f%%" % (100 * sum(summen[m]) / max(1, len(summen[m])))
    ausgabe(zeile)
    return erg


if __name__ == "__main__":
    if "--messen" not in sys.argv:
        print("Erzeuge Testdateien in", ORDNER)
        erzeugen()
    nur = None
    modi = ("eigen", "deepcw", "auto")
    for a in sys.argv[1:]:
        if a.startswith("--modus="):
            modi = tuple(a[8:].split(","))
        elif not a.startswith("--"):
            nur = a
    messen(nur=nur, modi=modi)
