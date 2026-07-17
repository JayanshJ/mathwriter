"""Übungsblatt 3 — Datenbanken (Relationenmodell + Normalisierung)."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(a) Relation und Primärschlüssel

Eine Relation ist eine Tabelle mit Zeilen und Spalten.
Der Primärschlüssel ist eine Spalte (oder Kombination),
die jede Zeile eindeutig identifiziert.
Er ist eindeutig und darf nicht leer sein.


(b) m:n-Beziehungen

Sie brauchen eine eigene neue Tabelle.
Diese enthält die Schlüssel beider Tabellen als Fremd-
schlüssel. Zusammen bilden sie den Primärschlüssel.


(c) 1:n-Beziehungen

Keine neue Tabelle nötig.
Der Schlüssel der "1"-Seite kommt als Fremdschlüssel
in die Tabelle der "n"-Seite.


(d) Mehrstellige Beziehungen

Wie bei m:n: eine eigene Tabelle.
Sie nimmt die Schlüssel aller beteiligten Tabellen
als Fremdschlüssel auf.


(e) Generalisierung / Spezialisierung

Meist: eine Tabelle für den Obertyp und je eine für
die Untertypen. Die Untertypen übernehmen den
Schlüssel des Obertyps.
Alternativ kann man auch alles in eine Tabelle packen.


(f) Datenanomalien

. Einfügen: Neue Daten lassen sich nicht speichern,
  weil andere Werte fehlen.
. Ändern:  Ein Wert steht doppelt da und muss überall
  geändert werden — sonst Fehler.
. Löschen: Beim Löschen gehen ungewollt andere
  Infos verloren.


~~Aufgabe 2~~

Schlüssel: (LNR, ANR) — welcher Lieferant liefert
welchen Artikel.


1. Normalform (jede Zelle hat einen Wert):

[T]
LNR | ANR | LNA | LORT | BEZ | EP | VP | VNR | VNA
L1 | A1 | Müller | SB | Bodo | 700 | 800 | V1 | Klein
L1 | A2 | Müller | SB | Hellas | 800 | 1000 | V1 | Klein
L1 | A3 | Müller | SB | Malaga | 900 | 1200 | V2 | Martin
L2 | A1 | Maier | M | Bodo | 750 | 800 | V1 | Klein
L2 | A2 | Maier | M | Hellas | 850 | 1200 | V1 | Klein
L2 | A4 | Maier | M | Orion | 1000 | 1200 | V2 | Martin
[/T]


2. Normalform (nur Teil-Schlüssel? → eigene Tabelle):

LNA, LORT hängen nur an LNR.
BEZ, VNR, VNA hängen nur an ANR.
EP, VP brauchen (LNR, ANR).

Lieferant:
[T]
LNR | LNA | LORT
L1 | Müller | SB
L2 | Maier | M
[/T]

Artikel:
[T]
ANR | BEZ | VNR | VNA
A1 | Bodo | V1 | Klein
A2 | Hellas | V1 | Klein
A3 | Malaga | V2 | Martin
A4 | Orion | V2 | Martin
[/T]

Lieferung:
[T]
LNR | ANR | EP | VP
L1 | A1 | 700 | 800
L1 | A2 | 800 | 1000
L1 | A3 | 900 | 1200
L2 | A1 | 750 | 800
L2 | A2 | 850 | 1200
L2 | A4 | 1000 | 1200
[/T]


3. Normalform (keine Kette: ANR → VNR → VNA):

VNA hängt an VNR, nicht direkt am Schlüssel.
Also raus damit.

Lieferant: bleibt gleich.

Artikel:
[T]
ANR | BEZ | VNR
A1 | Bodo | V1
A2 | Hellas | V1
A3 | Malaga | V2
A4 | Orion | V2
[/T]

Verkäufer:
[T]
VNR | VNA
V1 | Klein
V2 | Martin
[/T]

Lieferung: bleibt gleich.


Ergebnis (3NF):

. Lieferant ( LNR, LNA, LORT )
. Artikel   ( ANR, BEZ, VNR )
. Verkäufer ( VNR, VNA )
. Lieferung ( LNR, ANR, EP, VP )

(unterstrichene Attribute = Primärschlüssel)


(b) Vor- und Nachteile

Vorteile: Wenig doppelte Daten. Keine Anomalien.
Daten bleiben sauber und korrekt.

Nachteile: Daten sind auf viele Tabellen verteilt.
Abfragen brauchen oft viele Verknüpfungen (Joins)
und werden langsamer.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/ubung3.pdf')
    print('Wrote', out)
