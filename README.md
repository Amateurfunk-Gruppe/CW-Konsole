# CW-Konsole

CW-Decoder und CW-Sendewerkzeug für Windows – gebaut für den ICOM IC-7300 (USB: Soundkarte + COM-Port).
Entwickelt von Dietmar, DN9REH.

> **Beta:** Das Programm ist noch jung. Es **empfängt und dekodiert**, steuert das Funkgerät über **CAT** und
> **sendet CW** (CI-V 0x17 bzw. DTR/RTS).

## Was drin ist

**Decoder**
- AFC: sucht das CW-Signal im eingestellten Bereich und folgt ihm; bevorzugt wird die Station auf dem CW-Pitch
  des Funkgeräts (Mitte, IC-7300: 600 Hz) – im Contest bleibt der Decoder dort und springt nicht zu lauten
  Nachbarn. REACQUIRE sucht neu, Klick in den Wasserfall stellt den Pitch ein
- Nachbarstationen 40–170 Hz daneben werden im Kanal ausgeblendet; die AGC des Funkgeräts, die in den Pausen
  Rauschen und Nachbarn hochregelt, bringt den Takt nicht mehr durcheinander
- Schmaler Bandpass auf den Pitch (wirkt wie ein gleitender Goertzel-Filter), Filterlänge passt sich dem Tempo an
- Hüllkurve mit adaptiver Schwelle (Rauschboden wird laufend gemessen), Entprellung gegen QSB und Störungen
- Drittes Leseverfahren (Einstellungen → Decoder, Vorgabe aus): sucht die wahrscheinlichste Folge von Punkten,
  Strichen und Pausen in den letzten 8 Sekunden (Viterbi). Eingeschaltet gilt sein Text, 2 bis 3 s später;
  bis dahin steht die Lesung des Decoders als Vorschau da. Deutlich weniger Fehler bei Schwund.
- Unsichere Zeichen als „·“ (Einstellungen → Decoder, Vorgabe aus, Versuch): wo ein Zeichen auf der Kippe stand
  (Element zwischen Punkt und Strich, Fetzen kürzer als ein Punkt, zwei zusammengelaufene Elemente, ein Element viel
  schwächer als die anderen, zu kurzer Zeichenabstand), steht „·“ statt eines geratenen Buchstabens. Bekannte
  Wörter, Rufzeichen und Zahlen bleiben. An den Testdateien mit Rauschen und Schwund standen 3 von 4 Punkten für
  einen falschen Buchstaben; bei sauberen Signalen kommt keiner. Nur der eigene Decoder, nicht DeepCW
- Zusammengelaufene Wörter (Sender mit zu kurzen Wortabständen) trennt der Decoder an bekannten Wörtern: Kurzwörter,
  Q-Gruppen, Rapporte, Zahlen, Rufzeichen und gut 100 übliche QSO-Wörter (NICE, BEST, INFO, RIG, DANKE, BERICHT …):
  „FERNICEQSO=MYBEST“ → „FER NICE QSO = MY BEST“
- Schwund: die Schwelle folgt dem Pegel des zuletzt gelesenen Zeichens nach unten (bis 9 dB von Zeichen zu Zeichen,
  in Pausen weiter bis knapp über das Rauschen) – eine Station mit schnell schwankendem Pegel bleibt lesbar
- Schwund, Sperre: sie bleibt offen, solange sich das Signal – gemessen am Pegel der letzten Zeichen – klar vom
  Rauschen abhebt; vorher ging sie mitten im Durchgang kurz zu, wenn laute und leise Zeichen dicht beieinander lagen
- Schwund, Tal: ist dort noch Signal zu sehen, darf die Schwelle näher ans Rauschen (nicht bei sehr schnellem Schwund)
- Tempo 5–50 WPM wird selbst erkannt, auch Handtastung mit ungleichen Längen, Tempowechsel und Farnsworth
- Wortpausen werden je Station gelernt (auch kurze von 4–6 Einheiten); ein Rufzeichen mit zu langer Pause in
  der Mitte wird wieder zusammengesetzt („HA3 GU“ → „HA3GU“, „DE D G8WA“ → „DE DG8WA“), zusammengeklebte Wörter
  werden in Kurzwörter, Q-Gruppen, Rapporte, Zahlen und Rufzeichen zerlegt („CQPOTADEDG8WA“ → „CQ POTA DE DG8WA“,
  „BKCFM7344TUEE“ → „BK CFM 7344 TU EE“); Reihen von E aus dem Rauschen fallen weg
- Durchgänge: jede Station, die auf dem Empfangsbalken gibt (Pile-up, Gegenstation im QSO), bekommt im
  Empfangstext ihre eigene Zeile und Farbe – erkannt an der Tonhöhe (auf etwa 1 Hz genau), dem Pegel und dem
  Tempo; das Rufzeichen kommt aus „DE …“, „CQ …“ oder einem Anruf, der nur aus dem eigenen Rufzeichen besteht
- BERICHTIGEN: kommt ein Wort mehrmals (CQ CQ CQ, Rufzeichen, TEST) und ist eines davon knapp daneben gelesen
  („CQ CQ FQ“, „DL5ÇM“ statt „DL5KIM“, „T5T“ statt „TEST“), wird es angeglichen und hinterlegt angezeigt
- EMPFANG (Knopf in der Kopfzeile des Klartexts, links von GOOGLE): das linke Feld schließen – dann steht nur
  der KLARTEXT da, über die ganze Breite, GEHÖRT darüber.
  Eines der beiden Felder bleibt immer offen: wird das letzte geschlossen, geht das andere auf
- Sparbetrieb für ältere Rechner (Einstellungen → Darstellung): Wasserfall und Band-Spektrum werden seltener
  gezeichnet, Mehrfach-Decoder, DeepCW und 3D sind aus; die Rufzeichen aus dem RBN bleiben. Haken heraus: wie vorher.
- ÜBERSETZEN: Feld KLARTEXT rechts neben dem Empfang – jeder Durchgang (auch der eigene) als deutscher Satz in
  der Farbe der Station, z. B. „CQ CQ CQ DE DN9REH PSE K“ → „Allgemeiner Anruf an alle Stationen von DN9REH,
  bitte kommen“; der Empfang bleibt dabei unverändert. Übersetzt wird stückweise: was einmal dasteht, bleibt
  stehen, auch wenn die Station weitergibt; Unlesbares dazwischen steht als „…“. Die eigene Aussendung wird nie
  gekürzt: jedes Wort steht da, übersetzt oder so, wie es gegeben wurde. Im Empfang bleiben englische Wörter, die
  unmittelbar an einen übersetzten Satz anschließen, stehen; Grüße und Wünsche („MERRY XMAS“, „WISH U“, „ALL THE
  BEST“, „UR FAMILY“) kommen deutsch
  Deutscher Fließtext (Plauder-QSO in ganzen Sätzen) steht dort als deutscher Satz mit Groß- und Kleinschreibung:
  zusammengezogene Wörter werden getrennt („HASTJADAS“ → „hast ja das“), zerrissene zusammengesetzt („KOMIS CH“ →
  „komisch“), knapp verlesene berichtigt („NIPOL“ → „Dipol“, „UÇ“ → „und“). Abkürzungen der Funksprache (FB, DX,
  QSO) bleiben stehen; was nicht zu erkennen ist, bleibt in Großbuchstaben. GEHÖRT links bleibt, wie gelesen.
- Vollständige Morsetabelle mit Umlauten und Betriebszeichen (`<AR> <SK> <KN> <AS>`, `<BT>` als „=“)
- Zweiter Decoder **DeepCW** (neuronales Netz): bekommt nur das gefasste, schmal gefilterte Signal.
  „Automatisch“ nimmt bei klarem Signal den eigenen Decoder, bei schwachem Signal oder QSB DeepCW.
- Anzeige: LOCK, Zustand, Pitch, WPM, SNR, AFC; Rufzeichen im Text anklickbar, bei „CQ … DE“ Land, Fahne,
  Entfernung und Richtung (kurzer und langer Weg)

**Mehrfach-Decoder (Knopf MEHRFACH)**
- Liest alle CW-Signale im Durchlass gleichzeitig (höchstens 1–8, Einstellungen → Empfang), jede Station mit
  eigenem Tempo und Rufzeichen
- Im Wasserfall an jeder Spur ein Kästchen mit Nummer, Rufzeichen, WPM und dem zuletzt Gelesenen; unter dem
  Empfangsbalken Rufzeichen und WPM der Station, auf der der Decoder steht
- Unter dem Wasserfall bis zu 4 Felder der anderen Stationen (Nummer wie im Wasserfall, × blendet aus)
- Für jede Frequenz wird mitgeschrieben: Klick auf eine Spur oder ein Feld zeigt sofort, was dort schon gelesen
  wurde, und der Decoder geht mit dem schon bekannten Tempo dorthin (mit CAT wird abgestimmt)
- Hinweis „2 Stationen im Filter“, wenn eine zweite Station dicht neben der Empfangsstation liegt; eine leisere
  Station weniger als 30 Hz neben einer lauten wird als „überlagert“ gezeigt, ohne Text (sie wäre nicht lesbar)
- Farben: Zielstation (Rufzeichen im Feld CALL) magenta, die Station, die der Haupt-Decoder liest, grün, jede
  weitere Station in ihrer eigenen Farbe nach ihrer Nummer (Blau, Orange, Violett, Rot, Braun, Graublau) – gleich
  im Wasserfall, im Stationsfeld und im Empfangstext; selbst Gesendetes auf gelbem Grund, das Wort, das gerade
  gelesen wird, kursiv. Klick auf ein Rufzeichen macht es zur Zielstation
- Seitenbänder und Tastklicks starker Stationen, das Durchdrehen am VFO und reines Rauschen erzeugen keine
  Geisterstationen; Text erscheint erst, wenn das Signal gefasst ist und lesbare Wörter kommen

**Suchlauf (Knöpfe SUCHLAUF, WEITER ▶ und LISTE neben den Bandknöpfen)**
- Das Funkgerät läuft den Telegrafie-Bereich des Bandes von der jetzigen Frequenz aufwärts ab – den Teil, der im
  IARU-Region-1-Bandplan allein CW gehört (10 m: 28.000–28.070 kHz, 20 m: 14.000–14.070, 40 m: 7.000–7.040) –,
  Schritt für Schritt so breit wie der Durchlass des Empfängers; am oberen Ende geht es unten weiter, bis der
  Startpunkt wieder erreicht ist
- Auf jeder CW-Station hält er an: sie liegt dann auf dem CW-Pitch, der Decoder liest mit, und sie kommt in die
  Liste (Frequenz, Rufzeichen, Land, Signal, Uhrzeit, „Im Log“). Ein Rufzeichen steht erst in der Liste, wenn es
  zweimal gleich gelesen wurde. Dauerträger werden übergangen
- Weiter geht es wahlweise auf Tastendruck (Knopf WEITER oder Alt+W) oder von selbst, 2,5 s nachdem das Rufzeichen
  gelesen ist (ohne Rufzeichen nach 20 s) – einzustellen im Fenster LISTE
- Klick auf eine Zeile der Liste stellt das Funkgerät auf diese Station
- Der Suchlauf sendet nie; anrufen muss der Operator selbst. Solange er das Funkgerät weiterstellt, wird auch
  von Hand nicht gesendet (F-Tasten und Tippen werden mit Meldung abgelehnt) – erst, wenn er auf einer Station
  steht. Wer dort sendet, hält ihn an (weiter mit WEITER); wer am VFO dreht, das Band wechselt oder Esc drückt,
  beendet ihn
- Eine Station, die gerade hört, während der Suchlauf vorbeikommt, wird erst in einem späteren Durchlauf gefunden.
  Ein breites Filter am Funkgerät (FIL1) macht den Durchlauf schneller: mit 500 Hz dauert er über die 70 kHz
  von 10 m ohne Halt etwa 2,5 Minuten, mit 1,2 kHz etwa 1 Minute
- Im Contest ist der Suchlauf ein Hilfsmittel wie MEHRFACH (er liest Rufzeichen mit): Klasse „Unlimited“

**Sprache der Oberfläche (Deutsch / English)**
- Einstellungen → Darstellung → „Sprache der Oberfläche / Language“. Nach OK startet die CW-Konsole von selbst neu
- Englisch: Knöpfe, Reiter, Anzeigen, Hinweise, Auswahllisten und Meldungen (Statuszeile, Empfang) stehen englisch
  da. Die Texte stehen in `sprache_en.json` (deutscher Text → englischer Text); was dort fehlt, bleibt deutsch
- Was gesendet wird (CQ, QSO- und Contest-Texte), was ins Logbuch geht und die Einstellungen bleiben genau gleich –
  übersetzt wird nur, was auf dem Bildschirm steht. Was der Decoder liest, wird nie übersetzt
- Der Klartext neben dem Empfang kommt in derselben Sprache: „CQ CQ DE R5EM AR K“ → „General call to all stations
  from R5EM, end of message, over“. Die englischen Bedeutungen stehen in `cwk_text_en.py`
- Stand: alle Reiter und Fenster und der Klartext. Noch deutsch: vereinzelt zusammengesetzte Meldungen

**Frequenzanzeige und Drehregler als VFO (oben links)**
- Oben links steht die Frequenz des Funkgeräts groß (MHz.kHz.10 Hz). Klick auf eine Ziffer wählt diese
  Stelle – darüber steht dann ein kleines Dreieck; noch ein Klick auf dieselbe Ziffer hebt die Wahl auf
- Ein USB-Lautstärkeknopf verstellt die gewählte Stelle am Funkgerät: links tiefer, rechts höher, mit Übertrag.
  Ein Druck auf den Knopf springt eine Stelle nach rechts. Er meldet sich als Tastatur: F13 / F14 / F15 (in
  PowerToys so umbelegt, wie für ÄTHERWACHT) – oder auf Wunsch direkt mit den Lautstärketasten
- Das Mausrad über der Frequenzanzeige verstellt die Stelle mit dem Dreieck (Rad vor: höher) – gleich, über welcher
  Ziffer die Maus steht. Ist keine Stelle gewählt, gilt die Ziffer unter der Maus
- Rechte Maustaste auf die Anzeige: Drehregler ein/aus, Drehrichtung umkehren, Lautstärketasten direkt verwenden
- Links neben der Frequenz die Betriebsart (CW grün, sonst orange), rechts das Filter (FIL1, FIL2, FIL3). Klick auf
  die Betriebsart: CW, USB, LSB oder AM; Klick auf das Filter: FIL1, FIL2 oder FIL3 – das Funkgerät wird umgestellt
  (nicht während einer Aussendung). Gesendet wird weiter nur in CW. Über rigctld lässt sich nur die Betriebsart
  stellen, das Filter steht dann als „FIL –“
- Beim Start stellt die CW-Konsole das Funkgerät auf CW (CW-R bleibt CW-R), das Filter bleibt, wie es war
- Der Regler wirkt nur, solange ein Fenster der CW-Konsole vorn ist; ohne gewählte Ziffer, während einer
  Aussendung und in der Übung verstellt er nichts. Er stellt nur die Frequenz – gesendet wird dadurch nie

**Funkgerät (CAT) und Senden**
- Verbindung „CI-V direkt“ über den USB-COM-Port oder „Hamlib über rigctld“ (gemeinsam mit anderen Programmen);
  Frequenz und Betriebsart oben links, S-Meter (beim Senden ALC, Leistung, SWR), CW-Pitch wird vom Gerät gelesen
- Kachel SWR (in der Reihe LOCK … KEYER): Stehwellenverhältnis vom Funkgerät, gemessen beim Senden – gezählt wird
  nur, solange Leistung abgegeben wird (in den Tastpausen zeigt das IC-7300 sonst SWR 1,0 bei 0 W). Über eine
  Aussendung gilt der höchste Wert; er bleibt danach mit Leistung und Uhrzeit stehen („1.3 · ca. 10 W · 08:15“).
  Grün bis 1,5, ohne Farbe bis 2,0, orange bis 3,0, rot darüber („zu hoch – Antenne prüfen“). Über 2,0 warnt
  zusätzlich die Statuszeile, und die Warnung steht im Protokoll. In der Übung wird nichts gemessen
- Senden mit dem Keyer im Funkgerät (CI-V 0x17, Stücke zu höchstens 30 Zeichen, Umlaute und Betriebszeichen
  über „^“) oder durch Tasten von DTR/RTS; Tempo (Mausrad auf KEYER) und Break-in werden am Gerät eingestellt
- Enter sendet, STOP bzw. Esc bricht sofort ab (0x17 0xFF); rechts steht, was gesendet ist, gerade läuft und
  noch kommt; der Decoder schweigt, solange gesendet wird. Links im Empfang baut sich die eigene Zeile („▶ …“) mit
  dem Geben auf, Zeichen für Zeichen – auch in der Übung; nach einem Abbruch bleibt nur stehen, was gegeben ist
- Beim Tippen mitsenden: mit dem Haken „sofort senden“ (und ohne KLARTEXT → CW) geht schon hinaus, was ins
  Eingabefeld getippt wird – Zeichen für Zeichen, mit richtigem Zeichen- und Wortabstand. Enter schließt ab, Esc
  bricht ab, die Rücktaste nimmt zurück, was noch nicht gegeben ist. Ein angefangener Platzhalter „{CA“ oder ein
  Betriebszeichen „<A“ wartet, bis die Klammer zu ist. Text, den das Programm ins Feld setzt (Taste mit leerem
  Platzhalter, „+ RUFZEICHEN“), sendet weiter erst Enter. Die Sendesperre (Bandplan, Lizenzklasse) gilt genauso.
  Nur mit dem Keyer im Funkgerät (Tastung CI-V); in der Übung als Mithörton
- Drei rosa Knöpfe für eigenen Text (F9, F10, F11): Namen und Text unter Einstellungen → Eigene Texte. Im Betrieb
  QSO rechts neben den Bausteinen, im Betrieb CONTEST in der Zeile des Eingabefelds rechts neben STOP
- AUTO-CQ (F12, nur im Betrieb CONTEST, Knopf rechts neben STOP): ruft CQ, hört, ruft wieder – bis eine Station
  antwortet. Dann hört es auf, ihr Rufzeichen steht im Feld CALL, und Rapport und Nummer gibst du selbst mit F2
  (die ARRL verlangt, dass jedes QSO vom Operator selbst begonnen wird). Solange auf der Frequenz gesendet wird,
  wartet es. Es hört auch auf bei F12, STOP/Esc, einer anderen Taste, Tippen, verstellter Frequenz, Sendesperre
  und nach 40× CQ ohne Antwort. Mausrad auf dem Knopf: Pause zwischen den CQ (2 bis 15 s, Vorgabe 4 s).
  Braucht den Haken „sofort“. Die Sendesperre (Bandplan, Lizenzklasse, Bakenbereich) gilt für jedes CQ
- AUTO-RUF (Umschalt+F4, nur im Betrieb CONTEST, Knopf neben AUTO-CQ): eine Station, die CQ ruft und im Feld CALL
  steht, automatisch anrufen – nach jedem ihrer CQ dein Rufzeichen, bis sie dir antwortet. Dann hört es auf, und
  Rapport und Nummer gibst du selbst mit F5. Es hört auch auf bei Umschalt+F4, STOP/Esc, einer anderen Taste,
  Tippen, verstellter Frequenz, Sendesperre, nach 15 Anrufen und wenn sie 60 s kein CQ mehr ruft
- Klick in den Wasserfall stimmt das Funkgerät so ab, dass die Station genau auf dem CW-Pitch liegt
- Gegenstation, Rufzeichen-Abgleich: weicht das gelesene Rufzeichen nur in einem Zeichen (oder einem Punkt/Strich) von
  einem bekannten ab, steht gelb „Meinst du EF8BBM (RBN: 3 Skimmer · 28024,1 kHz · vor 2 Min)?“ unter dem Rufzeichen;
  Klick übernimmt es in CALL, von selbst wird nichts geändert. Quellen: RBN bis 1 kHz neben der eigenen Frequenz
  (10 Minuten), öfter gelesene Rufzeichen im Empfang, Logbuch. Im Contest läuft das RBN dafür auch ohne offene Karte.
  Dazu der Abgleich mit dem Signal: Die Tastung der in Frage kommenden Rufzeichen wird mit dem empfangenen Signal
  verglichen (Schwund ausgeglichen). Passt eines deutlich besser als das gelesene, steht es vorn („passt besser zum
  Signal“); passt ein Vorschlag schlechter, entfällt er. Ist noch kein Rufzeichen gelesen, zeigt die Zeile die
  RBN-Station auf dieser Frequenz, deren Rufzeichen zum Signal der letzten 15 Sekunden passt („Passt zum Signal: …“).
- Gegenstation, schon gearbeitet: im Contest rot „DUPE – in diesem Contest schon gearbeitet (Zeit, Nr.)“; sonst grün
  „✔ schon gearbeitet: 2× · zuletzt …“ mit Datum, Uhrzeit und Band (Tooltip: alle Bänder)
- Reiter „Kalender“: Contest-Termine aus Kalenderdateien (ICS, „ICS-Datei übernehmen …“, auch mehrere; schon
  vorhandene Termine werden aktualisiert, nicht verdoppelt). Liste mit Tag, Beginn, Ende (Ortszeit), UTC, Hinweis
  und Status („läuft – noch 3 Std“, „in 5 Tagen“), oben „Läuft jetzt“ und „Als Nächstes“; beim Start ein Hinweis im
  Empfang, wenn ein Contest läuft oder in 24 Stunden beginnt. Gespeichert in `contestkalender.json`
- Gegenstation: Schild HANDTASTE / PADDLE / BUG / MASCHINE – erkannt an den gemessenen Zeiten der Station
- Reiter „Statistik“ oben: wer mit Maschine, Paddle, Bug oder Handtaste gibt. Reiter „Übersicht“: Kacheln
  (Stationen, Maschine, Mensch, Laufzeit) mit Verlaufslinie, Kurven Maschine und Mensch je Tag, Zeitraum
  7 Tage bis 1 Jahr, als Bild speicherbar. Contest-Tage aus dem Contest-Kalender sind grau hinterlegt („Contest“). Reiter „Länder“: Tastung je Land. Reiter „Liste“: je Rufzeichen Band, Wörter, zuletzt gehört;
  Schalter „Anonym“, „Text kopieren“, „Bild speichern …“. Sammelt über alle Tage (`tastung_statistik.json`)
  Reiter „Betrieb“: dieselbe Auszählung getrennt nach CQ-Ruf / Anruf, Contest und QSO – jeder Durchgang wird nach
  seinem Text zugeordnet (TEST oder kurzer Austausch mit 5NN = Contest; CQ, QRZ oder nur Rufzeichen = CQ-Ruf;
  sonst QSO), je Station und Betrieb ein eigenes Urteil. Zeigt auch, wie viele den CQ-Ruf mit der Maschine und
  im QSO von Hand geben. Reiter „Reaktion“: wie lange nach dem letzten Zeichen der Gegenstation eine Station
  antwortet und wie sehr das schwankt (nur wo beide zu hören sind). Ab 10 Messungen mit höchstens 50 ms Schwankung
  steht dort „auffällig gleichmäßig“ – ein Hinweis auf einen Ablauf ohne Operator, kein Beweis
- Gegenstation: Knopf QRZ öffnet QRZ.com; mit QRZ-Zugang (Einstellungen → Station) Name, Ort und Locator
  in der Tafel, „Übernehmen“ füllt NAME und QTH
- Vorschau über der Eingabe zeigt, was gesendet wird; Knopf KLARTEXT → CW übersetzt Klartext („Hallo Peter, wie ist
  mein Rapport?“ → „HI PETER HW RST?“, „auf Wiederhören“ → CUAGN, Lachen und Smileys → HI), unbekannte Wörter und
  Tippfehler werden markiert – ein Klick auf den roten Vorschlag in Klammern ersetzt das Wort im Eingabefeld; liefern
  zwei Wörter nacheinander dasselbe Kürzel („wie gehts“ und „dir“), geht es nur einmal hinaus
- Bandknöpfe unter dem Wasserfall (160 m bis 70 cm): Klick stellt das Funkgerät auf das Band und auf CW,
  jedes Band merkt sich die zuletzt benutzte CW-Frequenz; das aktuelle Band ist grün

**Weiteres**
- Textbausteine mit Platzhaltern `{MYCALL} {CALL} {RST} {NAME} {QTH} {MYNAME} {MYQTH} {MYLOC}`
- SEMI-QSO (Knopf neben LOGGEN, daneben die Knöpfe TEXTE: DE / TEXTE: EN für die Sprache der
  gesendeten Texte und QSO/CONTEST). Beim Umschalten der Sprache steht im Empfang, was SEMI-QSO jetzt gibt
  (Rapport-Durchgang und Verabschiedung); es wirkt sofort, auch im laufenden QSO. CQ und Anruf lauten in beiden
  Sprachen gleich:
  - QSO: Feld CALL leer = CQ (höchstens 3×); wer antwortet, steht im Feld CALL – mit Enter bestätigen, dann
    Rapport-Durchgang, Verabschiedung (mit Weihnachts-, Neujahrs- oder Ostergruß) und Eintrag ins Logbuch von selbst.
    Steht ein Rufzeichen im Feld CALL, wird diese Station angerufen. Rapport, Name und QTH der Gegenstation
    werden aus ihrem Text übernommen. Geloggt wird nur, wenn das eigene Rufzeichen und ein Rapport gehört wurden.
  - Contest: CQ TEST, Enter = Rapport und laufende Nummer (bzw. Zone), Enter = TU und loggen (mit Austausch und der
    Kennung des gewählten Contests, z. B. ARRL-10 oder 9A-DX), Dupe-Hinweis. Jedes QSO beginnt der Operator selbst
    (so verlangen es die Contest-Regeln).
  - STOP/Esc oder eigenes Senden bricht ab. Texte und Bausteine: Einstellungen → QSO-Baukasten
  - Plauder-QSO (Einstellungen → QSO-Baukasten, Kästchen „Plauder-QSO …“; nicht im Contest): ein kleines QSO in
    mehreren Durchgängen statt eines langen. 1. Durchgang: Gruß, Rapport, Name, QTH. 2. Durchgang: Dank für den
    Rapport (mit dem Namen der Station), die eigene Station – Funkgerät, Antenne, Wetter, soweit angekreuzt –,
    Antworten auf das, was die Station gefragt hat, und die Gegenfrage nach Gerät und Antenne (nur, wenn sie es noch
    nicht gesagt hat). 3. Durchgang: ein paar Worte zu dem, was sie erzählt hat („SAME RIG HR“, „UR 3EL YAGI DOING
    FB JOB“, „STAY WARM“), dann die Verabschiedung und der Eintrag ins Logbuch. Die Wendungen wechseln. Zurückgegeben
    wird nur, was sicher gelesen ist (bekannte Gerätenamen, Antennenarten, Wetterwörter; ein QTH nur, wenn es zweimal
    gleich kam) – sonst eine allgemeine Bestätigung. Verabschiedet sich die Station früh (73, SK), kommt gleich die
    Verabschiedung
  - Tagesgruß (Platzhalter {GM}: GM/GA/GE, deutsch GUTEN MORGEN/TAG/ABEND): nach der eigenen Uhrzeit – bis 12 Uhr
    Morgen, bis 18 Uhr Tag, danach Abend. In den Einstellungen (QSO-Baukasten, „Tagesgruß“) umstellbar auf die Uhrzeit
    bei der Gegenstation. Der Festgruß der Verabschiedung (Weihnachten, neues Jahr, Ostern) geht nach dem eigenen Datum
- Contest-Profile (Einstellungen → QSO-Baukasten → Contest): welcher Contest gefahren wird – ARRL 10-Meter Contest,
  9A DX Contest, RAC Winter Contest, IARU HF World Championship, CQ WW DX Contest (CW) oder „Anderer Contest:
  Rapport und laufende Nummer“ (mit eigener Kennung fürs Cabrillo-Log, z. B. RDXC). Das Profil legt fest:
  - was du gibst: laufende Nummer (ARRL, RAC, anderer) oder deine Zone aus dem Länderverzeichnis – ITU-Zone 28
    (9A DX, IARU) bzw. CQ-Zone 14 (CQ WW). Der Knopf CONTEST zeigt „Nr. 012“ oder „Zone 28“.
  - was die Gegenstation gibt: im 9A DX Contest Stationen aus Kroatien ihren Bezirk wie auf dem Autokennzeichen
    (ZG, ST, SK …, nur die Liste aus den Regeln gilt), alle anderen die ITU-Zone (1–90); im RAC-Contest Kanada die
    Provinz, alle anderen die Nummer; im CQ WW die CQ-Zone (1–40). Was nicht passt, macht das Feld EMPF. rot.
  - unter welcher Kennung geloggt, auf Dupes geprüft und als Cabrillo exportiert wird (CONTEST: 9A-DX usw.).
    Gesendete Zone und empfangener Austausch stehen in STX_STRING/SRX_STRING, die laufende Nummer in STX.
  - Ein anderer Contest beginnt bei Nummer 001; zurück zum bisherigen gilt wieder dessen Nummer.
  - Steht im Contest-Kalender ein Contest an, für den ein anderes Profil gewählt ist, sagt es der Hinweis beim Start.
  - Der Übungs-Simulator gibt den Austausch des gewählten Contests (im 9A DX auch Stationen aus Kroatien).
  - Punkte rechnet die CW-Konsole nur für den ARRL-10-m-Contest; bei den anderen zeigt das Logbuch die Zahl der QSOs.
- Betrieb CONTEST (Beispiel ARRL-10-m-Contest), Tastenreihe: „ich rufe CQ“ F1 CQ TEST → F2 Call 5NN Nr → F3 TU, „ich rufe an“
  F4 Ruf → F5 TU 5NN Nr, dazu F6 Nr? (an USA, Kanada, Mexiko „QTH?“), F7 Bitte wdh. und F8 QRL? (ist die Frequenz
  frei? – gehört zu keinem QSO, am Ablauf ändert sich nichts). Die Taste, die dran ist, blinkt rot.
  - Knopf „Bausteine …“ rechts in der Reihe: öffnet die Einstellungen beim QSO-Baukasten, gleich bei den
    Contest-Texten (CQ, Rapport mit Nummer, TU, Anruf) und der laufenden Nummer – Änderungen gelten sofort.
  - Grüße am Ende („TU 73 K1ABC“, „CU 55 XMAS“) gelten nie als Austausch – „73“ ist keine Nummer.
  - Rufzeichen und Austausch der Gegenstation kommen aus dem Empfang in die Felder CALL und EMPF.: USA, Kanada und
    Mexiko geben Staat oder Provinz, alle anderen die laufende Nummer (Kurzziffern werden aufgelöst, „TTN“ = 009),
    Seefunk die ITU-Region. Nach dem eigenen Rapport oder einer Nachfrage zählt auch der Austausch allein („CT“, „TU TX“).
  - Als Staat oder Provinz gilt nur, was auf der Multiplikatorenliste der ARRL steht: die 50 US-Staaten und DC, die
    kanadischen Provinzen und Territorien (mit Labrador) und die 32 Staaten Mexikos (JAL, CMX …; „CHIH“, „QROO“, „DF“
    werden zu CHH, QUI, CMX). Liest der Decoder nach dem 5NN etwas anderes („EE“, „TT“), bleibt EMPF. leer – nachfragen
    (AGN?); wiederholt die Station („NY NY“), wird das übernommen. Passt der Eintrag nicht zur Station (Staat bei DX,
    Nummer bei USA, oder nicht auf der Liste), ist das Feld EMPF. rot umrandet; geloggt wird trotzdem, was drinsteht.
    Bei der Punktezählung zählt als Multiplikator nur, was auf der Liste steht
  - Ein vollständiges QSO kommt von selbst ins Logbuch, der Knopf LOG blinkt nie: mit F3 (auch wenn der Austausch
    getippt wurde); nach F5, sobald die Station bestätigt („TU“) oder nichts mehr nachfragt (4 s Ruhe) – fragt sie
    „NR?“, blinkt F5 noch einmal. F1 und F4 loggen ein fertiges QSO vorher, es geht nie verloren.
  - Fragt die angerufene Station nach deinem Rufzeichen („?“, „AGN“, „QRZ?“ oder ein Teil davon mit Fragezeichen wie
    „DN9?“), gibt F4 es zweimal und etwa 15 % langsamer (40 → 34 WPM); danach gilt wieder das eingestellte Tempo.
  - Dein Austausch ist nur, was nach deinem Rufzeichen kommt, bis „TU“, „CQ“/„TEST“, ein anderes Rufzeichen oder ein
    zweiter Rapport: die Nummer, die die Station dem Nächsten gibt, kommt nie in dein Feld EMPF.
  - Geloggt wird nur, was wirklich hinausging: lehnt das Funkgerät das Senden ab (nicht verbunden, nicht in CW,
    Sendesperre), bleibt der Ablauf stehen. Antwortet die angerufene Station einer anderen, wird nichts geloggt.
  - Dupes: wer im Contest (Samstag und Sonntag UTC) auf dem Band schon im Log steht, wird gemeldet und nicht noch
    einmal angerufen. RESET bricht ein angefangenes QSO ab, die Nummer bleibt.
- Sendesperre: gesendet wird nur in den CW-Bereichen des IARU-Region-1-Bandplans auf den Bändern der
  Lizenzklasse (Klasse N: 10 m 28,000–28,190 MHz, 2 m, 70 cm), nicht in Bakenbereichen und FT8/FT4-Fenstern,
  mit 0,5 kHz Abstand zum Rand – sonst Meldung „SENDESPERRE“ und nichts geht raus
- QSO ins ADIF-Log (Mode CW), Erkennung doppelter QSOs
- RST selbst ermittelt: „RST ges.“ aus dem Signal der Gegenstation (S aus dem S-Meter, R aus dem Abstand zum
  Rauschen, T9), „RST empf.“ aus ihrem Text („UR RST 579“, „UR 5NN“); selbst Eingetipptes bleibt bis „Neues QSO“
- Wasserfall waagerecht (Vorgabe): die Zeit läuft von rechts nach links, die Frequenz von unten nach oben, Skala
  links, grüne Linie = Pitch; Kästchen der Stationen links auf der Höhe ihrer Spur, rechts bleibt das Neueste frei.
  Unter Einstellungen → Darstellung auch senkrecht (Zeit von oben nach unten) einstellbar
- Der Frequenzbereich des Wasserfalls folgt dem Filter des Funkgeräts (FIL1/2/3): ein schmales Filter füllt den
  ganzen Wasserfall; beim Umschalten keine rote Fläche mehr
- Zeichen scharf (Vorgabe): Der Wasserfall rechnet mit einem kurzen Fenster (32 ms, eine Spalte je 12,5 ms) –
  Punkte und Striche stehen einzeln da und lassen sich mit dem Auge mitlesen. Die Spuren sind dafür breiter und
  sehr leise Signale blasser. Das frühere Bild (171 ms, schmale Spuren, Zeichen verschmiert) gibt es weiter:
  Einstellungen → Darstellung → „Zeichen scharf zeigen“ ausschalten
- Streifen „Decoder“ unter dem waagerechten Wasserfall: das Signal, wie es hinter dem Decoder-Filter in den
  Decoder läuft – zeitgleich mit dem Bild darüber. Säulen = Pegel über dem Rauschen, weiße Linie = Schwelle
  „Ton an“, grüne Balken = was der Decoder als Zeichen wertet; links steht die halbe Breite des Decoder-Filters
  in Hz. Saubere, getrennte Säulen über der Linie: der Decoder bekommt ein sauberes Signal. Abschaltbar unter
  Einstellungen → Darstellung
- Beim Senden laufen die eigenen Punkte und Striche in Gelb auf dem CW-Pitch mit (statt der roten Streifen vom
  eigenen Signal über USB)
- Farbschema Dunkel (Anthrazit), Hell oder Nachtblau: Einstellungen → Darstellung → Farbschema, nach OK startet die
  CW-Konsole neu; alle unabhängig vom Windows-Modus gut lesbar. Die Farben haben feste Aufgaben: Blau bedient,
  Grün ist offen oder gut, Rot ist Stopp. Regler haben einen Schiebeknopf, die Frequenz steht in einer Anzeigeschrift.
- Aufteilung der Seite „Funken“:
  - Zeile oben: links die Frequenz in der Anzeigeschrift (zum Anklicken für den Drehregler), darunter ein Hinweis
    mit grünem oder rotem Punkt, ob dort gesendet werden darf („10 m · im CW-Bereich“ oder „… · Senden gesperrt“);
    daneben die Bandknöpfe (nur die Zahl) mit SUCHLAUF, WEITER und LISTE darunter; dann Tempo, Signal, Tastung und
    QSO? der gehörten Station; rechts das S-Meter als flaches Zeigerinstrument (weiß bis S9, blau darüber, untere
    Skala die Leistung, roter Zeiger).
  - Darunter der Wasserfall über die ganze Breite.
  - Unten drei Spalten: links Empfang und darunter alles zum Senden; in der Mitte die Stationsliste (Stationen des
    Mehrfach-Decoders untereinander, mit Fahne und einem Punkt: gelb = gewählt, rot = schon gearbeitet, grün = noch
    zu arbeiten), darunter das Gesendete und die Kacheln ZUSTAND, BK-IN, SWR, KEYER; rechts die Gegenstation und
    die Karte „Decoder“.
  - Karte „Decoder“: REACQUIRE, die Filterkurve (Durchlass des Decoder-Filters als Trapez, das Signal darin als
    helle Fläche), die Regler Empfindlichkeit, Breite und Glätte (dieselben wie im Fenster FILTER), die Schalter
    AUTO, MEHRFACH, BERICHTIGEN, MITSCHNITT, TON, FILTER und die Kacheln LOCK, PITCH, AFC.
  - Knopfreihen, die nicht in die Breite passen, brechen in die nächste Zeile um. Ist das Fenster niedrig, rollt
    die rechte Spalte.
- QSO / CONTEST: zwei Knöpfe in der Kopfzeile neben den Reitern schalten den Betrieb um (wie der Knopf unten rechts,
  der weiter die laufende Nummer zeigt).
- NORMAL | 3D (zwei Knöpfe im Band-Spektrum, links neben FARBE): „NORMAL“ zeigt oben das Spektrum als Kurve,
  „3D“ zeigt es räumlich – die letzten 40 Zeilen stehen hintereinander, die neueste vorn, nach hinten schmaler und
  dunkler; die Signale laufen nach vorn in den Wasserfall. Die Farben kommen aus der gewählten Palette, die Wahl
  bleibt gespeichert. Rauschen bekommt keine Höhe, nur Signale, die deutlich über dem Grund liegen.
- FARBE (Knopf im Wasserfall, neben GROSS): zehn Farbpaletten für den Wasserfall des Tons und das Band-Spektrum,
  jede mit ihrem Farbverlauf als Streifen; die Wahl bleibt gespeichert. „Blau klassisch“ ist die bisherige.
- Bandknöpfe: ein grüner Punkt unter der Zahl zeigt die Bänder, auf denen die eingestellte Lizenzklasse senden darf
  (Klasse N: 10 m, 2 m, 70 cm). Die Sendesperre selbst ist unverändert.
- Logbuch: in jeder Zeile die Knöpfe „Bearbeiten“ und „Löschen“ für genau dieses QSO (mit Rückfrage und Sicherung),
  vor dem Rufzeichen die Fahne des Landes.
- MITSCHNITT: speichert die letzten 2 Minuten Empfang als WAV mit dem dekodierten Text (Ordner `Mitschnitte`)
- Laufender Mitschnitt: alle 2 Minuten (wenn ein Signal da war) als WAV + Text im Ordner `Mitschnitte\Auto` (die letzten 40 Minuten,
  einstellbar unter Einstellungen → Empfang)
- TON: Empfang über Lautsprecher oder Kopfhörer am PC hören, Mausrad auf dem Knopf = Lautstärke
- Reiter „Karte“: Weltkarte mit Tag und Nacht, gearbeiteten und bestätigten Ländern, PSK Reporter („wer hört mich“,
  rote Punkte) und den Stationen, die man selbst hört (Reihe GEHÖRT, blaue Rauten)
- Von selbst loggen nach dem Rapport (Betrieb QSO): Viele DX-Stationen geben kein 73. Hast du einen Rapport gegeben
  und einen bekommen und hat die Station bestätigt (TU, TNX, R, 73 …) – oder fragt sie 25 Sekunden lang nichts
  mehr nach –, steht das QSO im Logbuch, mit dem gegebenen und dem bekommenen Rapport („57N“ wird 579). Ein Rapport,
  der erkennbar an eine andere Station ging, zählt nicht; was heute auf dem Band schon im Logbuch steht, wird nicht
  doppelt eingetragen. Abschalten: Einstellungen, Kästchen „QSO von selbst loggen …“. Im Contest loggt wie bisher
  der Contest-Ablauf
- Knopf LOGGEN: Band und Frequenz stehen im Fenster „QSO ins Logbuch“ schon drin – vom Funkgerät übernommen. Wer von
  Hand tippt, darf „10“, „10 M“, „28,020“, „28.020.00“ oder „28020“ schreiben: eingetragen wird 10m und 28.020000. Ohne
  Band (oder mit einer Frequenz, die sich nicht lesen lässt) bleibt das Fenster offen und sagt in Rot, was fehlt
- Karte, Kartenbild (Auswahl über der Karte): „Tag & Nacht (NASA)“ – Satellitenbild Blue Marble mit dunkler Nachtseite
  und Stadtlichtern; „Satellit (NASA)“ – das Tagbild überall; „OpenStreetMap“ – Straßenkarte mit Orten (Quelle
  „© OpenStreetMap-Mitwirkende“ unten rechts, keine Nachtseite, die Graulinie bleibt); „eingebaut“ – die helle Karte
  ohne Internet. Die
  Bilder (NASA und OpenStreetMap) werden beim ersten Ansehen geladen und unter %LOCALAPPDATA%\CW-Konsole\Kacheln gespeichert; was
  WSJT-X DX Expedition schon gespeichert hat, wird von dort gelesen. Ohne Internet und ohne gespeicherte Bilder
  erscheint die eingebaute Karte
- Karte, RBN-Menü ▾ (neben „RBN“): welche Skimmer zählen – „nur in Deutschland“ (am nächsten an dem, was du hörst),
  „in Europa“ (Vorgabe) oder „weltweit“ wie auf reversebeacon.net (nach dem Umschalten füllt sich die Karte neu;
  die Kopfzeile der Karte und das Info-Fenster nennen das Gebiet). Dieselben Schalter stehen gut sichtbar über der
  Spot-Liste: „Skimmer: Deutschland / Europa / weltweit“, „Linien“, „Baken aus“. „Linien
  Skimmer → Station“ – von jedem Skimmer (roter Punkt) ein lila Bogen über den Großkreis zur Station, die er hört;
  der Ort des Skimmers ist ungefähr (Landesmitte, in USA, Kanada, Japan Mitte des Rufzeichengebiets). „Spot-Liste“
  – Tabelle rechts neben der Karte: UTC, Station, Land, kHz, dB, WPM, km, Anzahl Skimmer (Tooltip: welche); Klick
  auf eine Spalte sortiert, Doppelklick stellt die Frequenz ein und übernimmt das Rufzeichen. „Baken ausblenden“
  – BEACON, NCDXF und /B nicht zeigen. Alles wird gemerkt. Die Spot-Liste zeigt die 400 neuesten Stationen
- Karte, Schilder: an jeder Station Fahne, Rufzeichen und Alter – türkis: hört dich (mit Rapport), blau: hörst du,
  grün: ruft laut RBN in CW (mit Tempo). Bei sehr vielen RBN-Stationen (Contest) fallen Schilder weg, die auf
  einem anderen lägen – die neuesten bleiben; jede Station behält ihr Dreieck, ein Klick darauf zeigt sie
- Karte, Funkwellen (Kästchen): zu jeder Station läuft ein Lichtpuls über den Großkreis – blau von den Stationen,
  die du hörst, zu dir; rot von dir zu den Stationen, die dich hören (PSK Reporter, Skimmer)
- Karte, Klick auf eine Station (auf ihr Zeichen oder auf das Schild mit dem Rufzeichen): Info-Fenster mit Fahne und Land, Zeit, Locator, Frequenz, Entfernung (auch langer
  Weg), Antennenrichtung, Kontinent und Zonen, Tag oder Nacht bei der Station und bei dir. Knöpfe: QRZ.com,
  Übernehmen (Rufzeichen ins Feld CALL und weiter zum Reiter „Funken“, bereit zum Rufen; bei einer RBN-Station geht
  das Funkgerät auf ihre Frequenz, bei einer Station, die dich in CW gehört hat, auf die Frequenz, auf der sie dich
  gehört hat, bei einer Station, die du gehört hast, auf die Frequenz, auf der du sie gehört hast) und Merken
  (goldener Ring auf der Karte). Das Fenster lässt sich verschieben; ✕ schließt es
- Leertaste oder Klick auf das S-Meter: Signalpegel als Verlauf zum Drehen der Antenne (besser/schlechter, Maximum)
- Reiter „Logbuch“: alle QSOs als Tabelle; Exportieren (ADIF, ADIF-XML, Cabrillo für Contest-Logs, CSV) und Hochladen
  (LoTW über TQSL, DCL, eQSL, Club Log, QRZ.com, Cloudlog/Wavelog)
- Logbuch, „Bearbeiten …“ (oder Doppelklick auf die Zeile): ein QSO ändern – Rufzeichen, Datum, UTC, Band, Frequenz,
  Rapporte, im Contest die Nummern bzw. den Staat, Name, QTH, Bemerkung. Vorher wird eine Sicherung angelegt
  (Ordner „Log-Sicherungen“). War das QSO schon hochgeladen (QRZ.com, LoTW …), steht dort noch der alte Eintrag –
  der Hinweis sagt, wo; für Export und Cabrillo gilt der neue.
- QRZ.com automatisch (braucht bei QRZ.com ein Abo ab Stufe XML): Reiter „Logbuch“ → „Hochladen …“ → Zeile QRZ.com →
  „API-Schlüssel …“. Schlüssel eintragen, „Schlüssel prüfen“, Haken „Neue QSOs automatisch hochladen“ – danach geht
  jedes neu geloggte QSO binnen etwa 5 Sekunden ins QRZ.com-Logbuch. Ist QRZ.com nicht erreichbar oder nimmt den
  Schlüssel nicht an, wird das QSO vorgemerkt und etwa jede Minute neu versucht, auch nach einem Neustart. Der
  Schlüssel wird unter Windows verschlüsselt gespeichert und steht in keiner Meldung und in keinem Protokoll
- Reiter „Üben“: Contest-Simulator für den gewählten Contest (Vorgabe ARRL-10-m-Contest), ohne dass gesendet wird (nichts geht ans Funkgerät,
  nichts ins Logbuch). Nach 5 Sekunden Pause ruft eine Station CQ TEST; selbst CQ rufen geht auch. Es geht zu wie
  auf dem Band: Teilruf, falsch verstandenes Rufzeichen, Nachfragen („NR?“, „AGN“), Schwund, eine zweite Station
  darauf. Über dem Eingabefeld steht kurz, welche Taste dran ist; im Empfang steht nur die Wertung (richtig/falsch)
  - Anfang wie auf dem Band: erst „QRL?“ (F8, bis zu dreimal, dazwischen hören), dann CQ. Meist bleibt es still;
    manchmal kommt „QRL“, „C“ oder „YES“ – belegt, dann warten und noch einmal fragen.
  - Stufe rechts über dem Übungslog: „Leicht“ (nichts geht schief), „Normal“, „Sehr real“ (viel mehr Störungen:
    das eigene Rufzeichen kommt falsch oder lückenhaft zurück, Stationen brechen ab, öfter nachfragen). Dazu die
    Häkchen „Gebefehler“ (ab und zu geht das eigene Rufzeichen oder die Nummer fehlerhaft hinaus, die Station fragt
    zurück) und „Störgeräusche“ (Rauschen, Knacken, leise Stationen daneben).
  - Häkchen „Funkgerät im Hintergrund“ (mit Lautstärke in Prozent): unter der Übung läuft der Ton mit, der gerade
    vom Funkgerät kommt – das Band, wie es wirklich ist. Solange man selbst gibt, schweigt er, wie am Funkgerät
    beim Senden. Nur zum Hören: Decoder und Wasserfall bleiben bei der Übung.
  - Grüße: Auf „73“, „CU 55 XMAS“ und dergleichen grüßt die Station zurück, der Ablauf bleibt heil.
  - Freunde: Datei `Freunde.txt` im Datenordner (`%APPDATA%\CW-Konsole`), je Zeile Rufzeichen und Vorname. Diese
    Stationen tauchen in der Übung auf und grüßen mit dem eigenen Namen aus den Einstellungen.
- Reiter „Übungslog“: was in der Übung geloggt wurde – richtig oder falsch, was falsch war, verlorene und nicht
  geloggte QSOs; Summe je Übung, „nur Fehler“
- Band-Spektrum beim Start: Es erscheint von selbst, sobald das Funkgerät verbunden ist. Wer mit TON zum Wasserfall
  des Tons zurückschaltet, bekommt beim nächsten Start wieder den Ton (die Wahl wird gemerkt).
- Mausrad im Wasserfall des Tons: ändert ebenfalls die Frequenz des Funkgeräts, je Raste um die Stelle mit dem
  Dreieck (ohne gewählte Stelle 100 Hz).
- Mausrad im Band-Spektrum: verstimmt das Funkgerät, das Spektrum wandert mit (Rad vor: nach rechts, höher). Je
  Raste um die Stelle, die in der Frequenzanzeige mit dem Dreieck gewählt ist. Ohne gewählte Stelle: ein
  Zwanzigstel der Breite, mit Umschalt-Taste 100 Hz.
- GROSS (Knopf links neben BAND): das Band-Spektrum in einem eigenen Fenster – beliebig groß zu ziehen oder ganz
  groß, auch auf einem zweiten Bildschirm. Im Hauptfenster bleibt der Wasserfall des Tons. Fenster schließen: das
  Band-Spektrum kommt zurück. Größe und Lage des Fensters bleiben gespeichert. Die Höhe von Wasserfall und
  Band-Spektrum im Hauptfenster lässt sich an der Trennlinie darunter ziehen (bleibt ebenfalls gespeichert).
- BAND (kleiner Knopf rechts oben im Wasserfall, Alt+P): Band-Spektrum mit Wasserfall – das Scope-Bild des
  Funkgeräts groß am PC. Klick auf ein Signal stellt das Funkgerät darauf ab (die Maus rastet auf das nächste
  Signal ein). Unten rechts im Bild: SPAN – Breite des Ausschnitts (± 2,5 bis ± 500 kHz um die Frequenz oder
  „fest (FIX)“ = die festen Kanten des Funkgeräts); sie wird am Funkgerät eingestellt, dessen Bildschirm zeigt
  dasselbe. TEMPO – wie schnell der Wasserfall läuft (langsam 3, mittel 8, schnell 20 Zeilen je Sekunde oder
  „wie das Gerät“ = eine Zeile je Abtastung); nur die Anzeige am PC. Voraussetzung am IC-7300: MENU → SET →
  Connectors → CI-V: „CI-V USB Port“ = Unlink from [REMOTE], „CI-V USB Baud Rate“ = 115200; Verbindung im
  Programm: CI-V über den COM-Port. TON schaltet zurück zum Wasserfall des Tons.
  Nach dem Klick zieht das Programm von selbst nach, bis die Station auf ±20 Hz auf dem CW-Ton liegt, und
  erkennt dabei, auf welcher Seite das Funkgerät in CW empfängt („CW Normal Side“).
- REF (Knopf oben links im Band-Spektrum): REF-Pegel des Scopes am Funkgerät, −20 bis +20 dB. Mausrad ±0,5 dB,
  Klick: feste Werte oder AUTO. AUTO hält den Rauschboden auf einem Fünftel der Höhe (32 von 160 Stufen): je
  8 Zeilen wird gemessen, liegt der Boden mehr als 6 Stufen daneben, wird in einem Schritt (höchstens 5 dB)
  nachgestellt. Beim Senden wird nicht nachgestellt. Der Knopf geht mit ins große Fenster (GROSS). AUTO braucht
  das Band-Spektrum (nur dann kommen die Scope-Daten)
- RBN (Kästchen auf der Karte): Reverse Beacon Network – grüne Dreiecke zeigen, welche Stationen Skimmer in
  Europa gerade in CW auf dem Band hören (Doppelklick: Funkgerät dorthin), rote Punkte die Skimmer, die dich
  hören; im Band-Spektrum stehen die Rufzeichen an den Signalen. Nur mitlesen, braucht Internet.
- FILTER: Tonfilter für den Ton am PC – nur die Station am Empfangsbalken hören (Breite 50 bis 500 Hz), dazu eine
  Glättung, die das Rauschen zwischen den Zeichen dämpft. Die Regler stehen in einem kleinen Fenster, das offen
  bleiben kann; der Decoder bekommt weiter den ungefilterten Ton. Dazu, jedes für sich:
  - Tonhöhe: jede Station in der Wunsch-Tonhöhe (350 bis 1000 Hz), gleich wo sie im Durchlass liegt
  - Klarton (0 bis 100 %): im Takt der Zeichen, die der Filter hört, ein sauberer Ton ohne Rauschen; weniger als
    100 % mischt den Originalton dazu. Bei sehr schwachen Stationen lieber mischen
  - Lautstärke angleichen: leise und laute Stationen gleich laut, Rauschen allein wird nicht hochgezogen
  - Störaustaster: Knackser (Gewitter, Weidezaun, Netzteile) ab 16 dB über dem Pegel davor, bis 6 ms lang
  - Einstellungen → Decoder → Zweite Stufe „automatisch“: das Folge-Verfahren (Viterbi), das sich an den Takt der
    Station hält, schaltet sich nur bei gemessenem Schwund zu (ab 8 dB, bis 27 WPM) und danach wieder ab
  - Decoder (Empfindlichkeit, vier Stufen): damit greift der Funker selbst ein, wenn der Decoder eine Station
    schlecht liest. „empfindlich“ und „sehr empfindlich“: leise Stationen und Schwund besser, die Schwelle darf
    näher ans Rauschen – dafür eher falsche Zeichen, und leise Anrufer neben einer lauten Station gehen leichter
    verloren. „robust“: nur klare Zeichen. Wirkt sofort und auch bei ausgeschaltetem Tonfilter
  - Dec.-Breite (fünf Stufen): wie schmal der Decoder um die Station herum hört – sein eigenes Filter, nicht der
    Ton am PC. „schmal“ und „s. schmal“: weniger Rauschen und Nachbarn im Decoder, aber kurze Punkte und Pausen
    laufen ineinander (bei schnellen Stationen zurücknehmen). „breit“ und „s. breit“: schärfere Zeichen, mehr
    Rauschen. „autom.“ (Vorgabe): der Decoder wählt nach Tempo und Signal wie bisher
  - Dec.-Glätte (aus, leicht, mittel, stark): beruhigt den Pegel hinter dem Decoder-Filter – ausgefranste,
    zerhackte Zeichen werden glatt; zu viel verschleift Punkte und Pausen
  - Was die drei Decoder-Regler bewirken, zeigt sofort der Streifen „Decoder“ unter dem Wasserfall
- KOPIEREN: Empfangstext (oder die Markierung) in die Zwischenablage
- Testdateien und Messung der Zeichenfehlerrate: `python cwk_test.py`

Alle Änderungen je Version: [Versionen.txt](Versionen.txt)

## Voraussetzungen

- Windows 10 oder 11, Python 3 (Installieren.bat installiert es bei Bedarf), oder Linux mit apt (Linux Mint, Ubuntu, Debian; siehe unten)
- Funkgerät mit USB-Soundkarte (IC-7300: „USB Audio CODEC“)

## Installation

1. Ordner entpacken bzw. kopieren
2. Einmalig **Installieren.bat** doppelklicken (PyQt5, numpy, pyserial, onnxruntime für DeepCW)
3. **CW-Konsole** auf dem Desktop doppelklicken

**Linux (Mint, Ubuntu, Debian):** Ordner entpacken, im Terminal `bash Installieren.sh` (installiert PyQt5, PortAudio,
Hamlib und die Python-Pakete, trägt dich in die Gruppe `dialout` ein – danach einmal ab- und anmelden), dann
`bash "CW-Konsole starten.sh"`. Der Ton kommt über PortAudio (sounddevice), der COM-Port heißt z. B. `/dev/ttyUSB0`.
Die Einstellungen liegen in `~/.config/CW-Konsole`. Auf Linux gibt es keinen Passwortschutz wie unter Windows:
LoTW-Kennwort und API-Schlüssel stehen in den Einstellungsdateien, nur für dein Benutzerkonto lesbar halten.

Ohne Funkgerät ausprobieren: Einstellungen → Empfang → Soundkarte „Testdateien (WAV, ohne Funkgerät)“.

Die eigenen Einstellungen liegen in `%APPDATA%\CW-Konsole` (Linux: `~/.config/CW-Konsole`), nicht im Programmordner.
Beim ersten Start werden Rufzeichen, Locator, COM-Port und Soundkarte aus WSJT-X DX Expedition
(bzw. aus WS.ini/WSJT-X.ini) übernommen – dort wird nur gelesen.

## Wichtige Hinweise

- **Funkbetrieb:** Verantwortlich für jede Aussendung ist der Inhaber des Rufzeichens. Das Programm sperrt
  keine Bänder – Frequenzen, Leistung und Betriebsarten der eigenen Zulassungsklasse sind selbst einzuhalten.
- **COM-Port:** Den Port des IC-7300 kann immer nur ein Programm gleichzeitig öffnen. Entweder nacheinander
  („CI-V direkt“, WSJT-X DX Expedition vorher beenden) oder gemeinsam über „Hamlib über rigctld“: Die CW-Konsole
  startet rigctld aus der WS-Installation (dort wird nichts verändert); in WSJT-X DX Expedition dann
  „Hamlib NET rigctl“ mit localhost:4532 einstellen.

## Lizenz und Danksagung

Freie Software unter der **GNU General Public License v3** – siehe [LICENSE](LICENSE). Ohne jede Gewährleistung.

- Teile aus WSJT-X DX Expedition (DN9REH, GPL v3): Soundkarte, Länder, S-Meter, Wasserfall, Logbuch;
  der Wasserfall folgt WSJT-X (Joe Taylor K1JT und weitere Autoren, GPL v3)
- DeepCW läuft in einem eigenen Prozess (PyQt5 bringt eine alte Visual-C++-Laufzeit mit, mit der onnxruntime im
  selben Prozess abstürzen würde). Fällt er aus, arbeitet der eigene Decoder allein weiter.
- DeepCW-Modell: e04, https://github.com/e04/deepcw-engine – **GNU AGPL-3.0** (Ordner `deepcw`, siehe
  `deepcw/LICENSE`). Wer die CW-Konsole mit dem Modell weitergibt, muss die AGPL beachten.
- Länderdaten: cty.dat von Jim Reisert AD1C (country-files.com)
- Anzeigeschrift der Frequenz: Orbitron von Matt McInerney, SIL Open Font License 1.1
  (`Orbitron-Bold.ttf`, Lizenztext in `Orbitron-Lizenz.txt`)
- Qt / PyQt5, numpy, ONNX Runtime

73 de DN9REH
