"""Übungsblatt 12 (HMI 2) — Grenzwerte und Integration."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

a) lim[D]x→0[/D]  [F]e[U]x[/U] + e[U]−x[/U] − 2|1 − cos x[/F]

Bei x = 0: Zähler = 1 + 1 − 2 = 0,  Nenner = 1 − 1 = 0.
"0/0" — L'Hospital anwendbar.

1. Ableitung:  [F]e[U]x[/U] − e[U]−x[/U]|sin x[/F].
Bei x = 0: 0/0  =>  L'Hospital nochmal.

2. Ableitung:  [F]e[U]x[/U] + e[U]−x[/U]|cos x[/F].
Bei x = 0: [F]1 + 1|1[/F] = 2.

=>  [B]lim[D]x→0[/D] = 2[/B]


b) lim[D]x→∞[/D]  [F]1|x[/F] · ln x = lim[D]x→∞[/D]  [F]ln x|x[/F]

Form "∞/∞" — L'Hospital:

= lim[D]x→∞[/D]  [F]1/x|1[/F] = lim[D]x→∞[/D]  [F]1|x[/F] = 0.

=>  [B]lim[D]x→∞[/D] = 0[/B]


c) lim[D]x→0[/D]  [F]cos x|x[/F]

Bei x = 0: Zähler = 1, Nenner = 0. Form "1/0", keine 0/0-Form,
also kein L'Hospital.

Einseitige Grenzwerte:
. x -> 0⁺:  [F]cos x|x[/F] -> [F]1|0⁺[/F] = +∞
. x -> 0⁻:  [F]cos x|x[/F] -> [F]1|0⁻[/F] = −∞

=>  [B]Grenzwert existiert nicht.[/B]


d) lim[D]x→∞[/D]  [F]e[U]x[/U] − e[U]−x[/U]|e[U]x[/U] + e[U]−x[/U][/F]

Wir teilen Zähler und Nenner durch e[U]x[/U]:

= lim[D]x→∞[/D]  [F]1 − e[U]−2x[/U]|1 + e[U]−2x[/U][/F]

Für x -> ∞ gilt e[U]−2x[/U] -> 0:

= [F]1 − 0|1 + 0[/F] = 1.

=>  [B]lim[D]x→∞[/D] = 1[/B]


~~Aufgabe 2~~

Sei f(x) = x[U]k[/U],  k ∈ Z,  0 < a < b.

Fallunterscheidung:

. k ≥ 0:    f ist auf [a, b] stetig (Polynom)  =>  integrierbar.
. k ≤ −1:   f(x) = 1/x[U]|k|[/U]. Da 0 < a, ist x = 0 nicht in [a, b],
            also f stetig auf [a, b]  =>  integrierbar.

Stammfunktion / Formel:
. k ≠ −1:   ∫[D]a[/D][U]b[/U] x[U]k[/U] dx = [F]b[U]k+1[/U] − a[U]k+1[/U]|k + 1[/F]
. k = −1:   ∫[D]a[/D][U]b[/U] [F]1|x[/F] dx = ln b − ln a = ln([F]b|a[/F])


Berechnung mit Ober- und Untersummen für k ∈ N:

Zerlegung: Z_n = (a, aq, aq², ..., aq[U]n[/U] = b) mit q = (b/a)[U]1/n[/U] > 1.

Intervallbreite: Δx_i = aq[U]i[/U] − aq[U]i−1[/U] = aq[U]i−1[/U] (q − 1).

Da f(x) = x[U]k[/U] monoton wachsend auf [a, b] (k ∈ N):
. sup = f(x_i)        => Obersumme O_n
. inf = f(x[U]i−1[/U]) => Untersumme U_n


Untersumme:

U_n = [S]i=1|n[/S] f(x[U]i−1[/U]) · Δx_i
    = [S]i=1|n[/S] (aq[U]i−1[/U])[U]k[/U] · aq[U]i−1[/U] (q − 1)
    = a[U]k+1[/U] (q − 1) · [S]i=1|n[/S] q[U](k+1)(i−1)[/U]
    = a[U]k+1[/U] (q − 1) · [F]q[U]n(k+1)[/U] − 1|q[U]k+1[/U] − 1[/F]    (geom. Reihe)

Mit q[U]n[/U] = b/a, also q[U]n(k+1)[/U] = (b/a)[U]k+1[/U]:

a[U]k+1[/U] · ((b/a)[U]k+1[/U] − 1) = b[U]k+1[/U] − a[U]k+1[/U]

=>  U_n = (b[U]k+1[/U] − a[U]k+1[/U]) · [F]q − 1|q[U]k+1[/U] − 1[/F]


Obersumme:

Jeder Term ist um Faktor q[U]k[/U] größer (f(x_i) statt f(x[U]i−1[/U])):

O_n = q[U]k[/U] · U_n.


Grenzübergang n -> ∞:  q = (b/a)[U]1/n[/U] -> 1.

Mit q[U]k+1[/U] − 1 = (q − 1)(q[U]k[/U] + q[U]k−1[/U] + ... + 1):

[F]q − 1|q[U]k+1[/U] − 1[/F] = [F]1|q[U]k[/U] + q[U]k−1[/U] + ... + 1[/F]
                            -> [F]1|k + 1[/F]    (q -> 1)

Außerdem q[U]k[/U] -> 1, also O_n − U_n -> 0.

=>  lim U_n = lim O_n = [F]b[U]k+1[/U] − a[U]k+1[/U]|k + 1[/F]

[B]∫[D]a[/D][U]b[/U] x[U]k[/U] dx = [F]b[U]k+1[/U] − a[U]k+1[/U]|k + 1[/F][/B]   für k ∈ N.


~~Aufgabe 3~~

Sei f: [a, b] -> R monoton wachsend (und beschränkt).
Zu zeigen: f ∈ R(I).

Integrabilitätskriterium (Satz 6.1):
f ∈ R(I)  <=>  ∀ ε > 0 ∃ Zerlegung Z: O(f, Z) − U(f, Z) < ε.

Sei ε > 0 beliebig. Wähle die äquidistante Zerlegung

Z_n = ( a = x_0, x_1, ..., x_n = b )  mit  x_i − x[U]i−1[/U] = [F]b − a|n[/F] =: h.

Da f monoton wachsend ist, gilt auf jedem Teilintervall [x[U]i−1[/U], x_i]:

. sup f = f(x_i),
. inf f = f(x[U]i−1[/U]).

Daher:

O(f, Z_n) − U(f, Z_n) = [S]i=1|n[/S] (f(x_i) − f(x[U]i−1[/U])) · h
                      = h · [S]i=1|n[/S] (f(x_i) − f(x[U]i−1[/U]))
                      = h · (f(x_n) − f(x_0))      (Teleskopsumme)
                      = [F]b − a|n[/F] · (f(b) − f(a)).

Wähle n ∈ N so groß, dass

[F](b − a)(f(b) − f(a))|n[/F] < ε,

d.h. n > [F](b − a)(f(b) − f(a))|ε[/F].

Dann gilt O(f, Z_n) − U(f, Z_n) < ε.

Nach dem Integrabilitätskriterium folgt:

[B]f ∈ R(I).[/B]   q.e.d.


Bemerkung: f(b) − f(a) ≥ 0 (monoton wachsend) und beschränkt,
also wohldefiniert. Falls f(a) = f(b), ist f konstant und
trivialerweise integrierbar.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung12_loesung.pdf')
    print('Wrote', out)
