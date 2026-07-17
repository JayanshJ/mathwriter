"""Advanced C — Exercise Sheet 5 solutions."""
from render import render_to_pdf

SOLUTION = """~~E5.1 L/R-Evaluation~~

1) Per line:
z=13   : L(z), R(13)
w=x    : L(w), R(x)   /array decays to pointer/
y=&w   : L(y), R(&w); &w needs L(w)
*x=z   : L(*x) (deref needs R(x)), R(z)
*(x+1)=42 : L(*(x+1)) (R(x), R(1) for x+1), R(42)
z=*w   : L(z), R(*w) (R(w) first, then read container)

2) Both L- and R-evaluable (everything that names a container):
w, y, z, x, x[0], x[1], *w, *(x+1), *y, **y

3) Trace:

[T]
Line | w | x(0) | x(1) | y | z | Note
2-5 | ? | ? | ? | ? | ? | declarations
6 | ? | ? | ? | ? | 13 | z = 13
7 | x(0) | ? | ? | ? | 13 | w = x
8 | x(0) | ? | ? | &w | 13 | y = &w
9 | x(0) | 13 | ? | &w | 13 | *x = z -> x(0)=13
10 | x(0) | 13 | 42 | &w | 13 | *(x+1) = 42
11 | x(0) | 13 | 42 | &w | 13 | z = *w = 13
[/T]

Final: w=&x(0), y=&w, x(0)=13, x(1)=42, z=13.


~~E5.2 Pointer Chase~~

Step-by-step (r=[1,2,3], x=56):
L20: *ap=43           -> r=(1,43,3)
L21: *(*bpp)=*bp=13   -> r=(1,43,13)
L22: ap++             -> ap=&r(2)
L23: bp-=2            -> bp=&r(0)
L24: *(bp+1)=17       -> r=(1,17,13)
L25: ap=&x
L26: app=&bp
L27: *bp=*ap=x=56     -> r=(56,17,13)
L28: bpp=&ap
L29: ap=&r(2)
L30: *((*bpp)-1)=42   -> *(ap-1) = r(1) = 42 -> r=(56,42,13)

Output: 56-42-13


~~E5.3 Calendar in C~~

struct Date ( int day, month, year; );
struct Event ( char title(100); struct Date d; );

void read_date(Date *d) ( scanf("%d %d %d",
   &d->day, &d->month, &d->year); )

void print_date(Date d) ( printf("%02d.%02d.%d",
   d.day, d.month, d.year); )

Store events in array Event evs(N) or linked list.
Sort by (year, month, day) -> chronological print.

Persistence: fwrite/fread the array to/from a binary file
at exit/start, OR text format with fprintf/fscanf.


~~E5.4 Format's Last Theorem~~

n = sizeof(numbers) / sizeof(numbers(0));

1) printf("0x%08x ", (unsigned)numbers(i));
   Format %x expects unsigned int.

2) printf("%.2f ", numbers(i) / 1000.0);

3) printf("%+d ", numbers(i));


~~E5.5 Piece of Cake~~

Approach:
. fscanf "Prices:" then item count n.
. Loop n times: fscanf("%255s : %f euro", item.name, &item.price)
. fscanf "Recipe:" then ingredient count m.
. Loop m: fscanf("%f %255s", &amt, name)
. For each ingredient, linear-search prices by name -> cost = amt × price.
. Print per-line cost and total.

Use item_t prices(MAX), ingredient_t recipe(MAX). MAX ~ 256.


~~E5.6 To Be Squared~~

int col = atoi(argv(1));
FILE *in=fopen("input.csv","r"), *out=fopen("output.csv","w");
char line(1024);
while (fgets(line, 1024, in)) (
   int i=0; char *tok = strtok(line, ",\n");
   while (tok) (
      long v = atol(tok);
      if (i == col) v = v*v;
      fprintf(out, i?",%ld":"%ld", v);
      tok = strtok(NULL, ",\n"); i++;
   )
   fprintf(out, "\n");
)
fclose(in); fclose(out); return 0;

Return 1 on overflow / bad input / file errors.


~~E5.7 More Undefined Behavior~~

P1 : OK. fgets bounds the read.
P2 : OK. *curr stops at '0' or 'n'; *curr='0' is a no-op or safely overwrites 'n'.
P3 : UB. Eventually x = INT_MIN through signed left-shift -> overflow into sign bit is undefined.
P4 : UB. a is promoted to int; (int)255 << 8 = 65280 may not fit in a 16-bit int (sign bit) -> undefined. sizeof guard does not protect the shift.
P5 : OK for n >= 2. Loop ends at i = smallest divisor, so i <= n always (no overflow for small inputs).
P6 : UB. (3) 3x-2=0 has no integer root -> infinite loop with no side effects is UB. Also signed overflow in m*x+c for large x.


~~E5.8 calloc/free errors~~

1) Reverse: calloc takes 2 args.
   FIX: calloc(arraysize, sizeof(int))

2) Print 5:
   . free(&a) frees stack memory -> UB.
   . free(&b) frees address of pointer var, not the heap block.
   FIX: remove free(&a); use free(b) instead of free(&b).

3) Squares:
   . a is declared inside the loop -> out of scope at free(a) (compile error).
   . Every iteration leaks the previous allocation.
   FIX: free(a) inside the loop, OR allocate once before loop, reuse, then free after.

4) sizeof on array vs pointer:
   In main, array is a real array -> sizeof(array)=4×sizeof(int).
   When passed to printArray, it decays to int*, so sizeof(array)=sizeof(int*).
   Hence elements is wrong inside the function.


~~E5.9 C(o)Median~~

el_t *insert(el_t *head, int v) (
   el_t *n = calloc(1, sizeof(el_t));
   n->data = v;
   if (!head ¦¦ v < head->data) ( n->next = head; return n; )
   el_t *p = head;
   while (p->next && p->next->data < v) p = p->next;
   n->next = p->next; p->next = n; return head;
)

el_t *get(el_t *head, int k) (
   while (k-- && head) head = head->next;
   return head;
)

Median: count length L; return get(head, L/2)->data
(for even L, average the two middle nodes).

stdlib.h is needed for calloc/free.


~~E5.10 The Null TERMINATOR~~

a)
char *truth(int x) (
   char *s = calloc(6, 1);
   strcpy(s, x ? "True" : "False");
   return s;
)

b) main:
int v = atoi(argv(1));
char *s = truth(v);
printf("%s\n", s);
free(s);

c) char *convert_to_german(char *s) (
   const char *t;
   if      (strcmp(s,"True") ==0) t="Richtig";
   else if (strcmp(s,"False")==0) t="Falsch";
   else                           t="Undefiniert";
   char *r = calloc(strlen(t)+1, 1);
   strcpy(r, t);
   free(s);    /+ caller passed heap string +/
   return r;
)

In main: char *en = truth(v); char *de = convert_to_german(en);
printf("%s\n", de); free(de);

d) char *my_strcpy(char *dst, const char *src) (
   char *d = dst;
   while ((*d++ = *src++));
   return dst;
)


~~E5.11 Polynomial~~

struct poly_t (
   unsigned degree;
   int *c;     /+ size degree+1 +/
);

poly_t *poly_alloc(unsigned deg) (
   poly_t *p = calloc(1, sizeof(*p));
   p->degree = deg;
   p->c = calloc(deg+1, sizeof(int));
   return p;
)

void poly_free(poly_t *p) ( free(p->c); free(p); )

void poly_set_coeff(poly_t *p, unsigned i, int v) (
   if (i <= p->degree) p->c(i) = v;
)

int poly_eval(const poly_t *p, int x) (   /+ Horner +/
   int r = p->c(p->degree);
   for (int i = p->degree - 1; i >= 0; i--)
      r = r*x + p->c(i);
   return r;
)

int poly_degree(poly_t *p) ( return p->degree; )


~~E5.12 Old John's farm~~

1+2) Doubling-capacity stack:

HayBundleStack HayBundleStack_construct(size_t cap) (
   HayBundleStack s = ( .size=0, .capacity=cap,
                        .data = calloc(cap, sizeof(HayBundle)) );
   return s;
)

void HayBundleStack_destroy(HayBundleStack *s) ( free(s->data); )

void HayBundleStack_push(HayBundleStack *s, HayBundle v) (
   if (s->size == s->capacity) (
      s->capacity ×= 2;
      s->data = realloc(s->data, s->capacity × sizeof(HayBundle));
      assert(s->data);
   )
   s->data(s->size++) = v;
)

HayBundle HayBundleStack_pop(HayBundleStack *s) (
   assert(s->size > 0);
   return s->data(--s->size);
)

Output: 3, 2, 1 (LIFO).

3) Generic stack: store void *data, pass element size to construct,
   use memcpy for push/pop, or use macros (#define-templates),
   or _Generic. C lacks real generics.

q.e.d.
"""

if __name__ == '__main__':
    out = render_to_pdf(SOLUTION, 'output/advc_loesung.pdf')
    print('Wrote', out)
