"""Übungsblatt 7 (HMI 2) — Lösung."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(i) f: R³ -> R², (x₁, x₂, x₃) ↦ (x₁ − 2x₂, x₂ + 3x₁)ᵀ.

Seien u, v ∈ R³, α, β ∈ R. Dann:

f(αu + βv) = ((αu₁+βv₁) − 2(αu₂+βv₂), (αu₂+βv₂) + 3(αu₁+βv₁))ᵀ
           = (α(u₁−2u₂) + β(v₁−2v₂),  α(u₂+3u₁) + β(v₂+3v₁))ᵀ
           = α f(u) + β f(v)   ✓

=> [B]f ist linear.[/B]


(ii) g: Rⁿ -> R, x ↦ xᵀAx (quadratische Form).

Für α ∈ R gilt: g(αx) = (αx)ᵀA(αx) = α² · xᵀAx = α² g(x).

Eine lineare Abbildung müsste g(αx) = α g(x) erfüllen.
Wähle z.B. A = I, x = e₁, α = 2:
g(2x) = 4 ≠ 2 = 2g(x).

=> [B]g ist im Allgemeinen nicht linear.[/B]


(iii) h: R² -> R, (x₁, x₂) ↦ det(AB⁻¹).

Es gilt det(AB⁻¹) = [F]det(A)|det(B)[/F].

Berechnung der Determinanten (Entwicklung nach Spalte 2):

det(A) = det [M]x₁,0,−1; 0,x₂,0; 1,0,x₁[/M]
       = x₂ * det [M]x₁,−1; 1,x₁[/M]
       = x₂ (x₁² + 1).

det(B) = det [M]x₁,0,−1; 0,1,0; 1,0,x₁[/M]
       = 1 * det [M]x₁,−1; 1,x₁[/M]
       = x₁² + 1.

Damit:

h(x₁, x₂) = [F]x₂(x₁² + 1)|x₁² + 1[/F] = x₂.

Da x₁² + 1 > 0 für alle x₁ ∈ R, ist B stets invertierbar, und h ist
wohldefiniert. Die Abbildung h(x₁, x₂) = x₂ ist die Projektion auf
die 2. Komponente:

h(αu + βv) = αu₂ + βv₂ = α h(u) + β h(v).   ✓

=> [B]h ist linear.[/B]


~~Aufgabe 2~~

L: R² -> R²,  L(x₁, x₂) = (x₁ + 3x₂, 2x₁ − x₂)ᵀ.

Standardbasis E = (e⁽¹⁾, e⁽²⁾),
neue Basis F = (f⁽¹⁾, f⁽²⁾) mit f⁽¹⁾ = e⁽¹⁾ + e⁽²⁾, f⁽²⁾ = 2e⁽¹⁾ + e⁽²⁾.

(1) A^E_E (Eingabe E, Ausgabe E):

L(e⁽¹⁾) = (1, 2)ᵀ,   L(e⁽²⁾) = (3, −1)ᵀ.

=> A^E_E = [M]1,3; 2,−1[/M]


(2) A^E_F (Eingabe E, Ausgabe F):

Wir schreiben L(e⁽¹⁾), L(e⁽²⁾) als Linearkomb. der f⁽ⁱ⁾.

L(e⁽¹⁾) = (1, 2)ᵀ = α f⁽¹⁾ + β f⁽²⁾ = (α + 2β,  α + β)ᵀ
=> α + 2β = 1,  α + β = 2  =>  β = −1, α = 3.

L(e⁽²⁾) = (3, −1)ᵀ = α f⁽¹⁾ + β f⁽²⁾
=> α + 2β = 3,  α + β = −1  =>  β = 4, α = −5.

=> A^E_F = [M]3,−5; −1,4[/M]


(3) A^F_F (Eingabe F, Ausgabe F):

L(f⁽¹⁾) = L(1, 1) = (1+3, 2−1)ᵀ = (4, 1)ᵀ.
L(f⁽²⁾) = L(2, 1) = (2+3, 4−1)ᵀ = (5, 3)ᵀ.

(4, 1)ᵀ = α f⁽¹⁾ + β f⁽²⁾ => α+2β=4, α+β=1 => β=3, α=−2.
(5, 3)ᵀ = α f⁽¹⁾ + β f⁽²⁾ => α+2β=5, α+β=3 => β=2, α=1.

=> A^F_F = [M]−2,1; 3,2[/M]


~~Aufgabe 3~~

(i) Seien u, v ∈ V₁ und α, β ∈ R. Aus der Linearität von L₁ und L₂:

(L₂ ∘ L₁)(αu + βv) = L₂(L₁(αu + βv))
                    = L₂(α L₁(u) + β L₁(v))      (L₁ linear)
                    = α L₂(L₁(u)) + β L₂(L₁(v))   (L₂ linear)
                    = α (L₂∘L₁)(u) + β (L₂∘L₁)(v).

=> L₂ ∘ L₁ ist linear.   q.e.d.


(ii) Sei x ∈ V₁ mit Koordinaten [x]_B₁ bzgl. B₁.
Nach Definition der darstellenden Matrix gilt:

[L₁(x)]_B₂ = A * [x]_B₁,
[L₂(y)]_B₃ = B * [y]_B₂   für y ∈ V₂.

Setze y = L₁(x) ∈ V₂. Dann:

[L₂(L₁(x))]_B₃ = B * [L₁(x)]_B₂ = B * (A * [x]_B₁) = (BA) * [x]_B₁.

Da dies für alle x ∈ V₁ gilt und die darstellende Matrix eindeutig
bestimmt ist, folgt:

A^B₁_B₃ = BA.   q.e.d.


~~Aufgabe 4~~

L₁: R² -> R³,   L₁(x₁, x₂) = (x₂, x₁, 2x₁ − x₂)ᵀ.
L₂: R³ -> R,   L₂(y₁, y₂, y₃) = y₂ + y₃ − y₁.

(i) Darstellende Matrizen bzgl. Standardbasen:

L₁(e⁽¹⁾) = (0, 1, 2)ᵀ,   L₁(e⁽²⁾) = (1, 0, −1)ᵀ.

=> A_L₁ = [M]0,1; 1,0; 2,−1[/M]  ∈ R^(3*2)

L₂(e⁽¹⁾) = −1,  L₂(e⁽²⁾) = 1,  L₂(e⁽³⁾) = 1.

=> A_L₂ = [M]−1,1,1[/M]  ∈ R^(1*3)

Komposition L₂ ∘ L₁:
A_(L₂∘L₁) = A_L₂ * A_L₁
         = [M]−1,1,1[/M] * [M]0,1; 1,0; 2,−1[/M]
         = [M]0+1+2, −1+0−1[/M]
         = [M]3, −2[/M]

Probe: (L₂∘L₁)(x₁, x₂) = L₂(x₂, x₁, 2x₁−x₂)
                       = x₁ + (2x₁−x₂) − x₂
                       = 3x₁ − 2x₂.   ✓


(ii) Kern(L₁):  L₁(x₁, x₂) = 0  <=>  x₂ = 0, x₁ = 0, 2x₁−x₂ = 0
<=>  x₁ = x₂ = 0.

=> Kern(L₁) = (0).  Basis: ∅, dim(Kern(L₁)) = 0.

Bild(L₁) = span(L₁(e⁽¹⁾), L₁(e⁽²⁾)) = span((0,1,2)ᵀ, (1,0,−1)ᵀ).

Die beiden Vektoren sind linear unabhängig (keiner ist Vielfaches
des anderen).

=> Basis von Bild(L₁): ( (0, 1, 2)ᵀ, (1, 0, −1)ᵀ ),  dim = 2.


Rangsatz: dim(R²) = dim(Kern(L₁)) + dim(Bild(L₁))

           2     =       0       +       2     ✓
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung7_loesung.pdf')
    print('Wrote', out)
