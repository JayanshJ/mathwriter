"""Übungsblatt 9 (HMI 2) — Differentiation."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(i) f: [0, ∞) -> R, f(x) = x·√x = x^(3/2).

Für x > 0 ist f Komposition / Produkt diff'barer Funktionen,
also f'(x) = [F]3|2[/F] · x^(1/2) = [F]3|2[/F] · √x.

Differenzierbarkeit an x = 0 mit Differenzenquotient:

lim[D]h→0⁺[/D] [F]f(0+h) − f(0)|h[/F]
        = lim[D]h→0⁺[/D] [F]h · √h|h[/F]
        = lim[D]h→0⁺[/D] √h
        = 0.

=>  f'(0) = 0  existiert. [B]f ist auf [0, ∞) differenzierbar.[/B]


(ii) g(x) = [F]a|x − b[/F],   x₀ ∈ R \\ (b).

g'(x₀) = lim[D]h→0[/D] [F]g(x₀+h) − g(x₀)|h[/F]

= lim[D]h→0[/D] [F][F]a|x₀+h−b[/F] − [F]a|x₀−b[/F]|h[/F]

= lim[D]h→0[/D] [F]a(x₀−b) − a(x₀+h−b)|h(x₀+h−b)(x₀−b)[/F]

= lim[D]h→0[/D] [F]−ah|h(x₀+h−b)(x₀−b)[/F]

= lim[D]h→0[/D] [F]−a|(x₀+h−b)(x₀−b)[/F]

= [F]−a|(x₀ − b)²[/F].

=>  [B]g'(x₀) = −a / (x₀ − b)²[/B]


(iii) h(x) = x^x,  für x > 0.

Logarithmisches Ableiten:
ln(h(x)) = x · ln(x).

Ableiten beider Seiten:
[F]h'(x)|h(x)[/F] = ln(x) + x · [F]1|x[/F] = ln(x) + 1.

=>  [B]h'(x) = x^x · (ln(x) + 1)[/B]


(iv) k(x) = a^(x²),  a > 0 fest.

Schreibe a^(x²) = e^(x² · ln(a)). Kettenregel:

k'(x) = e^(x² · ln(a)) · (x² · ln(a))'
      = a^(x²) · 2x · ln(a).

=>  [B]k'(x) = 2x · ln(a) · a^(x²)[/B]


~~Aufgabe 2~~

s_A(t) = 20 − t + 9t² − [F]1|10[/F] t³
s_B(t) = 5t + 50.

(i) Differenzieren:

s_A'(t) = −1 + 18t − [F]3|10[/F] t²
s_B'(t) = 5.


(ii) Zum Zeitpunkt t = 1:

Weg:
s_A(1) = 20 − 1 + 9 − 0,1 = 27,9 km
s_B(1) = 5 + 50 = 55 km

Geschwindigkeit:
s_A'(1) = −1 + 18 − 0,3 = 16,7 km/h
s_B'(1) = 5 km/h


(iii) Gleiche Geschwindigkeit:  s_A'(t) = s_B'(t)

−1 + 18t − [F]3|10[/F] t² = 5
=>  [F]3|10[/F] t² − 18t + 6 = 0
=>  t² − 60t + 20 = 0

t_(1,2) = [F]60 ± √(3600 − 80)|2[/F] = [F]60 ± √3520|2[/F] = 30 ± √880.

Mit √880 ≈ 29,665:
t₁ ≈ 0,335 h   (≈ 20 min)
t₂ ≈ 59,665 h.

Nur t₁ ist physikalisch sinnvoll (kurze Zeit nach Start).


~~Aufgabe 3~~

f: (0, ∞) -> R,   f(x) = [F]sin(x)|√x[/F] = sin(x) · x^(−1/2).

(i) Produktregel:

f'(x) = cos(x) · x^(−1/2) + sin(x) · (−[F]1|2[/F]) · x^(−3/2)

     = [F]cos(x)|√x[/F] − [F]sin(x)|2x^(3/2)[/F].

f''(x): Differenziere f'(x) nochmals (Produktregel, term für term):

d/dx [cos(x) · x^(−1/2)] = −sin(x)·x^(−1/2) + cos(x)·(−[F]1|2[/F])·x^(−3/2)
                        = −[F]sin(x)|√x[/F] − [F]cos(x)|2x^(3/2)[/F].

d/dx [−[F]1|2[/F] sin(x) · x^(−3/2)] = −[F]1|2[/F]·cos(x)·x^(−3/2) − [F]1|2[/F]·sin(x)·(−[F]3|2[/F])·x^(−5/2)
                                     = −[F]cos(x)|2x^(3/2)[/F] + [F]3 sin(x)|4 x^(5/2)[/F].

Zusammen:

f''(x) = −[F]sin(x)|√x[/F] − [F]cos(x)|x^(3/2)[/F] + [F]3 sin(x)|4 x^(5/2)[/F].


(ii) Bessel'sche DGL — wir zeigen:

f''(x) + [F]1|x[/F] f'(x) + (1 − [F]1|4x²[/F]) f(x) = 0.

Schritt 1: [F]1|x[/F] f'(x) = [F]cos(x)|x^(3/2)[/F] − [F]sin(x)|2 x^(5/2)[/F].

Schritt 2: (1 − [F]1|4x²[/F]) f(x) = [F]sin(x)|√x[/F] − [F]sin(x)|4 x^(5/2)[/F].

Summe (sortiert nach Termen):

. [F]sin(x)|√x[/F] :    − 1 + 1 = 0   ✓
. [F]cos(x)|x^(3/2)[/F] :    − 1 + 1 = 0   ✓
. [F]sin(x)|x^(5/2)[/F] :    [F]3|4[/F] − [F]1|2[/F] − [F]1|4[/F] = 0   ✓

=>  Alle Terme heben sich auf, also:

f''(x) + [F]1|x[/F] f'(x) + (1 − [F]1|4x²[/F]) f(x) = 0.   q.e.d.


~~Aufgabe 4~~ (Quotientenregel)

Seien f, g auf I diff'bar, g(x₀) ≠ 0. Da g diff'bar => g stetig,
also g(x₀+h) → g(x₀) ≠ 0 für h → 0;
insbesondere existiert eine Umgebung von x₀, in der g ≠ 0.

Differenzenquotient von f/g:

[F]([F]f|g[/F])(x₀+h) − ([F]f|g[/F])(x₀)|h[/F]
   = [F]f(x₀+h) g(x₀) − f(x₀) g(x₀+h)|h · g(x₀+h) · g(x₀)[/F].

Wir addieren und subtrahieren f(x₀) g(x₀) im Zähler:

Zähler = [ f(x₀+h) − f(x₀) ] · g(x₀) − f(x₀) · [ g(x₀+h) − g(x₀) ].

Damit:

[F]([F]f|g[/F])(x₀+h) − ([F]f|g[/F])(x₀)|h[/F]
 = [F]([F]f(x₀+h) − f(x₀)|h[/F]) · g(x₀) − f(x₀) · ([F]g(x₀+h) − g(x₀)|h[/F])|g(x₀+h) · g(x₀)[/F].

Grenzübergang h → 0:

. [F]f(x₀+h) − f(x₀)|h[/F]  ->  f'(x₀)
. [F]g(x₀+h) − g(x₀)|h[/F]  ->  g'(x₀)
. g(x₀+h)  ->  g(x₀)         (g stetig)

=>  ([F]f|g[/F])'(x₀) = [F]f'(x₀) g(x₀) − f(x₀) g'(x₀)|g²(x₀)[/F].   q.e.d.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung9_loesung.pdf')
    print('Wrote', out)
