"""Übungsblatt 6 (HMI 2) — Lösung. Einfaches Deutsch, gelegentliche Korrekturen."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(i) Gegeben sind v₁ = (2, 0, −2)ᵀ, v₂ = (2, 1, 0)ᵀ, v₃ = (1, 1, 2)ᵀ ∈ R³.

3 Vektoren in R³ bilden eine Basis  <=>  sie sind linear unabhängig
<=>  det(v₁, v₂, v₃) ≠ 0.

Wir berechnen die Determinante:

det(v₁, v₂, v₃) = det [M]2,2,1;0,1,1;−2,0,2[/M]

Entwicklung nach der 1. Spalte:
= 2 * det [M]1,1;0,2[/M] − 0 * (..) + (−2) * det [M]2,1;1,1[/M]
= 2 * (1*2 − 1*0) − 2 * (2*1 − 1*1)
= 2 * 2 − 2 * 1
= 4 − 2 = 2  ≠  0  ✓

=> (v₁, v₂, v₃) sind l.u., also eine Basis von R³.   q.e.d.


(ii) Die Orientierung wird durch das Vorzeichen
der Determinante bestimmt:

det(v₁, v₂, v₃) = 2 > 0

=> (v₁, v₂, v₃) hat positive Orientierung
(d.h. rechtshändiges System).


~~Aufgabe 2~~

(i) A ist orthogonal genau dann, wenn AᵀA = I₂.

Mit A = c * [M]3,−4;4,d[/M], also Aᵀ = c * [M]3,4;−4,d[/M], gilt:

AᵀA = c² * [M]9+16, 12−4d; 12−4d, 16+d²[/M]
    = c² * [M]25, 4d−12; 4d−12, 16+d²[/M]   ≠? I₂

Komponentenweiser Vergleich:
. (1,1):  25c² = 1   =>  c² = [F]1|25[/F]   =>  c = ± [F]1|5[/F]
. (1,2):  c²(4d − 12) = 0   =>  4d = 12   =>  d = 3
. (2,2):  c²(16 + d²) = 1   =>  c²·25 = 1  ✓ (konsistent)

Also: [B]c = ± [F]1|5[/F],   d = 3[/B]


(ii) Mit cos(π) = −1 und sin(π) = 0 ergibt sich:

B_π = [M]cos(π),−sin(π),0; sin(π),cos(π),0; 0,0,1[/M] = [M]−1,0,0; 0,−1,0; 0,0,1[/M]

Interpretation: B_π ist eine Drehung um 180° um die z-Achse,
also eine Punktspiegelung in der xy-Ebene.
(Die z-Komponente bleibt unverändert.)

Orthogonalität: B_π ist diagonal mit reellen Einträgen,
also gilt (B_π)ᵀ = B_π (symmetrisch). Dann:

B_π * B_π = diag((−1)², (−1)², 1²) = diag(1, 1, 1) = I₃   ✓

=>  B_π ist orthogonal.


~~Aufgabe 3~~

Sei L: V -> W eine lineare Abbildung.

(i) Wir zeigen: Kern(L) ⊂ V und Bild(L) ⊂ W sind Unterräume.

Kern(L) := ( v ∈ V : L(v) = 0_W ).

. 0_V ∈ Kern(L), denn L(0_V) = 0_W  (folgt aus L linear).
. Seien u, v ∈ Kern(L). Dann:
  L(u + v) = L(u) + L(v) = 0 + 0 = 0   =>  u + v ∈ Kern(L).
. Seien v ∈ Kern(L), α ∈ R. Dann:
  L(α * v) = α * L(v) = α * 0 = 0   =>  α * v ∈ Kern(L).

=> Kern(L) ist Unterraum von V.   ✓

Bild(L) := ( L(v) : v ∈ V ) ⊂ W.

. 0_W = L(0_V) ∈ Bild(L).
. Seien w₁ = L(u), w₂ = L(v) ∈ Bild(L). Dann:
  w₁ + w₂ = L(u) + L(v) = L(u + v) ∈ Bild(L).
. Sei w = L(v) ∈ Bild(L), α ∈ R. Dann:
  α * w = α * L(v) = L(α * v) ∈ Bild(L).

=> Bild(L) ist Unterraum von W.   q.e.d.


(ii) Behauptung: L ist injektiv  <=>  Kern(L) = (0).

"=>" (Injektivität =>  Kern trivial):
   Sei L injektiv, v ∈ Kern(L).
   Dann L(v) = 0 = L(0_V).
   Aus der Injektivität von L folgt v = 0_V.
   Also Kern(L) ⊂ (0), und 0 ∈ Kern (siehe (i)).
   Damit Kern(L) = (0).

"<=" (Kern trivial =>  Injektivität):
   Sei Kern(L) = (0). Seien u, v ∈ V mit L(u) = L(v).
   Aus Linearität: L(u − v) = L(u) − L(v) = 0,
   also u − v ∈ Kern(L) = (0), d.h. u − v = 0,
   und somit u = v. =>  L injektiv.   q.e.d.


~~Aufgabe 4~~

Gegeben L: Π₂ -> Π₁,    a₂x² + a₁x + a₀  ⟼  2a₂x + a₁.
(Dies ist gerade die Ableitung [F]d|dx[/F].)

(i) Surjektivität:
Sei q(x) = bx + c ∈ Π₁ beliebig vorgegeben.
Wir suchen p(x) = a₂x² + a₁x + a₀ ∈ Π₂ mit L(p) = q.

Setze a₂ = [F]b|2[/F],  a₁ = c,  a₀ ∈ R beliebig. Dann:

L(p) = 2 * [F]b|2[/F] * x + c = bx + c = q(x)   ✓

=>  Jedes q ∈ Π₁ besitzt ein Urbild, also ist L surjektiv,
und es gilt Bild(L) = Π₁.

[B]rg(L) = dim(Bild(L)) = dim(Π₁) = 2[/B]


(ii) Bestimmung des Kerns:

p(x) = a₂x² + a₁x + a₀ ∈ Kern(L)
<=>  L(p)(x) = 2a₂x + a₁ = 0   für alle x ∈ R
<=>  Koeffizientenvergleich: 2a₂ = 0 und a₁ = 0
<=>  a₂ = 0 und a₁ = 0;  a₀ ∈ R bleibt frei.

=>  Kern(L) = ( a₀ : a₀ ∈ R ) = span(1) = Π₀.
    dim(Kern(L)) = 1.

Verifikation der Dimensionsformel:
dim(Π₂) = 3,  dim(Kern(L)) = 1,  rg(L) = 2.

dim(Π₂) = 3 = 1 + 2 = dim(Kern(L)) + rg(L)   ✓


(iii) Da Kern(L) = Π₀ ≠ (0), folgt: L ist nicht injektiv.

Interpretation: L bildet jedes Polynom auf seine Ableitung
[F]d|dx[/F] ab.  Konstanten verschwinden beim Ableiten —
daher liegt jedes konstante Polynom im Kern.
Zwei Polynome, die sich nur um eine Konstante a₀ unterscheiden,
haben dieselbe Ableitung und werden auf dasselbe Bild geschickt.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung6_loesung.pdf')
    print('Wrote', out)
