# Avalon Space, IOE MSc Entrance Preparation: Mathematics classes 20-26 (group g04)

- Group: g04
- Classes: 20-26 (all titled "Vector Algebra" on YouTube; classes 22-26 are actually vector calculus)
- Topics: vectors in $\mathbb{R}^n$, collinearity/coplanarity, dot and cross product, scalar and vector
  triple products, product of four vectors, reciprocal system (20, 21, review in 25); gradient (22),
  divergence, curl, Laplacian (23, 25); line integrals and work done (24, 26); Green's, Stokes' and Gauss
  divergence theorems, surface and volume integrals (26)
- Off-syllabus: none seen.
- Source: screen only (Zoom recording of a digital whiteboard; class 26 is an annotated PDF). Captions not used.
- Timestamps `[t=MM:SS]` are the time of the keyframe where the problem is visible (approximate, +/- 1 min).
- Videos:
  - Class 20: https://www.youtube.com/watch?v=f5M1KxFbm4E
  - Class 21: https://www.youtube.com/watch?v=vx4CgjohRO0
  - Class 22: https://www.youtube.com/watch?v=e08KXyLmB2Q
  - Class 23: https://www.youtube.com/watch?v=3JPnjhuYAHU
  - Class 24: https://www.youtube.com/watch?v=R4DA3pN7doM
  - Class 25: https://www.youtube.com/watch?v=pJE93X54SOI
  - Class 26: https://www.youtube.com/watch?v=ghrFXoGD3F0

## Class 20: Vector algebra, basics, collinearity, dot and cross product (https://www.youtube.com/watch?v=f5M1KxFbm4E)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector algebra (vectors and scalars,
product of two vectors). Area of triangle by determinant touches 1, Basic Mathematics (2D coordinate geometry).

### Notes

Vectors as ordered tuples
- $\vec a = (a_1) \in \mathbb{R}^1$, $(a_1,a_2) \in \mathbb{R}^2$, $(a_1,a_2,a_3) \in \mathbb{R}^3$, ..., $(a_1,\dots,a_n) \in \mathbb{R}^n$.
- Scalar multiple: $\lambda\vec a = (\lambda a_1, \dots)$.
- Unit vector: $\hat a = \dfrac{\vec a}{|\vec a|}$ (1-D example on board: $\hat a = \frac{(a_1)}{a_1} = (1)$).
- $\vec a^{\,2} = \vec a\cdot\vec a = |\vec a|^2$.

Collinear points / vectors
- Parallel vectors: same or opposite direction (drawn as $\uparrow\uparrow$ and $\uparrow\downarrow$); $\vec r = \lambda\vec a$.
- Points $A,B,C$: $\vec{AC} = \vec{OC}-\vec{OA}$, $\vec{AB} = \vec{OB}-\vec{OA}$. If $\vec{AC} = \lambda\vec{AB}$, the points are collinear.
- Method 1 (coordinates): area of triangle $\Delta = \frac12\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix} = 0$ means collinear.
- Method 2: $\vec{AC} = \lambda\vec{AB}$.
- Method 3 (position vectors $\vec a,\vec b,\vec c$): $x\vec a + y\vec b + z\vec c = \vec 0$ with $x+y+z=0$ (not all zero) means the three points are collinear.
  Reason: $z=-x-y$ gives $\vec c = \dfrac{x\vec a + y\vec b}{x+y}$ (section formula: $C$ divides $AB$ in ratio $m:n$).
- Coplanar (contrast): $\vec r = x\vec a + y\vec b$; e.g. $1\vec a + 1\vec b + 1\vec c = 0 \Rightarrow$ coplanar
  (coefficient sum $\ne 0$, so not the collinearity test).

Dot product (combination of two vectors)
- $\vec a\cdot\vec b = |\vec a||\vec b|\cos\theta$ (scalar).
- Projection of $\vec a$ on $\vec b$: $OM = OA\cos\theta = |\vec a|\cos\theta = \dfrac{\vec a\cdot\vec b}{|\vec b|}$.
- $\vec a\cdot\vec b = 0 \Rightarrow \vec a\perp\vec b$ ($\theta=90^\circ$, e.g. N and E directions).

Cross product
- $\vec a\times\vec b$ is a vector: $\vec a\times\vec b = |\vec a||\vec b|\sin\theta\,\hat n$, $\hat n$ by right-hand screw rule.
- Magnitude $|\vec a\times\vec b|$ = area of parallelogram with sides $\vec a,\vec b$; triangle area $=\frac12|\vec a\times\vec b|$.
- Unit normal: $\hat n = \dfrac{\vec a\times\vec b}{|\vec a\times\vec b|}$ (the opposite normal is $-\hat n$).
- Determinant form: $\vec a\times\vec b = \begin{vmatrix}\hat i&\hat j&\hat k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}$.
- Parallelogram diagonals drawn: area of parallelogram with diagonals $\vec d_1,\vec d_2$ is $\frac12|\vec d_1\times\vec d_2|$ (board: sketch with "$|\vec a\times\vec b|/2$"; partly illegible which vectors are meant).

### Questions

Q1 [t=10:30] [CLASS] (marked "Imp") If $2\vec a + 3\vec b - 5\vec c = \vec 0$, show that the points with position vectors $\vec a,\vec b,\vec c$ are collinear.
Answer: collinear.
Worked: coefficients $2+3-5=0$, so by Method 3 they are collinear; $\vec c = \frac{2\vec a+3\vec b}{5}$, i.e. $C$ divides $AB$ internally in ratio $3:2$.

Q2 [t=24:47] [CLASS] (marked "Imp", "Q1") Show $(\vec a\times\vec b)^2 = a^2b^2 - (\vec a\cdot\vec b)^2$.
Answer: identity holds (Lagrange identity).
Worked: $(\vec a\times\vec b)^2 = a^2b^2\sin^2\theta = a^2b^2(1-\cos^2\theta) = a^2b^2-(ab\cos\theta)^2 = a^2b^2-(\vec a\cdot\vec b)^2$.

## Class 21: Products of three and four vectors, reciprocal system (https://www.youtube.com/watch?v=vx4CgjohRO0)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector algebra (product of two, three
and four vectors; reciprocal system).

### Notes

Which products make sense (for $\vec a,\vec b,\vec c,\vec d$)
- $(\vec a\cdot\vec b)\cdot\vec c$: scalar $\cdot$ vector, not a dot product (meaningless as a dot product).
- $\vec a\times\vec b\cdot\vec c$: vector $\cdot$ vector = scalar (valid).
- $(\vec a\times\vec b)\cdot(\vec c\cdot\vec d)$: vector $\cdot$ scalar, not valid as a dot product.

Scalar triple product
- $\vec a\cdot(\vec b\times\vec c) = [\vec a\,\vec b\,\vec c] = \begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}$ = volume of the parallelepiped with edges $\vec a,\vec b,\vec c$.
- $\vec a\cdot(\vec b\times\vec c) = 0 \Rightarrow \vec a,\vec b,\vec c$ are coplanar.

Vector triple product
- $\vec a\times(\vec b\times\vec c) = (\vec a\cdot\vec c)\vec b - (\vec a\cdot\vec b)\vec c$ (a vector lying in the plane of $\vec b,\vec c$: $\vec r = x\vec b + y\vec c$).
- $\vec b\times(\vec c\times\vec a) = (\vec b\cdot\vec a)\vec c - (\vec b\cdot\vec c)\vec a$.
- $\vec c\times(\vec a\times\vec b) = (\vec c\cdot\vec b)\vec a - (\vec c\cdot\vec a)\vec b$.

Product of four vectors
- $(\vec a\times\vec b)\cdot(\vec c\times\vec d) = \begin{vmatrix}\vec a\cdot\vec c & \vec a\cdot\vec d\\ \vec b\cdot\vec c & \vec b\cdot\vec d\end{vmatrix}$.

Reciprocal system
- Analogy: reciprocal of 2 is $\frac12$ since $2\cdot\frac12 = 1$.
- If $[\vec a\,\vec b\,\vec c]\ne 0$: $\vec a' = \dfrac{\vec b\times\vec c}{[\vec a\,\vec b\,\vec c]}$, $\vec b' = \dfrac{\vec c\times\vec a}{[\vec a\,\vec b\,\vec c]}$, $\vec c' = \dfrac{\vec a\times\vec b}{[\vec a\,\vec b\,\vec c]}$, so $\vec a\cdot\vec a' = \vec b\cdot\vec b' = \vec c\cdot\vec c' = 1$.
- (Imp) For $\hat i,\hat j,\hat k$: $\hat i' = \dfrac{\hat j\times\hat k}{[\hat i\,\hat j\,\hat k]} = \hat i$ since $[\hat i\,\hat j\,\hat k] = \begin{vmatrix}1&0&0\\0&1&0\\0&0&1\end{vmatrix} = 1$; the system $\hat i,\hat j,\hat k$ is its own reciprocal.

### Questions

Q1 [t=07:20] [CLASS] If $|\vec a+\vec b| = 5$, $|\vec a| = 3$, $|\vec b| = 4$, find $|\vec a-\vec b|$.
Answer: $5$.
Worked: $a^2+b^2+2\vec a\cdot\vec b = 25 \Rightarrow 9+16+2\vec a\cdot\vec b=25 \Rightarrow \vec a\cdot\vec b = 0$; $|\vec a-\vec b|^2 = a^2+b^2-2\vec a\cdot\vec b = 25$.

Q2 [t=16:27] [CLASS] Show $\vec a\times(\vec b\times\vec c) + \vec b\times(\vec c\times\vec a) + \vec c\times(\vec a\times\vec b) = \vec 0$.
Answer: $\vec 0$ (Jacobi identity).
Worked: expand each by the vector triple product formula; the six terms cancel in pairs.

(Board fragment at 16:27: "$\vec a+\vec b+\vec c = \vec 0$" written beside the four-vector formula, no stem or working visible; not counted as a question.)

## Class 22: Vector calculus, del operator and gradient (https://www.youtube.com/watch?v=e08KXyLmB2Q)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector calculus (gradient).

Two boards (erased at about 12:05). Keyframes at 11:45 and 22:30.

### Notes

Vector calculus ("Imp"), in 3D
- Scalar point function $f(x,y,z)$; vector point function $\vec F(x,y,z)$.
- Del (vector differential operator): $\nabla = \hat i\dfrac{\partial}{\partial x} + \hat j\dfrac{\partial}{\partial y} + \hat k\dfrac{\partial}{\partial z}$ (written with empty boxes $\square$ for the operand).

Gradient
- Level surface $\phi(x,y,z) = c$, e.g. $x^2+y^2+z^2 = a^2$.
- $\operatorname{grad}\phi = \nabla\phi = \hat i\dfrac{\partial\phi}{\partial x} + \hat j\dfrac{\partial\phi}{\partial y} + \hat k\dfrac{\partial\phi}{\partial z}$, a vector quantity (magnitude and direction).
- $\nabla\phi$ is normal to the level surface (sketch: $\hat n = \nabla\phi$ drawn perpendicular to the surface $\phi$).
- $|\nabla\phi|$ = maximum rate of change of $\phi$ (the maximum directional derivative); its direction is the direction of $\nabla\phi$.
- Unit normal to the surface: $\hat n = \dfrac{\nabla\phi}{|\nabla\phi|}$.

### Questions

Q1 [t=11:45] [CLASS] For the level surface $\phi = x^2+y^2+z^2 = a^2$, find $\nabla\phi$ at $(1,1,1)$, its magnitude (maximum rate of change) and the unit normal.
Answer: $\nabla\phi = 2\hat i+2\hat j+2\hat k$, $|\nabla\phi| = \sqrt{12} = 2\sqrt3$, $\hat n = \dfrac{\hat i+\hat j+\hat k}{\sqrt3}$.
Worked: $\nabla\phi = \hat i(2x)+\hat j(2y)+\hat k(2z)$; at $(1,1,1)$: $2\hat i+2\hat j+2\hat k$; $|\nabla\phi| = \sqrt{2^2+2^2+2^2} = \sqrt{12}$; $\hat n = \frac{2\hat i+2\hat j+2\hat k}{2\sqrt3}$.

Q2 [t=22:30] [CLASS] (Ex.) $\phi: x^2+y^2+z^2 = 9$. Find (i) the gradient at $(2,-1,1)$, (ii) the maximum rate of change, (iii) the unit vector normal to the surface.
Answer: (i) $4\hat i-2\hat j+2\hat k$; (ii) $\sqrt{24} = 2\sqrt6$; (iii) $\dfrac{4\hat i-2\hat j+2\hat k}{\sqrt{24}} = \dfrac{2\hat i-\hat j+\hat k}{\sqrt6}$.
Worked: $\nabla\phi = 2x\hat i+2y\hat j+2z\hat k$; at $(2,-1,1)$: $4\hat i-2\hat j+2\hat k$; $|\nabla\phi| = \sqrt{16+4+4} = \sqrt{24}$; $\hat n = \nabla\phi/|\nabla\phi|$ (teacher leaves it as $\frac{4\hat i-2\hat j+2\hat k}{\sqrt{24}}$; simplified form is mine).

## Class 23: Divergence, curl and identities with the position vector (https://www.youtube.com/watch?v=3JPnjhuYAHU)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector calculus (gradient, divergence, curl).

### Notes

Fields
- Scalar field; vector field (sketch of arrows diverging from / converging to a point).
- $\vec V$ = vector function, $\vec V = V_1\hat i + V_2\hat j + V_3\hat k$.

Divergence
- $\nabla\cdot\vec V = \left(\hat i\dfrac{\partial}{\partial x}+\hat j\dfrac{\partial}{\partial y}+\hat k\dfrac{\partial}{\partial z}\right)\cdot(V_1\hat i+V_2\hat j+V_3\hat k) = \dfrac{\partial V_1}{\partial x}+\dfrac{\partial V_2}{\partial y}+\dfrac{\partial V_3}{\partial z}$, a scalar quantity.
- If $\nabla\cdot\vec V = 0$, then $\vec V$ is solenoidal.

Position vector
- $\vec r = x\hat i+y\hat j+z\hat k$, $|\vec r| = \sqrt{x^2+y^2+z^2} = r$, $\hat r = \dfrac{\vec r}{|\vec r|} = \dfrac{x\hat i+y\hat j+z\hat k}{\sqrt{x^2+y^2+z^2}}$.

Curl
- $\operatorname{curl}\vec V = \nabla\times\vec V = \begin{vmatrix}\hat i&\hat j&\hat k\\ \frac{\partial}{\partial x}&\frac{\partial}{\partial y}&\frac{\partial}{\partial z}\\ V_1&V_2&V_3\end{vmatrix}$, by analogy with $\vec a\times\vec b = \begin{vmatrix}\hat i&\hat j&\hat k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}$ (sketch: rotation about an axis).
- If $\nabla\times\vec V = \vec 0$, then $\vec V$ is irrotational.

Laplacian
- $\nabla^2 = \nabla\cdot\nabla = \left(\hat i\frac{\partial}{\partial x}+\hat j\frac{\partial}{\partial y}+\hat k\frac{\partial}{\partial z}\right)\cdot\left(\hat i\frac{\partial}{\partial x}+\hat j\frac{\partial}{\partial y}+\hat k\frac{\partial}{\partial z}\right) = \dfrac{\partial^2}{\partial x^2}+\dfrac{\partial^2}{\partial y^2}+\dfrac{\partial^2}{\partial z^2}$ (board writes $\frac{\partial^2\odot}{\partial x^2}+\frac{\partial^2\odot}{\partial y^2}+\frac{\partial^2\odot}{\partial z^2} = 0$, i.e. Laplace's equation).

Standard results listed for $\vec r$: $\nabla r^n$, $\nabla\cdot\vec r$, $\nabla\times\vec r$ (headings only at 20:30).

### Questions

Q1 [t=07:56] [CLASS] (Ex. i) Find $\nabla\cdot\vec r$.
Answer: $3$.
Worked: $\frac{\partial x}{\partial x}+\frac{\partial y}{\partial y}+\frac{\partial z}{\partial z} = 1+1+1 = 3$.

Q2 [t=10:38] [CLASS] (Ex. ii) Find $\nabla\cdot\hat r = \nabla\cdot\left[\dfrac{x\hat i+y\hat j+z\hat k}{\sqrt{x^2+y^2+z^2}}\right]$.
Answer: $\dfrac{2}{r}$.
Worked: $\frac{\partial}{\partial x}\left(\frac{x}{\sqrt{x^2+y^2+z^2}}\right) = \frac{\sqrt{x^2+y^2+z^2}\cdot1 - x\cdot\frac{2x}{2\sqrt{x^2+y^2+z^2}}}{x^2+y^2+z^2} = \frac{y^2+z^2}{(x^2+y^2+z^2)^{3/2}}$; similarly $\frac{x^2+z^2}{(\cdot)^{3/2}}$, $\frac{x^2+y^2}{(\cdot)^{3/2}}$; sum $=\frac{2(x^2+y^2+z^2)}{(x^2+y^2+z^2)^{3/2}} = \frac2r$.

Q3 [t=16:15] [CLASS] (Ex.) Find $\nabla\times\vec r$.
Answer: $\vec 0$, so $\vec r$ is irrotational.
Worked: $\begin{vmatrix}\hat i&\hat j&\hat k\\ \partial_x&\partial_y&\partial_z\\ x&y&z\end{vmatrix} = \hat i(0)-\hat j(0)+\hat k(0) = \vec 0$.

Q4 [t=20:42] [CLASS] (Ex.) Find $\nabla\left(\dfrac1r\right)$.
Answer: $-\dfrac{\vec r}{r^3}$.
Worked: $\nabla\frac{1}{\sqrt{x^2+y^2+z^2}}$; $\frac{\partial}{\partial x}\frac{1}{\sqrt{x^2+y^2+z^2}} = \frac{\sqrt{\cdot}\times0 - 1\times\frac{2x}{2\sqrt{\cdot}}}{x^2+y^2+z^2} = -\frac{x}{(x^2+y^2+z^2)^{3/2}}$; so $\nabla\frac1r = -\frac{x\hat i+y\hat j+z\hat k}{(x^2+y^2+z^2)^{3/2}} = -\frac{\vec r}{r^3}$.

Q5 [t=22:05] [CLASS] (Ex.) Show $(\vec a\cdot\nabla)\vec r = \vec a$, where $\vec a = a_1\hat i+a_2\hat j+a_3\hat k$ (constant).
Answer: $\vec a$.
Worked: $\vec a\cdot\nabla = a_1\frac{\partial}{\partial x}+a_2\frac{\partial}{\partial y}+a_3\frac{\partial}{\partial z}$; applied to $\vec r$: $a_1\hat i+a_2\hat j+a_3\hat k$.

Q6 [t=25:40] [CLASS] (i) Find $\nabla^2\left(\dfrac1r\right)$, $r = \sqrt{x^2+y^2+z^2}$.
Answer (mine): $0$ (the board shows only the set-up $\frac{\partial^2}{\partial x^2}\left[\frac{1}{\sqrt{x^2+y^2+z^2}}\right]+\dots$ before the erase).
Worked (mine): $\frac{\partial^2}{\partial x^2}\frac1r = \frac{3x^2-r^2}{r^5}$; summing over $x,y,z$ gives $\frac{3r^2-3r^2}{r^5} = 0$.

Q7 [t=27:50] [CLASS] (Ex.) Show $\nabla(\vec r\cdot\vec a) = \vec a$ ($\vec a$ constant).
Answer: $\vec a$ (ticked on the board; no working shown).
Worked (mine): $\vec r\cdot\vec a = a_1x+a_2y+a_3z$, gradient $= a_1\hat i+a_2\hat j+a_3\hat k$.

## Class 24: Line integrals and work done (https://www.youtube.com/watch?v=R4DA3pN7doM)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector calculus (line integrals).

### Notes

Curve and tangent
- Smooth curve $C$ from $A$ to $B$; position vector $\vec r$ of a point $P$, neighbouring point $Q$ with $\vec r+\delta\vec r$, arc $PQ = \delta s$.
- As $Q\to P$: $\dfrac{\delta\vec r}{\delta s}\to\dfrac{d\vec r}{ds} = \hat t$, the unit tangent vector.

Line integral
- $\displaystyle\int_A^B \left(\vec F\cdot\frac{d\vec r}{ds}\right)ds = \int_C \vec F\cdot d\vec r$ = line integral; physically the work done by force $\vec F$ along $C$.
- Three kinds of line integral over $C$: (i) $\int_C \phi(\vec r)\,d\vec r$, (ii) $\int_C \vec F(\vec r)\cdot d\vec r$ (ticked: the usual one), (iii) $\int_C \vec F(\vec r)\times d\vec r$.
- For a closed curve made of pieces, $\oint_C = \int_{C_1}+\int_{C_2}$; on each piece substitute the curve equation and its differential and use the piece's limits (in the direction of travel).

### Questions

Q1 [t=20:10] [CLASS] (Work done) $\vec F = (x-y)\hat i + (x+y)\hat j$, $C$: the closed curve formed by $y = x^2$ and $y^2 = x$ (from $(0,0)$ along $C_1: y=x^2$ to $(1,1)$, back along $C_2: x=y^2$). Find $\oint_C \vec F\cdot d\vec r$.
Answer: $\dfrac23$.
Worked: $\int_C\vec F\cdot d\vec r = \int_C (x-y)\,dx + (x+y)\,dy$.
For $C_1$: $y=x^2$, $dy = 2x\,dx$, $x: 0\to1$: $\int_0^1 (x-x^2)\,dx + (x+x^2)2x\,dx = \left[\frac{x^2}{2}-\frac{x^3}{3}+\frac{2x^3}{3}+\frac{2x^4}{4}\right]_0^1 = \frac43$.
For $C_2$: $x=y^2$, $dx = 2y\,dy$, $y: 1\to0$: $\int_1^0 (y^2-y)2y\,dy + (y^2+y)\,dy = -\frac23$.
Total $= \frac43 + \left(-\frac23\right) = \frac23$. (Check, mine: by Green's theorem $\iint (1-(-1))\,dA = 2\cdot\frac13 = \frac23$.)

## Class 25: Reciprocal system review, unit normal MCQ, divergence and curl (https://www.youtube.com/watch?v=pJE93X54SOI)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector algebra (reciprocal system); vector calculus (gradient, divergence, curl).

### Notes

Reciprocal system $\vec a,\vec b,\vec c$ (review)
- $\vec a' = \dfrac{\vec b\times\vec c}{[\vec a\,\vec b\,\vec c]}$ etc., with $[\vec a\,\vec b\,\vec c]\ne0$; $\vec a\cdot\vec a' = \dfrac{[\vec a\,\vec b\,\vec c]}{[\vec a\,\vec b\,\vec c]} = 1$, likewise $\vec b\cdot\vec b' = \dfrac{\vec b\cdot(\vec c\times\vec a)}{[\vec a\,\vec b\,\vec c]} = 1$, $\vec c\cdot\vec c' = \dfrac{\vec c\cdot(\vec a\times\vec b)}{[\vec a\,\vec b\,\vec c]} = 1$ (analogy $2\times\frac12 = 1$).
- (i) $\vec a\cdot\vec a' + \vec b\cdot\vec b' + \vec c\cdot\vec c' = 1+1+1 = 3$.
- For $\hat i,\hat j,\hat k$: $[\hat i\,\hat j\,\hat k] = \begin{vmatrix}1&0&0\\0&1&0\\0&0&1\end{vmatrix} = 1\ne0$; $\hat i\cdot\dfrac{\hat j\times\hat k}{[\hat i\,\hat j\,\hat k]} = \hat j\cdot\dfrac{\hat k\times\hat i}{[\hat i\,\hat j\,\hat k]} = \hat k\cdot\dfrac{\hat i\times\hat j}{[\hat i\,\hat j\,\hat k]} = 1$.
- (Board fragment "(1) $x^2+y^2+z^2 = a^2$" at the top, no working.)

Divergence (vector field $\vec V$ in 3D)
- $\nabla\cdot\vec V = \left(\hat i\frac{\partial}{\partial x}+\hat j\frac{\partial}{\partial y}+\hat k\frac{\partial}{\partial z}\right)\cdot(V_1\hat i+V_2\hat j+V_3\hat k) = \dfrac{\partial V_1}{\partial x}+\dfrac{\partial V_2}{\partial y}+\dfrac{\partial V_3}{\partial z}$ = scalar.
- Interpretation: loss/gain (source or sink); value $+$ve, $-$ve, or $0\Rightarrow$ solenoidal.

Curl
- $\nabla\times\vec V = \left(\hat i\frac{\partial}{\partial x}+\hat j\frac{\partial}{\partial y}+\hat k\frac{\partial}{\partial z}\right)\times(V_1\hat i+V_2\hat j+V_3\hat k) = \begin{vmatrix}\hat i&\hat j&\hat k\\ \frac{\partial}{\partial x}&\frac{\partial}{\partial y}&\frac{\partial}{\partial z}\\ V_1&V_2&V_3\end{vmatrix}$ = vector quantity (like $\vec a\times\vec b$).
- $\nabla\times\vec V = \vec 0\Rightarrow$ irrotational, i.e. conservative field.

### Questions

Q1 [t=14:00] [CLASS] (Ex-1, MCQ) A unit vector normal to the surface $\phi(x,y,z) = xy^3z^2 - 4$ at $(-1,-1,2)$ is
a) b) c) d) (option circles drawn but left blank)
Answer (mine): $\hat n = \dfrac{-\hat i-3\hat j+\hat k}{\sqrt{11}}$ (teacher reaches $\hat n = \dfrac{-4\hat i-12\hat j+4\hat k}{\sqrt{(-4)^2+(-12)^2+4^2}}$ before the board is cleared; same vector).
Worked: $\nabla\phi = \hat i(y^3z^2)+\hat j(3xy^2z^2)+\hat k(2xy^3z)$; at $(-1,-1,2)$: $-4\hat i-12\hat j+4\hat k$; $|\nabla\phi| = \sqrt{176} = 4\sqrt{11}$.

Q2 [t=21:30] [CLASS] (marked "Imp", "DQ1", MCQ) Vector $(x+3y)\hat i + (y-2z)\hat j + (x+az)\hat k$ is solenoidal if
a) $a=2$ b) $a=-2$ c) $a=1$ d) $a=-1$
Answer (mine): b) $a=-2$ (no working on the board before it was cleared).
Worked (mine): $\nabla\cdot\vec V = 1+1+a = 0\Rightarrow a=-2$.

## Class 26: Line, surface and volume integrals; Green's, Stokes' and Gauss divergence theorems (https://www.youtube.com/watch?v=ghrFXoGD3F0)

**Syllabus topic**: Section A Mathematics 3, Vector Analysis: vector calculus (line, surface and volume integrals; curl, divergence).

Format: teacher writes on a lined PDF ("MSC.pdf") and scrolls; black ink = notes/prepared questions, purple = in-class working.

### Notes

Line integral
- $\int_C\vec F\cdot d\vec r$ = line integral; with $\vec F$ = force, $\int_C\vec F\cdot d\vec r$ gives the work done by $\vec F$ along $C$.
- Position vector $\vec r = x\hat i+y\hat j+z\hat k$, $d\vec r = dx\,\hat i+dy\,\hat j+dz\,\hat k$ (in 2D $d\vec r = dx\,\hat i+dy\,\hat j$).

Path independence, conservative and irrotational fields
- $\int_C\vec F\cdot d\vec r$ is path independent $\iff \vec F = \nabla\phi$ for some scalar function $\phi$ ($\vec F$ is conservative); $\phi$ = potential function associated to $\vec F$.
- Then $\int_A^B\vec F\cdot d\vec r = \phi(B)-\phi(A)$ (potential drop), the same along every path from $A$ to $B$.
- Equivalently $\oint_C\vec F\cdot d\vec r = 0$ on every closed path $C$; $\vec F$ is irrotational ($\nabla\times\vec F = \vec 0$).

Green's theorem (plane), $\vec F = F_1\hat i+F_2\hat j$, $C$ the boundary of region $R$ (anticlockwise)
- (1) $\displaystyle\oint_C F_1\,dx+F_2\,dy = \iint_R\left(\frac{\partial F_2}{\partial x}-\frac{\partial F_1}{\partial y}\right)dx\,dy$.
- (2) Area of $R$ $= \dfrac12\displaystyle\oint_C(x\,dy-y\,dx)$.

Surface integral
- $\displaystyle\iint_S\vec F\cdot\hat n\,ds$ (or $\iint_S\vec F\cdot d\vec s$), $\hat n$ = unit outward normal to $S$, $\hat n = \dfrac{\nabla\phi}{|\nabla\phi|}$ for the surface $\phi = c$. Called the surface integral or flux of $\vec F$ through $S$.

Stokes' theorem ($S$ an open surface with boundary curve $C$)
- $\displaystyle\oint_C\vec F\cdot d\vec r = \iint_S(\nabla\times\vec F)\cdot\hat n\,ds$.
- The 2D version of Stokes' theorem is Green's theorem.

Gauss divergence theorem ($S$ closed surface enclosing volume $V$, an "object")
- $\displaystyle\iint_S\vec F\cdot\hat n\,ds = \iiint_V(\nabla\cdot\vec F)\,dV = \iiint_V(\nabla\cdot\vec F)\,dx\,dy\,dz$.

### Questions

Q1 [t=04:25] [CLASS] $\vec F = x\hat i+y\hat j$, $C$ is $y=x^2$ from $(0,0)$ to $(1,1)$. Find $\int_C\vec F\cdot d\vec r$.
Answer: $1$.
Worked: $\int_C(x\,dx+y\,dy) = \left[\frac{x^2}{2}\right]_0^1+\left[\frac{y^2}{2}\right]_0^1 = \frac12+\frac12 = 1$.

Q2 [t=04:38] [CLASS] Same curve, $\vec F = y\hat i+x\hat j$. Find $\int_C\vec F\cdot d\vec r$.
Answer (mine): $1$ (board shows the set-up only).
Worked: $y = x^2$, $dy = 2x\,dx$: $\int_C y\,dx+x\,dy = \int_0^1x^2\,dx+\int_0^1x\cdot2x\,dx = \frac13+\frac23 = 1$ (also $\vec F = \nabla(xy)$, so $= xy\big|_{(0,0)}^{(1,1)} = 1$).

Q3 [t=21:10] [CLASS] $\oint_C(y\,dx+2x\,dy) = ?$ where $C$ is $x^2+y^2 = 9$.
Answer: $9\pi$.
Worked (Green): $F_1 = y$, $F_2 = 2x$: $\iint_R\left(\frac{\partial(2x)}{\partial x}-\frac{\partial y}{\partial y}\right)dx\,dy = \iint_R1\,dx\,dy$ = area of $R$ $= \pi(3)^2 = 9\pi$.

Q4 [t=23:20] [CLASS] $\oint_C(2y\,dx-3x\,dy) = ?$ where $C$ is the boundary of the triangle with vertices $(0,0),(3,0),(0,2)$.
Answer: $-15$.
Worked: $\iint_R\left(\frac{\partial(-3x)}{\partial x}-\frac{\partial(2y)}{\partial y}\right)dx\,dy = -5\iint_R dx\,dy = -5\times\frac12\times3\times2 = -15$.

Q5 [t=24:00] [CLASS] $\oint_C(y\,dx+3x\,dy)$ where $C$ is the boundary of the square with vertices $(0,0),(2,0),(0,2),(2,2)$.
Answer: $8$.
Worked: $\iint_R\left(\frac{\partial(3x)}{\partial x}-\frac{\partial y}{\partial y}\right)dx\,dy = 2\iint_R dx\,dy = 2\times(2\times2) = 8$.

Q6 [t=24:40] [CLASS] If $\vec F$ is conservative, then $\oint_C\vec F\cdot d\vec r = ?$ where $C$ is given by $x = a\cos\theta$, $y = a\sin\theta$, $0\le\theta\le2\pi$.
Answer: $0$ ($C$ is a closed curve, a circle).

Q7 [t=27:50] [CLASS] (Surface integral 1) $\iint_S\vec F\cdot\hat n\,ds$ where $\vec F = x\hat i+y\hat j+z\hat k$ and $S$ is the surface of $x^2+y^2+z^2 = 1$.
Answer: $4\pi$.
Worked (Gauss divergence): $\iiint_V(\nabla\cdot\vec F)\,dV = \iiint_V3\,dV = 3\times\text{volume} = 3\times\frac43\pi(1)^3 = 4\pi$.

Q8 [t=29:50] [CLASS] (Surface integral 2) $\iint_S\vec F\cdot\hat n\,ds$ where $\vec F = 2x\hat i+3y\hat j-4z\hat k$ and $S$ is the closed surface $x=0,x=2$; $y=0,y=2$; $z=0,z=2$.
Answer: $8$.
Worked: $\nabla\cdot\vec F = 2+3-4 = 1$; $\iiint_V1\,dV = 2\times2\times2 = 8$.
