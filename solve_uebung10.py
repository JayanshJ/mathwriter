"""Übungsblatt 10 (HMI 2) — Kurvendiskussion + Sätze der Differentialrechnung."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

h(t) = (t³ − 2t² − 3t) · e[U]−t[/U]

(i) Körper an Wasseroberfläche: h(t) = 0.

Da e[U]−t[/U] > 0, muss t³ − 2t² − 3t = 0 sein:
t (t² − 2t − 3) = t (t − 3)(t + 1) = 0
=>  t ∈ ( −1, 0, 3 ).

In [0, ∞):  [B]t = 0 und t = 3.[/B]


(ii) Höchster Punkt in [0, ∞):

h'(t) = (3t² − 4t − 3) e[U]−t[/U] − (t³ − 2t² − 3t) e[U]−t[/U]
      = e[U]−t[/U] [ −t³ + 5t² − t − 3 ]
      = −e[U]−t[/U] ( t³ − 5t² + t + 3 ).

h'(t) = 0  <=>  t³ − 5t² + t + 3 = 0.
Probe t = 1:  1 − 5 + 1 + 3 = 0  ✓

Polynomdivision: t³ − 5t² + t + 3 = (t − 1)(t² − 4t − 3).
t² − 4t − 3 = 0  =>  t = 2 ± [R]7[/R].

In [0, ∞):  t = 1,  t = 2 + [R]7[/R] ≈ 4,65.

h(0) = 0,
h(1) = (1 − 2 − 3) · e[U]−1[/U] = −4/e ≈ −1,47   (unter Wasser)
h(2 + [R]7[/R]) ≈ 0,42                                  (über Wasser)
h(t) -> 0 für t -> ∞.

=>  [B]Höchster Punkt in [0, ∞) bei t = 2 + [R]7[/R] ≈ 4,65, h ≈ 0,42.[/B]


(iii) Maximale Tauchtiefe in [0, ∞):

h(t) < 0 für t ∈ (0, 3). Lokales Minimum bei t = 1.

=>  [B]Tauchtiefe maximal bei t = 1, |h(1)| = 4/e ≈ 1,47.[/B]


(iv) Schnellster Anstieg / Abfall:

Wir suchen Extrema von h', also h''(t) = 0.

h''(t) = e[U]−t[/U] ( t³ − 8t² + 11t + 2 ).

Probe t = 2:  8 − 32 + 22 + 2 = 0  ✓
=>  t³ − 8t² + 11t + 2 = (t − 2)(t² − 6t − 1).
t² − 6t − 1 = 0  =>  t = 3 ± [R]10[/R].

In [0, ∞): t = 2, t = 3 + [R]10[/R] ≈ 6,16.

Vergleich der Ableitungswerte:
h'(0)  = −3                          (am Rand)
h'(2)  = 7 · e[U]−2[/U] ≈ 0,948      (lokales Max von h')
h'(3+[R]10[/R]) ≈ −0,11              (lokales Min von h')
h'(t) -> 0 für t -> ∞.

=>  [B]Schnellster Anstieg bei t = 2  (h' = 7·e[U]−2[/U]).[/B]
=>  [B]Schnellster Abfall am Rand t = 0  (h' = −3).[/B]


(v) Skizze: h startet bei h(0) = 0, fällt schnell unter Wasser
(Minimum bei t = 1, h = −4/e), steigt durch die Wasseroberfläche
bei t = 3, erreicht Maximum bei t ≈ 4,65 und fällt
asymptotisch gegen 0 für t -> ∞.


~~Aufgabe 2~~

f(x) = [F]\|a + 2x\||x[/F],   a > 0.

Fallunterscheidung:
. x ≥ −[F]a|2[/F] (und x ≠ 0):  f(x) = [F]a + 2x|x[/F] = [F]a|x[/F] + 2
. x < −[F]a|2[/F]:             f(x) = [F]−(a + 2x)|x[/F] = −[F]a|x[/F] − 2


(i) Nullstellen:

f(x) = 0  <=>  |a + 2x| = 0  <=>  x = −[F]a|2[/F].

Da a > 0, ist x = −[F]a|2[/F] ≠ 0.   =>  [B]Nullstelle bei x = −a/2.[/B]


(ii) Definitions- und Wertebereich:

D_f = R \\ ( 0 ),  da Nenner ≠ 0 sein muss.

Wertebereich:
. x > 0:  f(x) = [F]a|x[/F] + 2 > 2  und  f -> 2 für x -> ∞, f -> ∞ für x -> 0⁺
  =>  Bild = (2, ∞)
. −[F]a|2[/F] ≤ x < 0:  f(x) = [F]a|x[/F] + 2.  Bei x = −a/2: f = 0.  x -> 0⁻: f -> −∞
  =>  Bild = (−∞, 0]
. x < −[F]a|2[/F]:  f(x) = −[F]a|x[/F] − 2.  x → −a/2⁻: f → 0⁻;  x → −∞: f → −2
  =>  Bild = (−2, 0)

=>  [B]W_f = (−∞, 0] ∪ (2, ∞).[/B]


(iii) Monotonie:

f'(x) = ( [F]a|x[/F] + 2 )' = −[F]a|x²[/F]   auf (−a/2, 0) ∪ (0, ∞)
f'(x) = ( −[F]a|x[/F] − 2 )' = +[F]a|x²[/F]   auf (−∞, −a/2)

Da a > 0 und x² > 0:
. (−∞, −a/2):  f'(x) > 0   =>  streng monoton steigend
. (−a/2, 0):   f'(x) < 0   =>  streng monoton fallend
. (0, ∞):      f'(x) < 0   =>  streng monoton fallend


(iv) Extrema:

Bei x = −a/2: f wechselt von steigend zu fallend
(links: f → 0⁻; bei x = −a/2: f = 0).
=>  Lokales Maximum bei x = −a/2, f(−a/2) = 0.

Globale Extrema:
. nach oben unbeschränkt (x → 0⁺: f → ∞)
. nach unten unbeschränkt (x → 0⁻: f → −∞)

=>  [B]Lokales Max bei x = −a/2, f = 0. Keine globalen Extrema.[/B]


~~Aufgabe 3~~

(i) f: R -> R diff'bar, f' stetig, f(0) = 0, f(1) = 2, f(2) = 1.

MWS auf [0, 1]:  ∃ c₁ ∈ (0, 1) mit
f'(c₁) = [F]f(1) − f(0)|1 − 0[/F] = 2 > 0.

MWS auf [1, 2]:  ∃ c₂ ∈ (1, 2) mit
f'(c₂) = [F]f(2) − f(1)|2 − 1[/F] = −1 < 0.

f' ist stetig, c₁ < c₂, und f'(c₁) > 0 > f'(c₂).
Nach dem Zwischenwertsatz existiert c ∈ (c₁, c₂) ⊂ (0, 2) mit

[B]f'(c) = 0.[/B]   q.e.d.


(ii) Verallgemeinerter MWS (Cauchy):

Schritt 1: g(a) ≠ g(b).
Wäre g(a) = g(b), so existiert nach Rolle ein ξ ∈ (a,b) mit
g'(ξ) = 0, Widerspruch zu g'(t) ≠ 0 auf (a, b).

Schritt 2: Definiere die Hilfsfunktion

φ(t) := f(t) − [F]f(b) − f(a)|g(b) − g(a)[/F] · ( g(t) − g(a) ).

φ ist stetig auf [a, b], diff'bar auf (a, b), und

φ(a) = f(a),
φ(b) = f(b) − ( f(b) − f(a) ) = f(a).

Also φ(a) = φ(b).  Nach Rolle: ∃ c ∈ (a, b) mit φ'(c) = 0.

φ'(t) = f'(t) − [F]f(b) − f(a)|g(b) − g(a)[/F] · g'(t).

Aus φ'(c) = 0 und g'(c) ≠ 0 folgt:

[B][F]f'(c)|g'(c)[/F] = [F]f(b) − f(a)|g(b) − g(a)[/F][/B]   q.e.d.


~~Aufgabe 4~~ (Leibniz-Regel)

Beweis durch vollständige Induktion über n.

Induktionsanfang (n = 1):
(f g)' = f' g + f g' = ( [F]1|0[/F] ) f' g + ( [F]1|1[/F] ) f g'.   ✓


Induktionsschritt (n -> n + 1):
Nach Induktionsvoraussetzung gilt

[F]d[U]n[/U]|dx[U]n[/U][/F] (f g) = [S]k=0|n[/S]  ( [F]n|k[/F] ) f[U](n−k)[/U] g[U](k)[/U].

Einmaliges Differenzieren:

[F]d[U]n+1[/U]|dx[U]n+1[/U][/F] (f g) = [S]k=0|n[/S] ( [F]n|k[/F] ) [ f[U](n−k+1)[/U] g[U](k)[/U] + f[U](n−k)[/U] g[U](k+1)[/U] ]
   = S₁ + S₂

mit
S₁ = [S]k=0|n[/S] ( [F]n|k[/F] ) f[U](n+1−k)[/U] g[U](k)[/U],
S₂ = [S]k=0|n[/S] ( [F]n|k[/F] ) f[U](n−k)[/U] g[U](k+1)[/U].

Indexverschiebung in S₂ (j = k + 1):
S₂ = [S]j=1|n+1[/S] ( [F]n|j−1[/F] ) f[U](n+1−j)[/U] g[U](j)[/U].

Zusammenfassen (gleiche Indexgrenzen):

S₁ + S₂ = ( [F]n|0[/F] ) f[U](n+1)[/U] g[U](0)[/U]
        + [S]k=1|n[/S]  [ ( [F]n|k[/F] ) + ( [F]n|k−1[/F] ) ]  f[U](n+1−k)[/U] g[U](k)[/U]
        + ( [F]n|n[/F] ) f[U](0)[/U] g[U](n+1)[/U].

Mit der Pascal-Rekursion ( [F]n|k[/F] ) + ( [F]n|k−1[/F] ) = ( [F]n+1|k[/F] )
und ( [F]n|0[/F] ) = ( [F]n+1|0[/F] ) = 1, ( [F]n|n[/F] ) = ( [F]n+1|n+1[/F] ) = 1:

[F]d[U]n+1[/U]|dx[U]n+1[/U][/F] (f g) = [S]k=0|n+1[/S] ( [F]n+1|k[/F] ) f[U](n+1−k)[/U] g[U](k)[/U].   ✓

Induktion abgeschlossen.   q.e.d.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung10_loesung.pdf')
    print('Wrote', out)
