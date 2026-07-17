"""Übungsblatt 8 (HMI 2) — Lösung."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

L: R³ -> R³,  L(x₁, x₂, x₃) = (x₁+x₂,  x₂+x₃,  x₃+x₁)ᵀ.

Standardbasis E = (e⁽¹⁾, e⁽²⁾, e⁽³⁾).

(1) A^E_E:  Spalten sind L(e⁽ⁱ⁾):

L(e⁽¹⁾) = (1, 0, 1)ᵀ
L(e⁽²⁾) = (1, 1, 0)ᵀ
L(e⁽³⁾) = (0, 1, 1)ᵀ

=> A^E_E = [M]1,1,0; 0,1,1; 1,0,1[/M]


(2) Bestimmung der Basis F (Drehung um 45° gegen den Uhrzeigersinn
um die x₃-Achse).

Drehmatrix R_45 = [M]cos45°,−sin45°,0; sin45°,cos45°,0; 0,0,1[/M]
                = [F]1|[R]2[/R][/F] * [M]1,−1,0; 1,1,0; 0,0,[R]2[/R][/M]

Die neuen Basisvektoren sind die Spalten von R_45:

f⁽¹⁾ = [F]1|[R]2[/R][/F] (1, 1, 0)ᵀ
f⁽²⁾ = [F]1|[R]2[/R][/F] (−1, 1, 0)ᵀ
f⁽³⁾ = (0, 0, 1)ᵀ

F = (f⁽¹⁾, f⁽²⁾, f⁽³⁾) ist Orthonormalbasis  =>  R_45⁻¹ = R_45ᵀ.


(3) A^F_F:  Basiswechselformel A^F_F = R⁻¹ A^E_E R = Rᵀ A^E_E R.

Berechne zunächst M := A^E_E * R_45:

A^E_E R = [M]1,1,0; 0,1,1; 1,0,1[/M] * [F]1|[R]2[/R][/F] [M]1,−1,0; 1,1,0; 0,0,[R]2[/R][/M]

Spaltenweise (Faktor [F]1|[R]2[/R][/F] vorgezogen):
M·col1 = (1+1, 0+1, 1+0)ᵀ = (2, 1, 1)ᵀ
M·col2 = (−1+1, 0+1, −1+0)ᵀ = (0, 1, −1)ᵀ
M·col3 = (0, [R]2[/R], [R]2[/R])ᵀ

=> M = [F]1|[R]2[/R][/F] [M]2,0,0; 1,1,[R]2[/R]; 1,−1,[R]2[/R][/M]

Nun Rᵀ * M:

A^F_F = [F]1|[R]2[/R][/F] [M]1,1,0; −1,1,0; 0,0,[R]2[/R][/M] * [F]1|[R]2[/R][/F] [M]2,0,0; 1,1,[R]2[/R]; 1,−1,[R]2[/R][/M]

      = [F]1|2[/F] [M]2+1, 0+1, [R]2[/R]; −2+1, 0+1, [R]2[/R]; [R]2[/R], −[R]2[/R], 2[/M]

=> [B]A^F_F = [F]1|2[/F] [M]3, 1, [R]2[/R]; −1, 1, [R]2[/R]; [R]2[/R], −[R]2[/R], 2[/M][/B]


~~Aufgabe 2~~

f: [−4, 1] -> R,  f(x) = [R]x² + 1[/R].

f ist auf [−4, 1] differenzierbar mit:

f'(x) = [F]x|[R]x² + 1[/R][/F]

|f'(x)| = [F]|x| | [R]x² + 1[/R][/F] ≤ [F]|x| | |x|[/F] = 1   für x ≠ 0.

Maximum von |f'| auf [−4, 1] wird an x = −4 angenommen:

|f'(−4)| = [F]4|[R]17[/R][/F]  ≈ 0.97.

Nach dem Mittelwertsatz gilt für alle x, y ∈ [−4, 1]:

|f(x) − f(y)| = |f'(ξ)| * |x − y| ≤ L * |x − y|

mit L = [F]4|[R]17[/R][/F].

=> [B]f ist Lipschitz-stetig mit L = [F]4|[R]17[/R][/F].[/B]


~~Aufgabe 3~~

(i) f(x) = [F]x²−1|x−1[/F] für x ≠ 1,  f(1) = 1.

Für x ≠ 1 gilt:  [F]x²−1|x−1[/F] = [F](x−1)(x+1)|x−1[/F] = x + 1.

Also f(x) = x + 1 für x ≠ 1.

lim_(x→1) f(x) = 1 + 1 = 2,   aber  f(1) = 1.

Da 2 ≠ 1, ist f an der Stelle x = 1 nicht stetig.

=> [B]f ist nicht stetig auf ganz R.[/B]

(Auf R \ ( 1 ) ist f als Polynom x+1 stetig.)


(ii) Übergänge x = 1 und x = 2 prüfen.

An x = 1:  von links f(1) = 1,  von rechts lim = α * 1 − 2 = α − 2.
Stetigkeit:  1 = α − 2   =>   α = 3.

An x = 2:  von links f(2) = 3 * 2 − 2 = 4,  von rechts lim = β * e².
Stetigkeit:  4 = β e²   =>   β = [F]4|e²[/F] = 4 * e⁻².

=> [B]α = 3,   β = [F]4|e²[/F][/B]


~~Aufgabe 4~~

(i) f(x) = 3x⁴ + 13x³ − 16x² − 26x + 20.

f ist als Polynom stetig auf R, insbesondere auf [0, 1].

f(0) = 20 > 0
f(1) = 3 + 13 − 16 − 26 + 20 = −6 < 0

Da f(0) und f(1) verschiedenes Vorzeichen haben, folgt nach dem
Zwischenwertsatz (Bolzano):

=> ∃ x₀ ∈ (0, 1) mit f(x₀) = 0.   q.e.d.


(ii) Sei f: [0, 1] -> R stetig mit f(0) = f(1) = 0 und f(x) > 0 ∀ x ∈ (0, 1).
Sei c ∈ (0, 1).

Idee: Wir betrachten die Hilfsfunktion

g(x) := f(x + c) − f(x),   x ∈ [0, 1 − c].

g ist stetig (Differenz stetiger Funktionen).

Auswertung an den Randpunkten:

g(0) = f(c) − f(0) = f(c) − 0 = f(c) > 0    (denn c ∈ (0, 1))

g(1−c) = f(1) − f(1−c) = 0 − f(1−c) = −f(1−c) < 0
                                       (denn 1−c ∈ (0, 1))

g hat also unterschiedliche Vorzeichen an 0 und (1−c).
Nach dem Zwischenwertsatz existiert x ∈ (0, 1−c) mit g(x) = 0,
d.h.

[B]f(x) = f(x + c).[/B]   q.e.d.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung8_loesung.pdf')
    print('Wrote', out)
