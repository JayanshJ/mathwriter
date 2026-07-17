"""Render the Übungsblatt 5 (HMI 2) solution in Jayansh's handwriting style."""
from render import render_to_pdf

SOLUTION = """~~Aufgabe 1~~

(i) A ist invertierbar wenn det(A) =/= 0

A = [M]1,2,0;0,1,4;2,3,a[/M]

det(A) = 1(a − 12) − 2(0 − 8) + 0 = a + 4

A ist invertierbar für alle a =/= −4

(ii) a = −1
det(A)|ₐ₌₋₁ = a + 4 = −1 + 4 = 3

und xᵢ = [F]det(Aᵢ)|det(A)[/F]

det(A₁) = det [M]2,2,0;1,1,4;0,3,−1[/M] = 2(−1 − 12) − 2(−1 − 0) = −24

det(A₂) = det [M]1,2,0;0,1,4;2,0,−1[/M] = 15

det(A₃) = det [M]1,2,2;0,1,1;2,3,0[/M] = −3 + 4 − 4 = −3

x₁ = [F]−24|3[/F] = −8,    x₂ = [F]15|3[/F] = 5,    x₃ = [F]−3|3[/F] = −1


~~Aufgabe 2~~

(i) Für Orthogonal, AᵀA = I

A = c[M]3,−4;4,d[/M],   Aᵀ = c[M]3,4;−4,d[/M]

AAᵀ = [M]9c²+16c²,12c²−4c²d;12c²−4c²d,16c²+c²d²[/M] = [M]1,0;0,1[/M]

=> 12c² − 4c²d = 0        25c² = 1
   12 = 4d                c² = [F]1|25[/F]
   [B]d = 3[/B]            [B]c = ± [F]1|5[/F][/B]

(ii) B ist unitär wenn B̄ᵀB = I

B̄ᵀ = [M]−1,1−2i;2−i,−i[/M]

B̄ᵀB = [M]−1,1−2i;2−i,−i[/M] [M]−1,2+i;1+2i,i[/M] = [M]4,−2−i+i−2(−1);−(2−i)−i(1+2i),5+1[/M]

  = [M]4,0;0,6[/M] =/= [M]1,0;0,1[/M]    Also nicht unitär


~~Aufgabe 3~~

det(Aₙ) = 1 − [S]k=2|n[/S] bₖcₖ

Induktionsanfang (n = 2):

A₂ = [M]1,b₂;c₂,1[/M]  =>  det(A₂) = 1 − b₂c₂ = 1 − [S]k=2|2[/S] bₖcₖ    q.e.d.


~~Aufgabe 4~~

A = [M]a,b;c,d[/M],   Sp = a + d,   det = ad − bc

. (1,1): a² + bc − a(a + d) + (ad − bc) = 0
. (1,2): b(a + d) − b(a + d) = 0
. (2,1): analog = 0
. (2,2): bc + d² − d(a + d) + ad − bc = 0

=> A² − Spur(A)·A + det(A)·I₂ = 0    q.e.d.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/uebung5_loesung.pdf')
    print('Wrote', out)
