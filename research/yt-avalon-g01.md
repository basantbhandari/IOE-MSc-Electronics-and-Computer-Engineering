# Avalon Space, IOE MSc Entrance Preparation: Mathematics classes 1-6 (group g01)

- Group: g01
- Classes: Mathematics 1-6
- Topics: 2D/3D coordinate geometry (classes 1-5); sets and functions, polynomials, sequence and series (class 6)
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 1: https://www.youtube.com/watch?v=XpWgvojJzME (25:29)
  - Class 2: https://www.youtube.com/watch?v=z2c23rjlkiM (17:29)
  - Class 3: https://www.youtube.com/watch?v=n0N0mvBDXYg (24:59)
  - Class 4: https://www.youtube.com/watch?v=en6rxrPKmOo (19:51)
  - Class 5: https://www.youtube.com/watch?v=4b9pOQmOryc (33:41)
  - Class 6: https://www.youtube.com/watch?v=gMvt4RExWIA (10:47)
- Method: all content read from on-screen handwriting (Zoom whiteboard recordings); captions not used.
  Timestamps are video time of the frame where the item is fully visible.

## Class 1: 2D coordinate geometry, general second-degree equation and conics (https://www.youtube.com/watch?v=XpWgvojJzME)

**Notes**

General equation of second degree
- $f(x,y) = ax^2 + 2hxy + by^2 + 2gx + 2fy + c = 0$ (degree 2 in $x$ and $y$) is the general equation of
  a straight line pair, circle, parabola, ellipse, hyperbola, rectangular hyperbola (the possible loci).
- $\Delta = \begin{vmatrix} a & h & g \\ h & b & f \\ g & f & c \end{vmatrix}$
  ($= abc + 2fgh - af^2 - bg^2 - ch^2$).
  - $\Delta = 0 \Rightarrow$ a pair of straight lines.
  - $\Delta \ne 0,\ a = b,\ h = 0 \Rightarrow$ circle.
  - $\Delta \ne 0,\ a \ne b,\ h^2 = ab \Rightarrow$ parabola.
  - $\Delta \ne 0,\ a \ne b,\ h^2 < ab \Rightarrow$ ellipse.
  - $\Delta \ne 0,\ a \ne b,\ h^2 > ab \Rightarrow$ hyperbola.

Locus from parametric form (eliminate the parameter)
- Standard curves listed: $y^2 = 4ax$, $x^2 = 4ay$, $x^2 + y^2 = a^2$, $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$,
  $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$, and rectangular hyperbolas $xy = c^2$, $x^2 - y^2 = a^2$.
- (i) $x = a\cos\theta,\ y = a\sin\theta,\ 0 \le \theta \le 2\pi$: use $\cos^2\theta + \sin^2\theta = 1$
  $\Rightarrow x^2 + y^2 = a^2$ (any point on the circle).
- (ii) $x = a\cos\theta,\ y = b\sin\theta$ $\Rightarrow \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$; any point on the
  ellipse is $(a\cos\theta, b\sin\theta)$.
- (iii) $x = a\sec\theta,\ y = b\tan\theta$: use $\sec^2\theta - \tan^2\theta = 1$
  $\Rightarrow \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Also $(a\cosh\theta, b\sinh\theta)$ via
  $\cosh^2\theta - \sinh^2\theta = 1$.
- (iv) $x = ct,\ y = c/t \Rightarrow xy = c^2$.
- (v) Any point on $y^2 = 4ax$ is $(at^2, 2at)$: check $(2at)^2 = 4a\cdot at^2 = 4a^2t^2$.

Eccentricity (focus-directrix definition)
- For a point $P$ on the conic, focus $S$, foot $M$ of the perpendicular to the directrix: $\frac{PS}{PM} = e$.
- $e = 0 \Rightarrow$ circle; $e = 1 \Rightarrow$ parabola; $e < 1 \Rightarrow$ ellipse; $e > 1 \Rightarrow$ hyperbola;
  $e = \sqrt{2} \Rightarrow$ rectangular hyperbola.
- Ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$: $b^2 = a^2(1 - e^2)$.
  Hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$: $b^2 = a^2(e^2 - 1)$.

**Questions**

Q1 [t=10:40] [CLASS] (marked "Imp." no. 8) The locus $6x^2 - 7xy - 3y^2 - 2x - 8y - 6 = 0$ is
a) circle (the board first read "a pair of st. lines", struck out and replaced by "circle") b) ellipse c) hyperbola d) st. lines
Answer: c) hyperbola (teacher brackets option c).
Worked: $a = 6,\ b = -3,\ h = -7/2,\ g = -1,\ f = -4,\ c = -6$; $\Delta = 121/2 \ne 0$; $h^2 = 49/4 > ab = -18$
$\Rightarrow$ hyperbola (sympy check: $\Delta = 121/2$).

Q2 [t=13:10] [CLASS] Find the locus of $x = t + \frac{1}{t},\ y = t - \frac{1}{t},\ t \ne 0$.
Answer: $x^2 - y^2 = 4$ (rectangular hyperbola).
Worked: $x^2 - y^2 = (t + 1/t)^2 - (t - 1/t)^2 = 4$ (sympy check: 4).

Q3 [t=15:25] [CLASS] Find the locus of $x = t^2 + t + 1,\ y = t^2 - t + 1$.
Answer: $\frac{x+y}{2} = \left(\frac{x-y}{2}\right)^2 + 1$, i.e. $(x - y)^2 = 2(x + y) - 4$, a parabola.
Worked: (1)+(2): $x + y = 2t^2 + 2 \Rightarrow \frac{x+y}{2} = t^2 + 1$; (1)-(2): $x - y = 2t \Rightarrow t = \frac{x-y}{2}$; substitute.
(Parabola: $a = b = 1,\ h = -1,\ h^2 = ab$, $\Delta = -4 \ne 0$; sympy check.)

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: two-dimensional coordinate geometry (conics, locus).

## Class 2: 2D coordinate geometry, ellipse/hyperbola geometry and tangents (https://www.youtube.com/watch?v=z2c23rjlkiM)

**Notes**

Parametric locus with $t = \tan\theta$
- $x = a\frac{1 - t^2}{1 + t^2},\ y = \frac{2bt}{1 + t^2}$: put $t = \tan\theta$, so $\frac{1 - \tan^2\theta}{1 + \tan^2\theta} = \cos 2\theta$
  and $\frac{2\tan\theta}{1 + \tan^2\theta} = \sin 2\theta$; $x = a\cos 2\theta,\ y = b\sin 2\theta$; with
  $\cos^2 2\theta + \sin^2 2\theta = 1$: $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ (ellipse).

Ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a > b$ (sketch)
- Vertices $(\pm a, 0)$, ends of minor axis $(0, \pm b)$, foci $(\pm ae, 0)$, directrices $x = \pm a/e$.
- $b^2 = a^2(1 - e^2)$ for the ellipse; $b^2 = a^2(e^2 - 1)$ for the hyperbola.
- If $a < b$ the major axis is along the $y$-axis (vertical ellipse).

Tangent at a given point $(x_1, y_1)$ (replace $x^2 \to xx_1$, $y^2 \to yy_1$, $2x \to x + x_1$, $2y \to y + y_1$)
- Circle $x^2 + y^2 = a^2$: tangent $xx_1 + yy_1 = a^2$ (a line).
- Ellipse: $\frac{xx_1}{a^2} + \frac{yy_1}{b^2} = 1$.
- Parabola $y^2 = 4ax$: $yy_1 = 2a(x + x_1)$.
- Circle $x^2 + y^2 + 2gx + 2fy + c = 0$: $xx_1 + yy_1 + g(x + x_1) + f(y + y_1) + c = 0$.

Point not given: use any (parametric) point
- Condition for $y = mx + c$ to be a tangent to $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$: tangent at $(a\cos\theta, b\sin\theta)$ is
  $\frac{x}{a}\cos\theta + \frac{y}{b}\sin\theta = 1$; compare with $mx - y + c = 0$:
  $\frac{\cos\theta/a}{m} = \frac{\sin\theta/b}{-1} = \frac{-1}{c}$ (board shows the comparison; last line cut off), then
  $\cos^2\theta + \sin^2\theta = 1 \Rightarrow c^2 = a^2m^2 + b^2$ (result derived by me; sympy discriminant check gives
  $a^2m^2 + b^2 - c^2 = 0$).
- Same method listed for $y^2 = 4ax$ (parabola).

**Questions**

Q1 [t=03:15] [CLASS] Find the locus of $x = \frac{a(1 - t^2)}{1 + t^2},\ y = \frac{2bt}{1 + t^2}$.
Answer: $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, an ellipse (teacher's answer "Ellipse").
Worked: $t = \tan\theta \Rightarrow x = a\cos 2\theta,\ y = b\sin 2\theta$ (sympy check).

Q2 [t=03:15] [CLASS] For the same curve, $\frac{dy}{dx} = ?$ (written on board, not solved on screen)
Answer (mine): $\frac{dy}{dx} = -\frac{b(1 - t^2)}{2at} = -\frac{b}{a}\cot 2\theta$.
Worked: $\frac{dx}{dt} = \frac{-4at}{(1+t^2)^2}$, $\frac{dy}{dt} = \frac{2b(1-t^2)}{(1+t^2)^2}$ (sympy check).

Q3 [t=17:25] [CLASS] Condition that $y = mx + c$ is a tangent to $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$.
Answer (mine; board cut off before the final line): $c^2 = a^2m^2 + b^2$.
Worked: see Notes.

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: two-dimensional coordinate geometry (ellipse, hyperbola, tangents).

## Class 3: 3D coordinate geometry, direction ratios/cosines, angle between lines and planes (https://www.youtube.com/watch?v=n0N0mvBDXYg)

**Notes**

Direction ratios and direction cosines of $PQ$, $P(x_1, y_1, z_1)$, $Q(x_2, y_2, z_2)$
- (i) Direction ratios: $a_1 = x_2 - x_1,\ b_1 = y_2 - y_1,\ c_1 = z_2 - z_1$.
- (ii) Direction cosines: $\frac{x_2 - x_1}{PQ},\ \frac{y_2 - y_1}{PQ},\ \frac{z_2 - z_1}{PQ}$.
- Line equally inclined to the axes: $l = m = n$; $\frac{l}{1} = \frac{m}{1} = \frac{n}{1} \Rightarrow \frac{l^2}{1} = \frac{m^2}{1} = \frac{n^2}{1} = \frac{l^2 + m^2 + n^2}{3} = \frac{1}{3}$
  $\Rightarrow l = m = n = \pm\frac{1}{\sqrt{3}}$.

(iii) "Imp." Two lines $PQ$, $RS$ with direction ratios $a_1, b_1, c_1$ and $a_2, b_2, c_2$
- Perpendicular: $a_1a_2 + b_1b_2 + c_1c_2 = 0$.
- Parallel: $\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$.
- Angle: $\cos\theta = \frac{a_1a_2 + b_1b_2 + c_1c_2}{\sqrt{a_1^2 + b_1^2 + c_1^2}\,\sqrt{a_2^2 + b_2^2 + c_2^2}}$.
- With direction cosines $l_1, m_1, n_1$ and $l_2, m_2, n_2$: $\cos\theta = l_1l_2 + m_1m_2 + n_1n_2$.

Plane
- Plane $ax + by + cz + d = 0$: $a, b, c$ are direction ratios of the normal to the plane
  (compare the straight line $ax + by + c = 0$ in 2D).
- Angle between planes means the angle between their normals:
  for $a_1x + b_1y + c_1z + d_1 = 0$ and $a_2x + b_2y + c_2z + d_2 = 0$,
  $\cos\theta = \frac{a_1a_2 + b_1b_2 + c_1c_2}{\sqrt{\sum a_1^2 \times \sum a_2^2}}$; perpendicular if $a_1a_2 + b_1b_2 + c_1c_2 = 0$.
- "Imp." Image of a point $P(x_1, y_1, z_1)$ in the plane $ax + by + cz + d = 0$: the image $P'(x_2, y_2, z_2)$ is
  unknown; the midpoint $M\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}, \frac{z_1 + z_2}{2}\right)$ lies on the plane
  (and $PP'$ is along the normal). Board stops here; the closed form
  $\frac{x_2 - x_1}{a} = \frac{y_2 - y_1}{b} = \frac{z_2 - z_1}{c} = \frac{-2(ax_1 + by_1 + cz_1 + d)}{a^2 + b^2 + c^2}$ is the
  standard result (added by me, not on screen).

**Questions**

Q1 [t=20:30] [CLASS] (Ex-1) The value of $k$ for which the planes $2x + 3y + 4z = 7$ and $2x - ky + 5z = 9$ will be perpendicular is
a) b) c) d) (option values not written on screen)
Answer (mine): $k = 8$.
Worked: $2\cdot 2 + 3(-k) + 4\cdot 5 = 24 - 3k = 0$ (sympy check).

Q2 [t=22:05] [CLASS] (Ex.) The equation of the plane through $(1, 2, 3)$ parallel to $3x + 4y - 5z = 0$ is
a) $3x + 4y - 5z - 4 = 0$ b) $3x + 4y - 5z + 4 = 0$ c) $3x + 4y + 5z + 4 = 0$ d) $3x + 4y + 5z - 4 = 0$
Answer (mine): b) $3x + 4y - 5z + 4 = 0$.
Worked: parallel plane $3x + 4y - 5z + d = 0$ through $(1, 2, 3)$: $3 + 8 - 15 + d = 0 \Rightarrow d = 4$ (sympy check).

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: three-dimensional coordinate geometry (direction ratios/cosines, lines, planes).

## Class 4: 3D coordinate geometry, image of a point, lines in 3D, angle between line and plane (https://www.youtube.com/watch?v=en6rxrPKmOo)

**Notes**

Image of a point in a plane (continued from class 3)
- Image $P'(x_2, y_2, z_2)$ of $P(x_1, y_1, z_1)$ in $ax + by + cz + d = 0$: midpoint
  $\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}, \frac{z_1 + z_2}{2}\right)$ lies on the plane; check options by substituting the midpoint.

Lines (3D)
- A line is the intersection of two planes: $a_1x + b_1y + c_1z + d_1 = 0 = a_2x + b_2y + c_2z + d_2$.
- Symmetric form of a straight line through $(x_1, y_1, z_1)$ with direction $(l, m, n)$:
  $\frac{x - x_1}{l} = \frac{y - y_1}{m} = \frac{z - z_1}{n} = r$ (say), $r \ne 0$.
- Parametric (general point): $x = x_1 + lr,\ y = y_1 + mr,\ z = z_1 + nr$. To find where a line meets a plane,
  substitute the general point into the plane and solve for $r$.

Angle between a line and a plane
- If $\theta$ is the angle between the line and the plane, the line makes $90^\circ - \theta$ with the normal $N$.
- $\cos(90^\circ - \theta) = \sin\theta = \frac{a_1a_2 + b_1b_2 + c_1c_2}{\sqrt{a_1^2 + b_1^2 + c_1^2}\,\sqrt{a_2^2 + b_2^2 + c_2^2}}$, where
  $(a_1, b_1, c_1)$ = line direction ratios, $(a_2, b_2, c_2)$ = plane normal.
- Line parallel to plane: direction $\perp$ normal, $a_1a_2 + b_1b_2 + c_1c_2 = 0$.

**Questions**

Q1 [t=01:25] [CLASS] The image of the point $(1, 3, 4)$ in the plane $2x - y + z + 3 = 0$ is
a) $(3, 5, 2)$ b) $(3, -5, 2)$ c) $(-3, 5, -2)$ d) $(-3, 5, 2)$
Answer: d) $(-3, 5, 2)$ (ticked on screen).
Worked: midpoint of $(1,3,4)$ and $(-3,5,2)$ is $(-1, 4, 3)$: $-2 - 4 + 3 + 3 = 0$, on the plane; $PP' = (-4, 2, -2) \parallel (2, -1, 1)$ (sympy check).

Q2 [t=10:25] [CLASS] ("Imp.") The point where the line $\frac{x - 1}{2} = \frac{y - 2}{-3} = \frac{z + 3}{4}$ meets the plane $2x + 4y - z + 1 = 0$ is
a) $(\frac{10}{3}, \frac{3}{2}, \frac{5}{3})$ b) $(\frac{10}{3}, -\frac{3}{2}, \frac{5}{3})$ c) $(-\frac{10}{3}, \frac{3}{2}, \frac{5}{3})$ d) $(\frac{10}{3}, \frac{3}{2}, -\frac{5}{3})$
Answer: b) $(\frac{10}{3}, -\frac{3}{2}, \frac{5}{3})$ (marked on screen).
Worked: $x = 1 + 2r,\ y = 2 - 3r,\ z = -3 + 4r$; $2(1 + 2r) + 4(2 - 3r) - (-3 + 4r) + 1 = 14 - 12r = 0 \Rightarrow r = 7/6$ (sympy check).

Q3 [t=16:50] [CLASS] The angle between the line $\frac{x + 1}{2} = \frac{y}{3} = \frac{z - 3}{6}$ and the plane $3x + y + z = 7$ is
a) $\sin^{-1}\frac{13}{7\sqrt{11}}$ b) $\cos^{-1}\frac{13}{7\sqrt{11}}$ c) $\sin^{-1}\frac{15}{7\sqrt{11}}$ d) $\cos^{-1}\frac{15}{7\sqrt{11}}$
Answer: c) $\sin^{-1}\frac{15}{7\sqrt{11}}$ (ticked on screen).
Worked: $\sin\theta = \frac{2\cdot 3 + 3\cdot 1 + 6\cdot 1}{\sqrt{4 + 9 + 36}\,\sqrt{9 + 1 + 1}} = \frac{15}{7\sqrt{11}}$ (sympy check).

Q4 [t=18:25] [CLASS] (Ex-1, repeat of class 3 Q1 with options) The value of $k$ for which the planes $2x + 3y + 4z = 7$ and $2x - ky + 5z = 9$ will be perpendicular is
a) $k = 6$ b) $k = 8$ c) $k = 7$ d) $k = 9$
Answer: b) $k = 8$ (ticked on screen; agrees with my sympy check).
Worked: $4 - 3k + 20 = 0$.

Q5 [t=19:45] [CLASS] (Ex-2) The value of $k$ so that the line $\frac{x - 2}{2} = \frac{y + 3}{5} = \frac{z - 5}{k}$ is parallel to the plane $2x - 3y + z = 3$ is
a) $k = 9$ b) $k = 10$ c) $k = 11$ d) $k = 8$
Answer: c) $k = 11$ (ticked on screen).
Worked: $2\cdot 2 + 5(-3) + k\cdot 1 = 0 \Rightarrow k = 11$ (sympy check).

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: three-dimensional coordinate geometry (planes, lines, line-plane angle, image of a point).


## Class 5: 3D coordinate geometry, shortest distance between skew lines, sphere, great circle (https://www.youtube.com/watch?v=4b9pOQmOryc)

Boards re-picked with an erase/scroll detector (5 s sampling); the 150 s keyframes missed several boards. The first ~1 min is the channel intro.

**Notes**

Shortest distance (S.D.) between two skew lines (t=02:30-12:10)
- Lines $AB: \frac{x - x_1}{l_1} = \frac{y - y_1}{m_1} = \frac{z - z_1}{n_1}$ through $M(x_1, y_1, z_1)$ and $CD: \frac{x - x_2}{l_2} = \frac{y - y_2}{m_2} = \frac{z - z_2}{n_2}$ through $N(x_2, y_2, z_2)$.
  $PP'$ is the common perpendicular, with direction cosines $l, m, n$.
- S.D. $= PP'$ = projection of $MN$ on $PP'$:
  $\text{S.D.} = (x_2 - x_1)l + (y_2 - y_1)m + (z_2 - z_1)n$ (take the absolute value).
- To find $l, m, n$: $PP' \perp AB$: $ll_1 + mm_1 + nn_1 = 0$ ...(1); $PP' \perp CD$: $ll_2 + mm_2 + nn_2 = 0$ ...(2).
  By cross-multiplication $\frac{l}{m_1n_2 - m_2n_1} = \frac{m}{n_1l_2 - n_2l_1} = \frac{n}{l_1m_2 - l_2m_1}$.
- Converting direction ratios to direction cosines: if $\frac{l}{a} = \frac{m}{b} = \frac{n}{c}$ then
  $l = \frac{\pm a}{\sqrt{a^2 + b^2 + c^2}},\ m = \frac{\pm b}{\sqrt{a^2 + b^2 + c^2}},\ n = \frac{\pm c}{\sqrt{a^2 + b^2 + c^2}}$.
- No numerical S.D. example was worked on screen.

Sphere (t=15:35)
- Circle $(x - h)^2 + (y - k)^2 = a^2$ extends to the sphere $(x - \alpha)^2 + (y - \beta)^2 + (z - \gamma)^2 = a^2$ (centre $(\alpha, \beta, \gamma)$, radius $a$).
- General form: $S: x^2 + y^2 + z^2 + 2ux + 2vy + 2wz + d = 0$; centre $(-u, -v, -w)$, radius $\sqrt{u^2 + v^2 + w^2 - d}$
  (analogue of the circle radius $\sqrt{g^2 + f^2 - c}$; half the coefficient of $x$ gives $u$).
  (corrected: at 15:35 the board shows $x^2 + y^2 + z^2 + 2ux + 2vy + 2wz = a^2$, which omits the constant $u^2 + v^2 + w^2$; the general form above is the one written at 24:50.)
- Circle in space = intersection of sphere $S = 0$ and plane $P = 0$; any sphere through that circle: $S + \lambda P = 0$.
- Great circle ("Imp."): the circle is a great circle when the centre of the sphere lies in the plane.
- Sphere on the diameter joining $A(x_1, y_1, z_1)$ and $B(x_2, y_2, z_2)$ (t=32:48):
  $(x - x_1)(x - x_2) + (y - y_1)(y - y_2) + (z - z_1)(z - z_2) = 0$ (angle in a semicircle: $PA \perp PB$).

**Questions**

Q1 [t=15:35] [CLASS] (Ex-1) The equation of the sphere with centre $(-1, 2, 1)$ and passing through $(0, 0, 0)$ is
a) b) c) d) (option circles drawn, options not written)
Answer: $x^2 + y^2 + z^2 + 2x - 4y - 2z = 0$ (written on screen; agrees with my sympy check).
Worked: $r^2 = 1 + 4 + 1 = 6$; $(x + 1)^2 + (y - 2)^2 + (z - 1)^2 = 6$.

Q2 [t=21:10-27:45] [CLASS] (Ex-1, "Great circle") $S: x^2 + y^2 + z^2 + 10y - 4z - 8 = 0$, $P: x + y + z = 3$. [stem only partly stated on screen: the board shows $S$, $P$ and "Great circle"; most likely "find the sphere for which the circle $S = 0, P = 0$ is a great circle"]
Teacher's working: $x^2 + y^2 + z^2 + 10y - 4z - 8 + \lambda(x + y + z - 3) = 0$; "To find $\lambda$": substitutes the centre $(0, -5, 2)$ of $S$:
$0 + 25 + 4 + 10(-5) - 4(2) - 8 + \lambda(0 + (-5) + 2 - 3) = 0$, then "$\lambda =$" left blank (board scrolled away).
Answer (mine): $\lambda = -4$, sphere $x^2 + y^2 + z^2 - 4x + 6y - 8z + 4 = 0$ (sympy check).
Worked: centre of $S + \lambda P$ is $(-\frac{\lambda}{2}, -\frac{10 + \lambda}{2}, \frac{4 - \lambda}{2})$; it must lie on $P$: $-\frac{3\lambda}{2} - 3 = 3 \Rightarrow \lambda = -4$.
Disagreement: the on-screen substitution of $(0, -5, 2)$ (centre of $S$) into $S + \lambda P$ would give $\lambda = -37/6$, which forces the new sphere through the old centre; that is not the great-circle condition. The rule the teacher stated ("centre of the sphere lies in the plane") gives $\lambda = -4$, which I take as correct.

Q3 [t=28:20-33:39] [CLASS] (Ex-1) Equation of a sphere with diameter ends $(2, -3, 4)$ and $(-1, 0, 5)$ is
Answer: $x^2 + y^2 + z^2 - x + 3y - 9z + 18 = 0$ (final line on screen; agrees with my sympy check).
Worked: $(x - 2)(x + 1) + (y + 3)(y - 0) + (z - 4)(z - 5) = 0$.
Note: an earlier line on screen under the stem reads $x^2 + y^2 + z^2 - 3x + 3y - 9z\ \ldots = 0$ [partly illegible]; the $-3x$ is wrong (the $x$ coefficient is $-(2 + (-1)) = -1$), the final line is right.

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: three-dimensional coordinate geometry (skew lines, sphere).

## Class 6: Sets and functions, polynomials, sequence and series (https://www.youtube.com/watch?v=gMvt4RExWIA)

Overview class: a handwritten board (00:20-07:00), then prepared slides flipped quickly (09:10-10:47); the video looks edited (slides jump between questions).

**Notes**

Sets, relations and functions (t=06:55)
- Set algebra (De Morgan): $\overline{A \cup B} = A' \cap B'$.
- $A = \{1, 2, 3, 4\}$, $B = \{a, b, c\}$ (arrow diagram). A relation from $A$ to $B$ is a function only if every element of $A$ has exactly one image:
  $\{(1, a), (1, b), (2, c), (3, b), (4, a)\}$: not a function (1 has two images);
  $\{(1, a), (2, a), (3, b)\}$: not a function (4 has no image);
  $\{(1, a), (2, a), (3, c), (4, a)\}$: a function (many-one).
- Topics listed for functions: domain and range; types of functions.

Polynomials (t=06:55)
- Quadratic with given roots: $x^2 - (\text{sum of roots})x + \text{product} = 0$.
- Symmetric functions of roots $\alpha, \beta$: $\alpha^2 \pm \beta^2$, $\alpha^3 \pm \beta^3$ (listed).
- Equation whose roots are $k$ times the roots of $f(x) = 0$: $f(x/k) = 0$.
- Complex numbers: listed as a topic only.

Sequence, series, progression (slides, t=09:10)
- Sequence: arrangement of numbers in some rule or order ($2^3, 3^5, 4^7, \ldots$; $5, 8, 12, 17, \ldots$).
- Series: sum of the members of a sequence ($6^{1/2} + 9^{1/4} + 12^{1/8} + \cdots$; $3 + 6 + 9 + \cdots$).
- Progression: sequence or series with a constant ratio or difference between consecutive terms ($\frac12, 1, 2, 4, \ldots$; $2 + 6 + 10 + 14 + 18$).
- Formula table:
  - A.P.: $t_n = a + (n - 1)d$, last term $l = a + (n - 1)d$, $S_n = \frac n2\{2a + (n - 1)d\} = \frac n2(a + l)$, mean of $a, b$: $\frac{a + b}{2}$.
  - G.P.: $t_n = ar^{n-1}$, $S_n = \frac{a(r^n - 1)}{r - 1}$ for $r > 1$, $S_n = \frac{a(1 - r^n)}{1 - r}$ for $r < 1$, mean $\sqrt{ab}$.
  - H.P.: change to A.P.; mean $\frac{2ab}{a + b}$.
  - Infinite G.P.: $S_\infty = \frac{a}{1 - r}$.
  - A.G. series: $S_\infty = \frac{a}{1 - r} + \frac{dr}{(1 - r)^2}$ for $|r| < 1$.
- About arithmetic series (t=09:40-09:43):
  1. If $S_n$ is the sum of an A.P., $t_n = S_n - S_{n-1}$ (e.g. $t_{10} = S_{10} - S_9$).
  2. If $A$ is the A.M. between $a$ and $b$, the sum of $n$ A.M.s between $a$ and $b$ is $nA$.
  3. If the $p$th term of an A.P. is $q$ and the $q$th term is $p$, then $t_{p+q} = 0$ and $t_r = p + q - r$ (example on screen: $t_4 = 6, t_6 = 4 \Rightarrow t_{10} = 0$).
  4. If $p\,t_p = q\,t_q$ in an A.P., then $t_{p+q} = 0$.
  5. If $S_p = q$ and $S_q = p$ for an A.P., then $S_{p+q} = -(p + q)$.
  6. If $S_p = S_q$ for an A.P., then $S_{p+q} = 0$.
  ("Very important" slide repeats 3-6 as items 9-12.)
- Trick from Q6: if $t_p = \frac1q$ and $t_q = \frac1p$ in an A.P., then $a = d = \frac{1}{pq}$ and $t_{pq} = 1$ (shown: $t_7 = \frac14, t_4 = \frac17 \Rightarrow t_{28} = 1$; $t_6 = \frac15, t_5 = \frac16 \Rightarrow t_{30} = 1$).
- About geometric series (t=10:46):
  1. Three terms in G.P.: $\frac ar, a, ar$.
  2. If in a G.P. $t_p = p$ and $t_q = q$, then $t_n = \left(\frac{p^{n-q}}{q^{n-p}}\right)^{\frac{1}{p-q}}$ (corrected: slide reads "$t_p = t_q$"; the formula holds for $t_p = p, t_q = q$, sympy check with $p = 2, q = 4$).
  3. If $a, b, c$ are the $p$th, $q$th, $r$th terms of a G.P., then $a^{q-r} b^{r-p} c^{p-q} = 1$.
  4. If $a \in \mathbb N$: $a + aa + aaa + \cdots$ ($n$ terms) $= \frac{a}{81}(10^{n+1} - 9n - 10)$ (e.g. $5 + 55 + 555 + \cdots$); $.a + .aa + .aaa + \cdots = \frac{a}{81}(9n - 1 + 10^{-n})$. (First formula checked numerically for $a = 5$, $n = 1..4$.)
  5. If $p, q, r$ are in A.P., then the $p$th, $q$th, $r$th terms of a G.P. are in G.P.

**Questions**

Q1 [t=06:55] [CLASS] The equation whose roots are 3 times the roots of $5x^2 - 2x + 3 = 0$ is:
Working on screen: $5\left(\frac x3\right)^2 - 2\left(\frac x3\right) + 3 = 0$ (not finished).
Answer (mine): $5x^2 - 6x + 27 = 0$ (sympy check).

Q2 [t=08:45] [CLASS] The $n$th term of the series $2 + 6 + 12 + 20 + \cdots$ is:
a) $n(n - 1)$ b) $n(n + 2)$ c) $n(n + 1)$ d) $n^2 + 4$
Answer (mine): c) $n(n + 1)$ (teacher tests $n = 2$ on screen; no tick shown; sympy check).

Q3 [t=09:12] [CLASS] (slide "Question 1") Which of the following is a progression?
a) $1^2, 2^2, 3^2, 4^2, \ldots$ b) $3^4 + 6^8 + 12^{16} + \cdots$ c) $2, \frac45, \frac{8}{25}, \ldots$ d) $6 + 18 + 162 + \cdots$
Answer: c) (ticked; common ratio $\frac25$). Screen notes: a) sequence (differences 3, 5 not constant), b) series, d) series ($18/6 \ne 162/18$).

Q4 [t=09:48] [CLASS] (slide "Question 6") If the 7th term of an A.P. is $\frac14$ and the 4th term is $\frac17$, then the 28th term is:
a) 1 b) 3 c) 11 d) 28
Answer: a) 1 (ticked; agrees with my sympy check).
Worked: $a + 6d = \frac14$, $a + 3d = \frac17 \Rightarrow 3d = \frac{3}{28}$, $a = d = \frac{1}{28}$, $t_{28} = a + 27d = 1$.

Q5 [t=09:50-10:36] [CLASS] (slide "Question 11") The sum of the series $3 + 7 + 14 + 24 + 37 + \cdots$ to $n$ terms is:
a) $\frac12(3n^2 - n + 4)$ b) $\frac n2(3n^2 + n + 4)$ c) $\frac12(n^2 - n + 4)$ d) $\frac n2(n^2 + n + 4)$
Teacher's working: test $n = 2$: $3 + 7 = 10$ (no option ticked on screen).
Answer (mine): d) $\frac n2(n^2 + n + 4)$ (sympy check: gives 3, 10, 24, 48, 85).
Worked: differences $4, 7, 10, 13$ are in A.P., so $t_n = \frac12(3n^2 - n + 4)$ (that is option a, a trap) and $S_n = \sum t_n = \frac n2(n^2 + n + 4)$; at $n = 2$ only d) gives 10.

**Syllabus topic**: Section A Mathematics 1, Basic Mathematics: sets and functions; Algebra: polynomials (relations between roots and coefficients), sequence and series (A.P., G.P., H.P., A.G. series).
