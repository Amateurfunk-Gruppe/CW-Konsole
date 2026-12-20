# -*- coding: utf-8 -*-
"""Reiter „QRZ“: das öffentliche QRZ.com-Logbuch eines Rufzeichens im Programm ansehen.

Rufzeichen eingeben, „Anzeigen“ – die Seite https://logbook.qrz.com/lbstat/<RUFZEICHEN>/ (Statistik des QRZ-Logbuchs,
dieselbe Seite, die QRZ.com zum Einbinden anbietet) erscheint im Reiter. Dafür braucht das Programm die Web-Ansicht von
Qt (Paket PyQtWebEngine, kommt mit Installieren.bat). Fehlt sie, bleibt der Knopf „Im Browser öffnen“."""

import re
import urllib.parse

from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QDesktopServices
from PyQt5.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget

import cwk_sprache

try:
    from PyQt5.QtWebEngineWidgets import QWebEngineView
except Exception:                                 # Paket nicht installiert (oder Qt ohne Web-Ansicht)
    QWebEngineView = None

BASIS = "https://logbook.qrz.com/lbstat/"


def adresse(call):
    """Adresse der Logbuch-Seite oder None, wenn das kein Rufzeichen ist."""
    c = (call or "").strip().upper()
    if not re.fullmatch(r"[A-Z0-9]{1,3}[0-9][A-Z0-9/]{0,10}[A-Z0-9]", c) or "//" in c:
        return None
    return BASIS + urllib.parse.quote(c, safe="") + "/"


class QrzSeite(QWidget):
    def __init__(self, eigenes_call=None, eltern=None):
        super().__init__(eltern)
        _ = cwk_sprache.t
        self._eigenes = eigenes_call or (lambda: "")
        self._geladen = None
        v = QVBoxLayout(self)
        zeile = QHBoxLayout()
        zeile.addWidget(QLabel(_("Rufzeichen:")))
        self.call = QLineEdit()
        self.call.setMaximumWidth(180)
        self.call.setPlaceholderText(_("z. B. DN9REH"))
        self.call.returnPressed.connect(self.anzeigen)
        zeile.addWidget(self.call)
        self.k_zeigen = QPushButton(_("Anzeigen"))
        self.k_zeigen.clicked.connect(self.anzeigen)
        zeile.addWidget(self.k_zeigen)
        self.k_eigenes = QPushButton(_("Mein Logbuch"))
        self.k_eigenes.setToolTip(_("Das QRZ-Logbuch mit deinem eigenen Rufzeichen anzeigen"))
        self.k_eigenes.clicked.connect(self._mein)
        zeile.addWidget(self.k_eigenes)
        self.k_browser = QPushButton(_("Im Browser öffnen"))
        self.k_browser.clicked.connect(self._im_browser)
        zeile.addWidget(self.k_browser)
        zeile.addStretch(1)
        v.addLayout(zeile)
        self.meldung = QLabel("")
        self.meldung.setWordWrap(True)
        v.addWidget(self.meldung)
        self.ansicht = None
        if QWebEngineView is not None:
            self.ansicht = QWebEngineView()
            v.addWidget(self.ansicht, 1)
        else:
            self.meldung.setText(_("Für die Anzeige im Programm fehlt PyQtWebEngine. „Installieren.bat“ einmal ausführen "
                                   "(oder: pip install PyQtWebEngine). Bis dahin öffnet „Im Browser öffnen“ die Seite."))
            v.addStretch(1)

    def showEvent(self, ev):
        super().showEvent(ev)
        if not self.call.text().strip():
            self.call.setText((self._eigenes() or "").strip().upper())
        if self.ansicht is not None and self._geladen is None and self.call.text().strip():
            self.anzeigen()

    def _mein(self):
        self.call.setText((self._eigenes() or "").strip().upper())
        self.anzeigen()

    def _adresse(self):
        url = adresse(self.call.text())
        if url is None:
            self.meldung.setText(cwk_sprache.t("Bitte ein Rufzeichen eingeben, z. B. DN9REH."))
        return url

    def anzeigen(self):
        url = self._adresse()
        if url is None:
            return
        self.call.setText(self.call.text().strip().upper())
        if self.ansicht is None:
            self._im_browser()
            return
        self.meldung.setText("")
        self._geladen = url
        self.ansicht.setUrl(QUrl(url))

    def _im_browser(self):
        url = self._adresse()
        if url is not None:
            QDesktopServices.openUrl(QUrl(url))
