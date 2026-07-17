"""Übungsblatt 13 (HMI 2) — Integration."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(i) I = [I]0|1[/I] x² · e[U]λx[/U] dx,  λ ∈ R.

Fall λ = 0:  I = [I]0|1[/I] x² dx = [F]1|3[/F].

Fall λ ≠ 0:  Zweimalige partielle Integration.

∫ x² e[U]λx[/U] dx:  u = x², dv = e[U]λx[/U] dx
                      => du = 2x dx, v = [F]1|λ[/F] e[U]λx[/U]

= [F]x²|λ[/F] e[U]λx[/U] − [F]2|λ[/F] ∫ x · e[U]λx[/U] dx.

Für ∫ x · e[U]λx[/U] dx:  u = x, dv = e[U]λx[/U] dx
= [F]x|λ[/F] e[U]λx[/U] − [F]1|λ[/F] ∫ e[U]λx[/U] dx
= [F]1|λ[/F] e[U]λx[/U] (x − [F]1|λ[/F]).

Zusammen (Stammfunktion):

F(x) = e[U]λx[/U] · [F]λ²x² − 2λx + 2|λ³[/F].

Auswertung:

I = F(1) − F(0) = [F]e[U]λ[/U] (λ² − 2λ + 2) − 2|λ³[/F].

=>  [B]I = [F]e[U]λ[/U] (λ² − 2λ + 2) − 2|λ³[/F]  (λ ≠ 0),  I = [F]1|3[/F] (λ = 0)[/B]


(ii) I = [I]0|π[/I] x · cos(3x) dx.

Partielle Integration:  u = x,  dv = cos(3x) dx
                          du = dx,  v = [F]1|3[/F] sin(3x).

I = [ [F]x|3[/F] sin(3x) ][D]0[/D][U]π[/U] − [F]1|3[/F] [I]0|π[/I] sin(3x) dx.

Erster Term: [F]π|3[/F] sin(3π) − 0 = 0.

Zweiter Term:
[I]0|π[/I] sin(3x) dx = [ −[F]1|3[/F] cos(3x) ][D]0[/D][U]π[/U]
                             = −[F]1|3[/F] (cos(3π) − cos(0))
                             = −[F]1|3[/F] (−1 − 1) = [F]2|3[/F].

Damit:  I = 0 − [F]1|3[/F] · [F]2|3[/F] = −[F]2|9[/F].

=>  [B]I = −[F]2|9[/F][/B]


(iii) I = [I]2|4[/I] [F]|x − 3||x²[/F] dx.

Fallunterscheidung bei x = 3:

. x ∈ [2, 3]:  |x − 3| = 3 − x
. x ∈ [3, 4]:  |x − 3| = x − 3


Teil 1:  I₁ = [I]2|3[/I] [F]3 − x|x²[/F] dx = [I]2|3[/I] ([F]3|x²[/F] − [F]1|x[/F]) dx

     = [ −[F]3|x[/F] − ln|x| ][D]2[/D][U]3[/U]
     = (−1 − ln 3) − (−[F]3|2[/F] − ln 2)
     = [F]1|2[/F] + ln([F]2|3[/F]).


Teil 2:  I₂ = [I]3|4[/I] [F]x − 3|x²[/F] dx = [I]3|4[/I] ([F]1|x[/F] − [F]3|x²[/F]) dx

     = [ ln|x| + [F]3|x[/F] ][D]3[/D][U]4[/U]
     = (ln 4 + [F]3|4[/F]) − (ln 3 + 1)
     = ln([F]4|3[/F]) − [F]1|4[/F].


Summe:  I = I₁ + I₂ = [F]1|2[/F] + ln([F]2|3[/F]) + ln([F]4|3[/F]) − [F]1|4[/F]
                    = [F]1|4[/F] + ln([F]2|3[/F] · [F]4|3[/F])
                    = [F]1|4[/F] + ln([F]8|9[/F]).

=>  [B]I = [F]1|4[/F] + ln([F]8|9[/F])[/B]


~~Aufgabe 2~~

(i) I = [I]−1|1[/I] e[U]a(x⁴ − 2x²)[/U] (x³ − x) dx.

Symmetriebetrachtung:

. h(x) := x⁴ − 2x² ist eine GERADE Funktion (nur gerade Potenzen).
  => e[U]a·h(x)[/U] ist ebenfalls gerade.
. g(x) := x³ − x ist eine UNGERADE Funktion.

Produkt gerade × ungerade = UNGERADE.
Das Integral einer ungeraden Funktion über [−1, 1] verschwindet:

=>  [B]I = 0.[/B]


(ii) Flächeninhalt:  A = [I]−1|1[/I] |f(x)| dx  mit  f(x) = e[U]a(x⁴−2x²)[/U] (x³ − x).

Vorzeichen von x³ − x = x(x − 1)(x + 1):
. x ∈ (−1, 0):  x < 0, x² − 1 < 0  =>  x³ − x > 0
. x ∈ (0, 1):   x > 0, x² − 1 < 0  =>  x³ − x < 0

Da e[U]a·h(x)[/U] > 0, hat f dasselbe Vorzeichen wie (x³ − x).

Aus der Symmetrie (Substitution u = −x) folgt:

A = 2 · [I]−1|0[/I] e[U]a(x⁴−2x²)[/U] (x³ − x) dx.


Substitution u = x⁴ − 2x²:
du = (4x³ − 4x) dx = 4(x³ − x) dx
=>  (x³ − x) dx = [F]du|4[/F].

∫ e[U]a(x⁴−2x²)[/U] (x³ − x) dx = [F]1|4[/F] ∫ e[U]a·u[/U] du = [F]1|4a[/F] e[U]a(x⁴−2x²)[/U] + C.

Auswertung von x = −1 bis x = 0:

x = 0:   [F]1|4a[/F] · e[U]0[/U] = [F]1|4a[/F].
x = −1:  [F]1|4a[/F] · e[U]a(1 − 2)[/U] = [F]1|4a[/F] · e[U]−a[/U].

[I]−1|0[/I] ... dx = [F]1 − e[U]−a[/U]|4a[/F].

Damit:  A = 2 · [F]1 − e[U]−a[/U]|4a[/F] = [F]1 − e[U]−a[/U]|2a[/F].

=>  [B]A = [F]1 − e[U]−a[/U]|2a[/F][/B]


~~Aufgabe 3~~

y = [F]2k|k · e[U]x[/U] + 1[/F],  x ≥ −ln(k),  k > 0.

Flächeninhalt (uneigentliches Integral):

A = [I]−ln(k)|∞[/I] [F]2k|k · e[U]x[/U] + 1[/F] dx.


Substitution:  t = e[U]x[/U],  dt = e[U]x[/U] dx = t · dx
=>  dx = [F]dt|t[/F].

Grenzen:
. x = −ln(k)  =>  t = e[U]−ln(k)[/U] = [F]1|k[/F]
. x -> ∞      =>  t -> ∞

Damit:

A = [I]1/k|∞[/I] [F]2k|k · t + 1[/F] · [F]dt|t[/F] = [I]1/k|∞[/I] [F]2k|t (kt + 1)[/F] dt.


Partialbruchzerlegung:

[F]2k|t (kt + 1)[/F] = [F]A|t[/F] + [F]B|kt + 1[/F]

=>  2k = A(kt + 1) + B · t.

Setze t = 0:      2k = A  =>  A = 2k.
Setze t = −1/k:   2k = B · (−[F]1|k[/F])  =>  B = −2k².

=>  [F]2k|t(kt+1)[/F] = [F]2k|t[/F] − [F]2k²|kt+1[/F].


Integration:

A = [I]1/k|∞[/I] ( [F]2k|t[/F] − [F]2k²|kt+1[/F] ) dt

  = [ 2k · ln|t| − 2k · ln|kt + 1| ][D]1/k[/D][U]∞[/U]

  = [ 2k · ln [F]t|kt + 1[/F] ][D]1/k[/D][U]∞[/U].


Grenzübergang t -> ∞:  [F]t|kt + 1[/F] -> [F]1|k[/F]
=>  2k · ln [F]1|k[/F] = −2k · ln(k).

Bei t = [F]1|k[/F]:  [F]t|kt + 1[/F] = [F]1/k|k · 1/k + 1[/F] = [F]1/k|2[/F] = [F]1|2k[/F]
=>  2k · ln [F]1|2k[/F] = −2k · ln(2k).


Damit:

A = −2k · ln(k) − (−2k · ln(2k))
  = 2k · (ln(2k) − ln(k))
  = 2k · ln([F]2k|k[/F])
  = 2k · ln(2).

=>  [B]A = 2k · ln(2)[/B]  — endlich!


Bemerkung: Obwohl die Fläche sich bis in die Unendliche erstreckt,
ist ihr Inhalt endlich, da die Funktion für x -> ∞ hinreichend
schnell abfällt: y ~ [F]2|e[U]x[/U][/F] -> 0.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung13_loesung.pdf')
    print('Wrote', out)
