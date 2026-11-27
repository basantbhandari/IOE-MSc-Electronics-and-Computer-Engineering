# Avalon Space, IOE MSc Entrance Preparation: Mathematics classes 14-19 (group g03)

- Group: g03
- Classes: 14-19
- Topics: matrices and determinants (algebra, adjoint, inverse, special matrices, rank), eigenvalues
  and eigenvectors, linear programming, beta and gamma functions
- Source: YouTube channel "Avalon Space" (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Method: everything read from the screen (slides + handwriting); captions not used.
  Timestamps `[t=MM:SS]` are approximate (frame where the item is fully visible).

| Class | Title | Duration | Link |
|---|---|---|---|
| 14 | Mathematics Class 14 - Matrix & Eigen Value | 23:44 | https://www.youtube.com/watch?v=E4wHUvhvR68 |
| 15 | Mathematics Class 15 - Matrix & Eigen Value | 21:20 | https://www.youtube.com/watch?v=iJVDQ5mvlpY |
| 16 | Mathematics Class 16 - Matrix and Eigen value | 23:41 | https://www.youtube.com/watch?v=s8QYzz2nKyk |
| 17 | Mathematics Class 17 - Linear Programming | 20:43 | https://www.youtube.com/watch?v=yyM0cl2mRtI |
| 18 | Mathematics Class 18 - Linear Programming | 23:02 | https://www.youtube.com/watch?v=MEiANWIKd2M |
| 19 | Mathematics Class 19 - Beta & Gamma Function | 7:00 | https://www.youtube.com/watch?v=dbooyifDz4I |

## Class 14: Matrices: algebra, transpose, minors, cofactors, adjoint, inverse (https://www.youtube.com/watch?v=E4wHUvhvR68)

### Notes

**Definition and notation**
- Matrix: rectangular arrangement of numbers $a_{ij}$ in rows and columns, enclosed in $(\ )$ or $[\ ]$.
  General $m\times n$ matrix $\begin{pmatrix}a_{11}&\cdots&a_{1n}\\ \vdots&&\vdots\\ a_{m1}&\cdots&a_{mn}\end{pmatrix}$.
- Denoted by capital letters $A, B, C, M, N,\dots$; $A=(a_{ij})_{m\times n}$; order of $A$ = $m\times n$.
- $a_{ij}$ = element in the $i$th row and $j$th column.
- Contrast with a determinant (a number): e.g. $\begin{vmatrix}2&4\\3&5\end{vmatrix}=2\cdot5-3\cdot4=-2$ (handwritten).

**Addition and subtraction**
- $A$ and $B$ are conformable for addition iff $o(A)=o(B)$ (same order). E.g. a $2\times2$ and a $3\times2$ cannot be added.
- Properties: commutative $A+B=B+A$; associative $(A+B)+C=A+(B+C)$; additive identity $O$ (null matrix)
  with $O+A=A+O=A$; additive inverse $-A$ with $A+(-A)=(-A)+A=O$.

**Scalar multiplication**
- $\lambda A=(\lambda a_{ij})_{m\times n}$: every element multiplied by $\lambda$ (e.g. $2\begin{pmatrix}1&3\\5&6\end{pmatrix}$).

**Matrix multiplication**
- $A=(a_{ij})_{m\times n}$ and $B=(b_{ij})_{p\times q}$ are conformable for $AB$ iff $n=p$; then $o(AB)=m\times q$.
- Properties: associative $(AB)C=A(BC)$; distributive $A(B+C)=AB+AC$, $(B+C)A=BA+CA$ (when products exist);
  NOT commutative, $AB\ne BA$ in general; multiplicative identity $IA=AI=A$ for square $A$;
  powers obey index laws $A\cdot A=A^2$, $A^2A=AA^2=A^3$; $|AB|=|A|\,|B|$.

**Equality and transpose**
- $A=(a_{ij})_{m\times n}$, $B=(b_{ij})_{p\times q}$ are equal iff $m=p$, $n=q$ and $a_{ij}=b_{ij}\ \forall i,j$.
- Transpose: $A'=A^T=(a_{ji})_{n\times m}$.
- Properties: $(A')'=A$; $(A+B)'=A'+B'$; $(kA)'=kA'$ ($k\in\mathbb R$ or $\mathbb C$); $(AB)'=B'A'$;
  reversal extends: $(ABCD)'=D'C'B'A'$ (handwritten).

**Minor and cofactor (square $A$)**
- Minor of $a_{ij}$: determinant of the submatrix left after deleting row $i$ and column $j$.
- Cofactor of $a_{ij}$: $C_{ij}=(-1)^{i+j}\,M_{ij}$.
- Slide example $A=\begin{bmatrix}1&3&-2\\-1&4&-1\\2&3&2\end{bmatrix}$:
  - Minor of $a_{32}$ $=\begin{vmatrix}1&-2\\-1&-1\end{vmatrix}$; slide says $=3$ (corrected: $-1-2=-3$).
  - Minor of $a_{12}$: slide reuses the same determinant "$=3$" (corrected: delete row 1, column 2,
    $\begin{vmatrix}-1&-1\\2&2\end{vmatrix}=0$; the teacher wrote $\begin{vmatrix}-1&-1\\2&2\end{vmatrix}$ by hand).
  - Cofactor of $a_{23}=-1$: $(-1)^{2+3}\begin{vmatrix}1&3\\2&3\end{vmatrix}=-(3-6)=3$ (correct).
  - Cofactor of $a_{31}=2$: $(-1)^{3+1}\begin{vmatrix}3&-2\\4&-1\end{vmatrix}$; slide says $=11$
    (corrected: $-3+8=5$).

**Cofactor matrix, adjoint, inverse**
- $\operatorname{Cof}A=(\operatorname{cof}a_{ij})$; $\operatorname{adj}A=(\operatorname{Cof}A)^T$.
- $A^{-1}=\dfrac{1}{|A|}\operatorname{adj}A$; $AA^{-1}=I$; hence $\operatorname{adj}A=|A|\,A^{-1}$.
- Order-2 shortcut: $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}\Rightarrow A^{-1}=\dfrac1{|A|}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$
  (swap the diagonal, change sign of the off-diagonal).

**Facts related to the adjoint** ($A$ non-singular, order $n$, $k$ scalar)
- (a) $(\operatorname{adj}A)A=A(\operatorname{adj}A)=|A|I_n$ [important]
- (b) $|\operatorname{adj}A|=|A|^{n-1}$ [important]
- (c) $\operatorname{adj}(AB)=(\operatorname{adj}B)(\operatorname{adj}A)$
- (d) $(\operatorname{adj}A)'=\operatorname{adj}(A')$
- (e) $\operatorname{adj}(\operatorname{adj}A)=|A|^{n-2}A$ [important]
- (f) $|\operatorname{adj}(\operatorname{adj}A)|=|A|^{(n-1)^2}$ [important]
- (g) $\operatorname{adj}(kA)=k^{n-1}\operatorname{adj}A$ [important]
- (b), (e), (g) checked numerically with sympy for $n=3$.

### Questions

Q1 [t=22:30] [CLASS] Find $A^{-1}$ for $A=\begin{pmatrix}-1&2\\-3&4\end{pmatrix}$.
Answer: $A^{-1}=\frac12\begin{pmatrix}4&-2\\3&-1\end{pmatrix}$.
Worked: $|A|=-4+6=2$; swap diagonal, negate off-diagonal. (sympy-checked.)

### Syllabus topic
- Section A, Mathematics, 2. Algebra: matrices and determinants.

## Class 15: Special matrices, submatrices, minors, rank of a matrix (https://www.youtube.com/watch?v=iJVDQ5mvlpY)

### Notes

**Special types of square matrices**
1. Nilpotent: $A^m=O$ for some positive integer $m$, with $A^{m-1}\ne O$; $m$ = index (order). Slide reads
   "$A^m=O$ and $A^{-1}\ne O$" (corrected: $A^{m-1}\ne O$). E.g. $A^3=O$ gives index 3.
2. Involutory: $A^2=I$.
3. Idempotent: $A^2=A$.
4. Orthogonal: $AA^T=A^TA=I$, i.e. $A^{-1}=A^T$ (handwritten).
5. Periodic with period $k$: $A^{k+1}=A$, $k$ the least such positive integer. E.g. $A^5=A$, i.e. $A^4A=A$,
   period 4 (handwritten).

**Submatrix and minors of a matrix**
- Submatrix: obtained by deleting any number of rows and/or columns of $A$.
  Example $A=\begin{pmatrix}5&-1&8&4\\9&0&3&-2\\2&6&7&0\end{pmatrix}$: deleting column 2 gives
  $\begin{pmatrix}5&8&4\\9&3&-2\\2&7&0\end{pmatrix}$; deleting row 2 and columns 1, 4 gives $\begin{pmatrix}-1&8\\6&7\end{pmatrix}$.
- For $A_{m\times n}$, deleting $(m-r)$ rows and $(n-r)$ columns gives an $r$-rowed square submatrix; its
  determinant is an $r$-rowed minor of $A$.
  Example $A=\begin{pmatrix}5&9&7&1\\0&2&6&8\\-1&4&3&2\end{pmatrix}$: 2-rowed minors $\begin{vmatrix}5&9\\0&2\end{vmatrix}$,
  $\begin{vmatrix}9&7\\4&3\end{vmatrix}$, $\begin{vmatrix}6&8\\3&2\end{vmatrix}$, ...; 3-rowed minors
  $\begin{vmatrix}5&7&1\\0&6&8\\-1&3&2\end{vmatrix}$, $\begin{vmatrix}5&9&7\\0&2&6\\-1&4&3\end{vmatrix}$, $\begin{vmatrix}9&7&1\\2&6&8\\4&3&2\end{vmatrix}$, ...
- "Minor of a matrix means the determinant of a submatrix of the given matrix" (handwritten).

**Rank $\rho(A)$**
- $\rho(A)=r$ iff every $(r+1)$-rowed minor is zero and at least one $r$-rowed minor is non-zero.
- Procedure (handwritten, for a $4\times5$ matrix): largest square submatrix is $\min(4,5)=4$, so
  (1) if at least one 4th-order minor $\ne0$, rank $=4$; (2) if all 4th-order minors $=0$, rank $\ne4$; then if at least
  one 3rd-order minor $\ne0$, rank $=3$; (3) if all 4th- and 3rd-order minors vanish and one 2nd-order minor
  $\ne0$, rank $=2$; and so on.
- Example: $A=\begin{pmatrix}3&-3&0\\1&4&5\\4&4&8\end{pmatrix}$, $|A|=3(32-20)+3(8-20)+0=0$, so $\rho(A)\ne3$;
  $\begin{vmatrix}3&-3\\1&4\end{vmatrix}=15\ne0\Rightarrow\rho(A)=2$.

**Important results**
1. $A_{m\times n}\Rightarrow\rho(A)\le\min(m,n)$.
2. Rank of a null matrix is 0.
3. For a non-zero matrix the least value of $\rho(A)$ is 1.
4. $\rho(I_n)=n$; every non-singular matrix of order $n$ has rank $n$. E.g. $\rho(I_2)=2$, $\rho(I_3)=3$;
   $A=\begin{pmatrix}0&1&2\\1&2&3\\3&1&1\end{pmatrix}$, $|A|=-2\ne0\Rightarrow\rho(A)=3$.
5. $\rho(A)=\rho(A^T)$.

### Questions

Q1 [t=10:00] [CLASS] (rank illustration) $A=\begin{pmatrix}1&1&2&2&1\\2&-1&1&4&3\\3&2&3&6&-1\\4&0&-1&2&0\end{pmatrix}$ (order $4\times5$): rank?
Answer (mine): $\rho(A)=4$ (teacher only used it to explain the procedure; no value shown).
Worked: max possible $\min(4,5)=4$; sympy finds a non-zero 4th-order minor, so rank 4.

Q2 [t=19:28] [CLASS] If $A$ is a non-zero matrix of order $m\times n$ and $\rho(A)$ its rank, then:
a) $\rho(A)=\max(m,n)$ b) $1\le\rho(A)\le\min(m,n)$ c) $1<\rho(A)<\min(m,n)$
Answer: b (marked by the teacher).
Worked: non-zero matrix has rank at least 1; rank cannot exceed $\min(m,n)$.

Q3 [t=20:40] [CLASS] If $A=I_{10}$, then $\rho(A)$ is: a) 1 b) 9 c) 10 d) ---
Answer (mine): c) 10.
Worked: $|I_{10}|=1\ne0$, non-singular of order 10.

### Syllabus topic
- Section A, Mathematics, 2. Algebra: matrices and determinants (special matrices, rank).

## Class 16: Eigenvalues and eigenvectors, Cayley-Hamilton, complex (Hermitian) matrices (https://www.youtube.com/watch?v=s8QYzz2nKyk)

### Notes

**Eigenvalues and eigenvectors**
- $A$ square of order $n$, $X$ a column (or row) vector with $AX=\lambda X$ (1).
  Then $AX-\lambda X=0$, i.e. $(A-\lambda I)X=0$ (2).
- $A-\lambda I$ = characteristic matrix (also called latent matrix, handwritten).
- $|A-\lambda I|=0$ (3) = characteristic equation, a polynomial equation in $\lambda$; its roots are the
  eigenvalues of $A$. For each $\lambda$, the non-zero $X$ satisfying (1)/(2) are eigenvectors.
- Aside: $(1\ 2\ 3\ 4)$ is a row matrix / row vector (handwritten).

**Properties of eigenvalues**
1. $A$ and $A'$ have the same eigenvalues.
2. Sum of eigenvalues = trace (sum of principal-diagonal elements).
3. Product of eigenvalues = $|A|$.
4. If $\lambda_1,\dots,\lambda_n$ are eigenvalues of $A$: $kA$ has $k\lambda_1,\dots,k\lambda_n$;
   $A^k$ has $\lambda_1^k,\dots,\lambda_n^k$.
5. Eigenvalues of a lower or upper triangular matrix are its diagonal elements.
- Handwritten illustration: for upper triangular $T=\begin{pmatrix}1&2&3\\0&5&6\\0&0&9\end{pmatrix}$ the eigenvalues are
  the diagonal $1,5,9$; with eigenvalues $2,3,4$, multiplying the matrix by 5 multiplies each by 5 ($10,15,20$).
  (Sympy: $5T$ has $5,25,45$; $T^3$ has $1,125,729$.) [handwriting partly scribbled]

**Cayley-Hamilton theorem**
- Every square matrix satisfies its own characteristic equation: replace $\lambda$ by $A$ (and the constant
  $c$ by $cI$).
- Example: $A=\begin{pmatrix}1&0&-1\\1&2&1\\2&2&3\end{pmatrix}$: $\lambda^3-6\lambda^2+11\lambda-6=0\Rightarrow A^3-6A^2+11A-6I=O$ (sympy-verified).
- Shortcut (handwritten): if eigenvalues are $1,2,3$, the characteristic equation is
  $(\lambda-1)(\lambda-2)(\lambda-3)=0$, i.e. $\lambda^3-6\lambda^2+11\lambda-6=0$, so $A^3-6A^2+11A-6I=0$.

**Complex matrices**
- Complex matrix: at least one complex entry, e.g. $\begin{pmatrix}1&2&-5i\\i&2&-1\\2&4&3i\end{pmatrix}$.
- $\bar A$ = conjugate matrix (conjugate every entry, $\overline{a+ib}=a-ib$);
  $A^*=A^\theta=(\bar A)^T=\overline{(A^T)}$ (conjugate transpose).
- Hermitian: $A=A^*$. Skew-Hermitian: $A=-A^*$.

### Questions

Q1 [t=07:20] [CLASS] Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}1&0&-1\\1&2&1\\2&2&3\end{pmatrix}$.
Answer: eigenvalues $\lambda=1,2,3$ (slide). Eigenvectors (mine, slide cut off before this step):
$\lambda=1: (1,-1,0)^T$; $\lambda=2: (-2,1,2)^T$; $\lambda=3: (-1,1,2)^T$ (any non-zero multiples).
Worked: $|A-\lambda I|=0\Rightarrow\lambda^3-6\lambda^2+11\lambda-6=0=(\lambda-1)(\lambda-2)(\lambda-3)$; solve
$(A-\lambda I)X=0$ for each $\lambda$. Check: trace $=6=1+2+3$, $|A|=6=1\cdot2\cdot3$. (sympy-checked.)

Q2 [t=23:39] [CLASS] (numbered "18." on the slide, no year label) The matrix
$A=\begin{pmatrix}i&1-2i\\-1-2i&0\end{pmatrix}$, $\sqrt{-1}=i$, is:
a) Symmetric b) Skew-symmetric c) Hermitian d) Skew-Hermitian
Answer: d) Skew-Hermitian.
Worked: $\bar A=\begin{pmatrix}-i&1+2i\\-1+2i&0\end{pmatrix}$, $A^*=(\bar A)^T=\begin{pmatrix}-i&-1+2i\\1+2i&0\end{pmatrix}=-A$.
Not symmetric ($a_{12}\ne a_{21}$), not skew-symmetric (diagonal $i\ne0$). (sympy-checked.)

### Syllabus topic
- Section A, Mathematics, 2. Algebra: eigenvalues and eigenvectors; matrices (complex/Hermitian matrices).
  (Diagonalization itself was not covered in this class.)

## Class 17: Linear programming: model, graphical method, theory MCQs (https://www.youtube.com/watch?v=yyM0cl2mRtI)

### Notes

**LP model**
- Objective function $Z$: maximize or minimize (optimize) $Z=ax+by$.
- Subject to constraints $a_1x+b_1y\le\text{ or }\ge A_1$, $a_2x+b_2y\le\text{ or }\ge A_2$, ...,
  and non-negativity $x\ge0,\ y\ge0$.
- $x,y$ are the decision variables.

**Graphical method**
- Draw each constraint as its boundary line: $a_1x+b_1y\le c_1\to a_1x+b_1y=c_1$; $x\ge0\to x=0$ ($y$-axis),
  $y\ge0\to y=0$ ($x$-axis). For a strict/greater inequality such as $2x+3y\ge5$ draw $2x+3y=5$ and shade the side
  away from the origin (handwritten sketch).
- Feasible region (convex polygonal region): closed region bounded by the constraint lines (shaded).
  Its vertices ($O, D, C, B$ in the figure) are the feasible (corner) solutions; the optimal solution is the
  vertex that gives the optimum (extreme) value, maximum or minimum.
- Convex: the segment joining any two points of the region stays inside it (handwritten sketch of convex vs
  non-convex polygon).
- Bounded region: $Z=ax+by$ takes a finite optimum ("bounded"); if $Z\to\infty$ over an open region it is
  "unbounded" (handwritten).
- Infeasible: no point satisfies all constraints (no common region).
- Mixed constraints: a mix of $\le$ and $\ge$.
- Slide convention: the intended option of each MCQ ends with a full stop ".".

### Questions

Q1 [t=08:45] [CLASS] ______ are the entities whose values are to be determined from the solution of LPP.
a) Objective function b) Decision Variables c) Constraints d) Opportunity variables
Answer: b) Decision variables (slide key). Worked: in $Z=3x+5y$, $2x-3y\le5$, the unknowns are $x,y$.

Q2 [t=09:25] [CLASS] ______ specifies the goal of solving the LPP.
a) Objective function b) Decision Variables c) Constraints d) Opportunity variables
Answer: a) Objective function (slide key).

Q3 [t=10:15] [CLASS] Objective function is expressed in terms of the ______.
a) Numbers b) Symbols c) Feasible solutions d) Decision variables
Answer: d) Decision variables (slide key; teacher ticked; $Z=3x+5y$ in $x,y$).

Q4 [t=10:45] [CLASS] ______ is/are the limitations imposed on the LPP.
a) Decision variables b) Feasible solutions c) Objective function d) Constraints
Answer: d) Constraints (teacher ticked).

Q5 [t=11:40] [CLASS] The type of constraint which specifies maximum capacity of a resource is ______ constraint.
a) Less than b) Greater than c) Less than or equal to d) Greater than or equal
Answer: c) Less than or equal to (slide key; teacher wrote $\le$).

Q6 [t=12:10] [CLASS] In LPP ______ represent(s) mathematical equation of the limitations imposed by the problem.
a) Objective function b) Decision variables c) Redundancy d) Constraints
Answer: d) Constraints (teacher ticked).

Q7 [t=13:25] [CLASS] The region of solution of LPP in graphical method is called ____.
a) Bounded region b) Finite region c) Concave polygonal region d) Convex polygonal region
Answer: d) Convex polygonal region (slide key).

Q8 [t=15:20] [CLASS] When it is not possible to find solution in LPP, it is called as case of ____.
a) Unknown solution b) Unbounded solution c) Infeasible solution d) Improper solution
Answer: c) Infeasible solution (teacher ticked).

Q9 [t=17:45] [CLASS] When the feasible region is such that the value of objective function can extend to
infinity, it is called a case of ____.
a) Infeasible solution b) Alternate optimal solution c) Unbounded solution d) Unique solution
Answer: c) Unbounded solution (slide key; teacher: $Z\to\infty\Rightarrow$ "unbounded").

Q10 [t=20:00] [CLASS] When the constraints are a mix of 'less than' or 'greater than', it is a problem having ____.
a) Multiple constraints b) Infinite constraints c) Infeasible constraints d) Mixed constraints
Answer: d) Mixed constraints (slide key).

Q11 [t=20:40] [CLASS] In LPP, unbounded solution means ____.
a) Infeasible solution b) Degenerate solution c) Infinite solution d) Unique solution
Answer: c) Infinite solution (teacher ticked). Note (mine): "infinite" here means the objective value is
unbounded ($Z\to\infty$), not infinitely many optimal points (that case is "alternate/multiple optima").

### Syllabus topic
- Section A, Mathematics, 2. Algebra: linear programming.

## Class 18: Linear programming: simplex method terminology MCQs (https://www.youtube.com/watch?v=MEiANWIKd2M)

### Notes

**Simplex method set-up (handwritten example)**
- Maximize $Z=ax+by$ subject to $2x+3y\le5$, $4x-2y\le1$, $x,y\ge0$.
- Add a slack variable to each $\le$ constraint to make it an equation:
  $2x+3y+s_1+0s_2=5$, $4x-2y+0s_1+1s_2=1$; $Z=ax+by+0s_1+0s_2$.
- Simplex table: columns $x, y, s_1, s_2, Z$, Value, Ratio; rows $Z$ (objective row), $s_1$, $s_2$ (basic variables).
  The slack columns form an identity (e.g. $s_2$ column $(0,1)^T$).
- Key (pivot) column = incoming variable column: the column with the most negative coefficient in the $Z$ row.
- Key row = outgoing variable row: the row with the minimum ratio (Value / key-column entry).
- Key (pivot) element: intersection of the key column and the key row.

**Terminology**
- Slack variable: added to the L.H.S. of a $\le$ constraint (maximization problems) to make an equality.
- Surplus variable: subtracted for a $\ge$ constraint (typical of minimization problems) to make an equality.
- Scarce resource: completely used (the $\le$ constraint holds with equality, slack $=0$).
- Abundant resource: partially used (slack $>0$).
- Basic variable: appears with unit coefficient in one equation and zero coefficient in the rest
  (e.g. $s_1$, $s_2$ in $3x+2y+s_1=5$, $3x+4y+s_2=2$ for $Z=2x+7y$, $3x+2y\le5$, $3x+4y\le2$).
- Slide convention: intended option ends with a full stop ".".

### Questions

Q1 [t=08:15] [CLASS] (slide "12.") Incoming variable column in the simplex algorithm is called ____.
a) Key column b) chain column c) Variable column d) Important column
Answer: a) Key column (slide key; teacher wrote "incoming var.").

Q2 [t=09:40] [CLASS] (slide "13.") The outgoing variable row in the simplex algorithm is called ____.
a) Outgoing row b) Key row c) Interchanging row d) Basic row
Answer: b) Key row (teacher ticked).

Q3 [t=11:10] [CLASS] (slide "14.") The intersection value of key column and key row is called ____.
a) Outgoing element b) Incoming element c) Key element d) Basic element
Answer: c) Key element (= pivot element) (teacher ticked).

Q4 [t=15:10] [CLASS] (slide "15.") The variable added to the L.H.S. of a "less than or equal to" constraint to
convert it into equality is called ____.
a) Surplus variable b) Artificial variable c) Slack variable d) Additional variable
Answer: c) Slack variable (teacher arrow).

Q5 [t=15:10] [CLASS] (handwritten "15(i)") The variable(s) added to the constraint(s) of a maximization problem in
an LPP is/are called ____. (no options)
Answer: slack variable(s) (teacher's arrow to "Slack variable").

Q6 [t=17:10] [CLASS] (slide "16.") A resource which is completely utilized is called ____ in simplex.
a) Null resource b) Scarce resource c) Zero resource d) Abundant resource
Answer: b) Scarce resource (teacher ticked; illustrated with $2x+3y\le5$ at equality).

Q7 [t=18:25] [CLASS] (slide "17.") A resource which is partially utilized is called ____ in simplex.
a) Surplus resource b) Abundant resource c) Slack resource d) Additional resource
Answer: b) Abundant resource (teacher ticked).

Q8 [t=20:30] [CLASS] (slide "18.") A variable which appears with a unit coefficient in an equation and with zero
coefficient in the rest in simplex solution of LPP is called ____.
a) Unit variable b) Degenerate variable c) Non degenerate variable d) Basic variable
Answer: d) Basic variable (teacher ticked).

Q9 [t=21:00] [CLASS] (slide "19.") In a LPP with $\le$ inequalities, ____ variable is added to turn them into equalities.
a) Slack b) Surplus c) Artificial d) Additional
Answer: a) Slack (slide key).

Q10 [t=22:58] [CLASS] (slide "20.") In a LPP with $\ge$ inequalities, ____ variable is added to turn them into equalities.
a) Slack b) Surplus c) Artificial d) Additional
Answer: b) Surplus (teacher ticked; note "$\ge$ in minimization in LPP"). (Strictly the surplus is
subtracted; an artificial variable is then added for the starting basis, but the intended answer is surplus.)

### Syllabus topic
- Section A, Mathematics, 2. Algebra: linear programming (simplex method terms).

## Class 19: Beta and gamma functions (https://www.youtube.com/watch?v=dbooyifDz4I)

All handwritten (no slides).

### Notes

**Definitions**
- Beta: $\beta(m,n)=\int_0^1 x^{m-1}(1-x)^{n-1}\,dx$, $m>0,\ n>0$.
- Gamma: $\Gamma(n)=\int_0^\infty e^{-x}x^{n-1}\,dx$.

**Key results**
- $\Gamma(n+1)=n\,\Gamma(n)$; $\Gamma(n+1)=n!$ for positive integer $n$.
- $\int_0^\infty e^{-x}x^n\,dx=\int_0^\infty e^{-x}x^{(n+1)-1}\,dx=\Gamma(n+1)=n\Gamma(n)=n!$.
- $\beta(m,n)=\dfrac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$.
- $\Gamma(\tfrac12)=\sqrt\pi$.
- Reflection: $\Gamma(m)\Gamma(1-m)=\dfrac{\pi}{\sin m\pi}$, $0<m<1$.
- Wallis-type formula: $\displaystyle\int_0^{\pi/2}\sin^p\theta\cos^q\theta\,d\theta=\frac{\Gamma\!\left(\frac{p+1}{2}\right)\Gamma\!\left(\frac{q+1}{2}\right)}{2\,\Gamma\!\left(\frac{p+q+2}{2}\right)}$
  (sympy-checked for $(p,q)=(2,3),(4,2),(3,5)$).

### Questions

Q1 [t=02:30] [CLASS] Evaluate $\int_0^\infty e^{-x}x^5\,dx$.
Answer: $5!=120$.
Worked: $=\int_0^\infty e^{-x}x^{6-1}dx=\Gamma(6)=5!$. (sympy-checked.)

Q2 [t=06:59] [CLASS] Evaluate $\Gamma(\tfrac34)\Gamma(\tfrac14)$.
Answer: $\dfrac{\pi}{\sin(3\pi/4)}$ (board); $=\sqrt2\,\pi$ (mine).
Worked: $\Gamma(\tfrac14)=\Gamma(1-\tfrac34)$, reflection formula with $m=\tfrac34$. (sympy-checked.)

Q3 [t=06:59] [CLASS] Evaluate $\Gamma(\tfrac52)$.
Answer: $\tfrac32\cdot\tfrac12\,\Gamma(\tfrac12)=\tfrac{3\sqrt\pi}{4}$ (board stops at $\tfrac32\cdot\tfrac12\Gamma(\tfrac12)$ with $\Gamma(\tfrac12)=\sqrt\pi$).
Worked: $\Gamma(\tfrac52)=\Gamma(\tfrac32+1)=\tfrac32\Gamma(\tfrac32)=\tfrac32\Gamma(1+\tfrac12)=\tfrac32\cdot\tfrac12\Gamma(\tfrac12)$. (sympy-checked.)

### Syllabus topic
- Section A, Mathematics, 4. Calculus: definite integration (beta and gamma functions are not named in the
  syllabus; treated as a tool for definite integrals such as $\int_0^\infty e^{-x}x^n dx$ and
  $\int_0^{\pi/2}\sin^p\theta\cos^q\theta\,d\theta$).

## Off-syllabus
- None skipped. Borderline: complex/Hermitian matrices (Class 16) and simplex-method terminology (Class 18) are
  not named explicitly but fall under "matrices" and "linear programming"; beta/gamma (Class 19) under
  definite integration.

## Teacher-key disagreements and slide slips
- Class 14 minor/cofactor slide: minor of $a_{32}$ is $-3$ (slide 3); minor of $a_{12}$ is 0 (slide reuses the
  $a_{32}$ determinant and says 3); cofactor of $a_{31}$ is 5 (slide 11). Verified with sympy.
- Class 15 nilpotent definition: condition should be $A^{m-1}\ne O$, slide has $A^{-1}\ne O$.
- No MCQ answer key disagreements. Class 17 Q11 ("unbounded = infinite solution") and Class 18 Q10 (surplus for
  $\ge$) follow the intended keys; wording caveats noted under the questions.
