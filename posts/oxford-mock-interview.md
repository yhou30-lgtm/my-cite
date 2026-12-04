---
title: "An Oxford Mathematics Mock Interview: 8 Questions, 8 Mathematical Challenges"
date: 2026-12-04
tags: Mathematics
summary: Eight Oxford-style problems on proof, geometry, functions, probability, combinatorics, sequences and optimisation, each with a full solution and the idea behind it.
---
Oxford Mathematics interviews are built to test how you think, not what you have memorised. The interviewer gives you a problem you have probably not seen, watches how you start, and nudges you when you are stuck. Getting the right answer matters, but explaining why each step is valid matters just as much.

This article is a mock interview of eight questions covering proof, geometry, functions, probability, combinatorics, sequences and optimisation. The difficulty and style vary on purpose. Some questions are short and ask for one clean idea. Others reward patience and careful bookkeeping. The questions are written in the style of Oxford problem solving. They are **not** official Oxford interview questions, and nothing here describes what a real interview contains.

Each question has the same parts: the question, a full solution, the key insight, the areas tested, and what to take from it. Try each question yourself for ten minutes before reading on.

## Q1. Irrationality and proof by contradiction

> **Question.** (i) Prove that $\sqrt{6}$ is irrational. (ii) Prove that $\sqrt{2}+\sqrt{3}$ is irrational.

**Solution to (i).** Suppose, for contradiction, that $\sqrt{6}$ is rational. Then $\sqrt{6}=a/b$ with $a,b$ positive integers having no common factor (lowest terms). Squaring and clearing the denominator gives

$$a^2 = 6b^2.$$

The right side is even, so $a^2$ is even. A square is even only when the number is even (an odd number has an odd square), so $a$ is even. Write $a=2k$. Then $4k^2=6b^2$, which simplifies to

$$2k^2 = 3b^2.$$

Now $3b^2$ is even. Since $3$ is odd, $b^2$ must be even, so $b$ is even. But then $a$ and $b$ are both even, which contradicts $a/b$ being in lowest terms. So $\sqrt{6}$ is irrational.

The same proof works with the prime $3$: from $a^2=6b^2$ we get $3\mid a^2$, so $3\mid a$ (a prime dividing a product divides one of the factors), so $a=3k$ and $3k^2=2b^2$, so $3\mid b$. Both $2$ and $3$ divide $6$, which is why either prime gives a contradiction.

**Solution to (ii).** Suppose $\sqrt{2}+\sqrt{3}=r$ with $r$ rational. Square both sides:

$$5+2\sqrt{6}=r^2.$$

Rearranging,

$$\sqrt{6}=\frac{r^2-5}{2}.$$

The right side is a rational number, because $r$ is rational and rationals are closed under multiplication, subtraction and division by $2$. So $\sqrt{6}$ would be rational, contradicting part (i). Hence $\sqrt{2}+\sqrt{3}$ is irrational.

**Key insight.** Part (i) is a hint for part (ii). Squaring $\sqrt{2}+\sqrt{3}$ produces the cross term $2\sqrt{2}\sqrt{3}=2\sqrt{6}$, which is exactly the number from part (i). When an interview question has parts, ask what the earlier part gives you.

**Mathematical areas tested.** Proof by contradiction, divisibility, prime factorisation, algebraic manipulation, closure of the rationals.

**Interview takeaway.** The interviewer wants to see the lowest-terms assumption stated at the start, and the contradiction identified clearly at the end. The common slip is writing "$a^2$ even, so $a$ even" without a reason. Say why. If you spot that part (ii) reuses part (i) quickly, you show that you read the structure of a problem, not only its wording.

## Q2. Proving that $\pi > 3$

> **Question.** Prove that $\pi>3$.

**Solution.** Take a circle of radius $1$. Its circumference is $2\pi$, so we need to show the circumference is greater than $6$.

Inscribe a regular hexagon: place six points on the circle, each $60^\circ$ apart. Consider two neighbouring vertices $P,Q$ and the centre $O$. Then $OP=OQ=1$ and $\angle POQ=60^\circ$. A triangle with two equal sides and a $60^\circ$ angle between them is isosceles with base angles $60^\circ$, so it is equilateral and $PQ=1$. So each side of the hexagon has length $1$, and the hexagon has perimeter $6$.

![A unit circle with an inscribed regular hexagon. Each side has length 1, equal to the radius.](images/q2-hexagon.svg "Each side of the inscribed hexagon equals the radius, so its perimeter is 6."){eq w=400}

Now compare each side with the arc it cuts off. The straight segment $PQ$ is the shortest path between $P$ and $Q$, so the arc $PQ$ of the circle, which is another path between the same two points, is longer than the chord $PQ$. Adding over the six sides,

$$2\pi = \text{circumference} > \text{perimeter of hexagon} = 6.$$

Dividing by $2$,

$$\pi > 3.$$

**Why this is rigorous.** Nothing here is an approximation. We never estimate $\pi$ or compute a decimal. We prove a strict inequality between two exact quantities: the circle is longer than a polygon inscribed in it. The only fact used is that a straight line is the shortest path between two points, which is also how arc length is defined (as the limit of inscribed polygon lengths).

**Key insight.** Choose a polygon whose perimeter is exactly computable. The hexagon works because its sides equal the radius, so the perimeter is a whole number and the comparison costs nothing.

**Mathematical areas tested.** Circle geometry, properties of regular polygons, inequalities, geometric proof.

**Interview takeaway.** The interviewer is checking that you can turn an analytic statement about a number into a geometric one, and that you know the difference between a proof and a numerical check. Note that using more sides (a $12$-gon, a $24$-gon) gives better lower bounds, which is how Archimedes approximated $\pi$. For this question, one hexagon is enough.

## Q3. Graph sketching and composite functions

> **Question.** Sketch the graph of $y=\cos(\cos x)$. You have no calculator.

**Solution.** Treat it as two functions applied in turn: first the inner function $u=\cos x$, then the outer function $y=\cos u$.

**Domain.** Both cosines are defined for every real number, so the domain is all of $\mathbb{R}$.

**Range.** The inner function takes every value in $[-1,1]$. The outer function $\cos u$ is even, so $\cos(-u)=\cos u$, and it is strictly decreasing on $[0,1]$ because $1<\pi$. Hence $\cos u$ for $u\in[-1,1]$ takes its largest value $\cos 0=1$ at $u=0$ and its smallest value $\cos 1$ at $u=\pm1$. So the range is

$$[\cos 1,\ 1], \qquad \cos 1\approx 0.54.$$

**Symmetry.** Since $\cos(-x)=\cos x$, we get $\cos(\cos(-x))=\cos(\cos x)$. The function is even, so the graph is symmetric in the $y$-axis.

**Periodicity.** We have $\cos(x+\pi)=-\cos x$, so

$$\cos(\cos(x+\pi))=\cos(-\cos x)=\cos(\cos x).$$

So the period is at most $\pi$. It is exactly $\pi$, because the maxima (found below) are exactly $\pi$ apart, so no smaller positive shift can be a period.

**Maximum and minimum.** The value $1$ is reached exactly when $\cos x=0$, that is $x=\tfrac{\pi}{2}+n\pi$. The value $\cos 1$ is reached exactly when $\cos x=\pm1$, that is $x=n\pi$.

**Shape.** Differentiate:

$$\frac{dy}{dx}=\sin(\cos x)\,\sin x.$$

Because $|\cos x|\le 1<\pi$, the number $\sin(\cos x)$ has the same sign as $\cos x$. So $\frac{dy}{dx}$ has the sign of $\sin x\cos x=\tfrac12\sin 2x$. On $(0,\tfrac{\pi}{2})$ the function increases, and on $(\tfrac{\pi}{2},\pi)$ it decreases. The curve is smooth (no corners), with rounded peaks at $\tfrac{\pi}{2}+n\pi$ and rounded troughs at $n\pi$. It is also symmetric about each line $x=\tfrac{\pi}{2}+n\pi$, because $\cos(\pi-x)=-\cos x$.

![Graph of y equals cos of cos x for x from minus 2 pi to 2 pi, oscillating smoothly between cos 1 (about 0.54) at multiples of pi and 1 at odd multiples of pi over 2.](images/q3-cos-cos-x.svg "y = cos(cos x). Minima at x = nπ, maxima at x = π/2 + nπ."){eq w=780}

**Key insight.** Do not try to plot points. Ask what the inner function does to the input of the outer function. Since $\cos x$ only ever feeds the outer cosine values in $[-1,1]$, the outer cosine is confined to a small, monotonic part of its own graph. That is why the result is a gentle wave, much flatter than $\cos x$, and why its maxima sit where $\cos x$ is zero.

**Mathematical areas tested.** Composite functions, trigonometry, even functions and periodicity, monotonicity, graph sketching, mathematical intuition.

**Interview takeaway.** A good sketch has labelled axes, the correct range, and the right locations of the extreme values, with a reason for each. The interviewer cares about the narrative: domain, range, symmetry, period, turning points, then the sketch. Remember to label the minimum as $\cos 1$, not $0$.

## Q4. Geometric probability

> **Question.** A stick of length $1$ is broken at two randomly chosen points. What is the probability that the three pieces can form a triangle?

**Solution.** Let the two break points be at distances $x$ and $y$ from one end, with $0<x<y<1$. (If you choose two independent uniform points, label the smaller one $x$ and the larger $y$. The pair $(x,y)$ is then uniformly distributed over the triangle $0<x<y<1$.) The three pieces have lengths

$$x,\qquad y-x,\qquad 1-y.$$

Three lengths form a triangle exactly when each is less than the sum of the other two. The three lengths add up to $1$, so "each is less than the sum of the other two" is the same as "each is less than $\tfrac12$". The conditions are

$$x<\tfrac12,\qquad y-x<\tfrac12,\qquad 1-y<\tfrac12 \;\Longleftrightarrow\; y>\tfrac12.$$

**The sample space** is the triangle with vertices $(0,0)$, $(0,1)$, $(1,1)$, which has area $\tfrac12$.

**The valid region** satisfies $x<\tfrac12$, $y>\tfrac12$, and $y<x+\tfrac12$ (together with $x<y$, which is automatic here). This is the triangle with vertices $(0,\tfrac12)$, $(\tfrac12,\tfrac12)$, $(\tfrac12,1)$. It is a right-angled triangle with both legs of length $\tfrac12$, so its area is

$$\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18.$$

![The triangle 0 < x < y < 1 with a smaller shaded triangle with vertices (0, 1/2), (1/2, 1/2), (1/2, 1) marking the valid breaks.](images/q4-sample-space.svg "The shaded triangle is the set of breaks that give a triangle."){eq w=400}

Since the points are uniformly distributed, probability is the ratio of areas:

$$P=\frac{1/8}{1/2}=\frac14.$$

**Answer.** The probability is

$$P=\tfrac14.$${key}

**Key insight.** Two random numbers are one random point in the plane. Turning the problem into an area removes all case analysis, and the single observation "the pieces sum to $1$, so each must be less than $\tfrac12$" reduces three inequalities to three simple lines.

**Mathematical areas tested.** Geometric probability, the triangle inequality, coordinate geometry, area calculation.

**Interview takeaway.** State what "random" means (uniform), and what the sample space is, before computing anything. A common error is to take the valid area $\tfrac18$ but divide by the whole unit square (area $1$), which gives $\tfrac18$. The sample space is the ordered triangle, with area $\tfrac12$. As a check, if you keep both points unordered, the sample space is the unit square and the valid region is two triangles of area $\tfrac18$ each, giving $\tfrac14$ again. Two routes that agree are a good sign.

## Q5. Probability of an odd number of heads

> **Question.** There are $n$ fair coins, with $n\ge1$. What is the probability that there is an odd number of heads when all the coins are tossed once?

**Approach 1: symmetry.** There are $2^n$ equally likely outcomes. Pair each outcome with the outcome obtained by flipping the first coin (heads to tails, or tails to heads). This pairing is one-to-one, and it changes the number of heads by exactly one, so it changes parity. So each pair has one outcome with an even number of heads and one with an odd number. Exactly half of the $2^n$ outcomes are odd, so

$$P(\text{odd})=\frac{2^{n-1}}{2^n}=\frac12.$$

**Approach 2: the binomial theorem.** The number of outcomes with exactly $k$ heads is $\binom{n}{k}$. Expand $(1+1)^n$ and $(1-1)^n$:

$$\sum_{k=0}^{n}\binom nk = 2^n, \qquad \sum_{k=0}^{n}(-1)^k\binom nk = 0 \quad(n\ge1).$$

Subtracting the second from the first, the even-$k$ terms cancel and the odd-$k$ terms are doubled:

$$2\sum_{k\ \text{odd}}\binom nk=2^n \quad\Longrightarrow\quad \sum_{k\ \text{odd}}\binom nk=2^{n-1}.$$

Dividing by $2^n$ gives probability $\tfrac12$ again.

**Answer.** For every $n\ge1$ the probability is

$$P(\text{odd})=\tfrac12.$${key}

**Why it does not depend on $n$.** The symmetry argument only uses one coin, the first, as a "switch" that decides the parity. The other $n-1$ coins can do whatever they like, and the switch still makes odd and even equally likely. For $n=0$ there is no coin to flip and the probability is $0$, which is why the condition $n\ge1$ is needed.

**Key insight.** Look for a bijection that reverses the property you are counting. It gives the answer with no computation at all, while the algebraic route needs a sum that is hard to evaluate directly.

**Mathematical areas tested.** Probability, counting, symmetry and bijections, the binomial theorem.

**Interview takeaway.** Many interviewers expect the algebraic method first and then ask "is there a slicker way?" Having both ready is ideal. Test small cases: for $n=2$ the odd outcomes are HT and TH, which is $2$ of $4$.

## Q6. Tiling problems and recurrence relations

> **Question.** You fill a $1\times n$ strip with tiles of size $1\times1$ or $1\times2$ (dominoes). (i) How many ways are there to tile a $1\times8$ strip? (ii) How many ways are there to tile a $1\times n$ strip? (iii) How many ways are there to tile a $2\times n$ strip with the same tiles?

**Solution to (i) and (ii).** Let $T_n$ be the number of tilings of a $1\times n$ strip. Look at the first tile (the leftmost one).

- If it is a $1\times1$ tile, the remaining $1\times(n-1)$ strip can be tiled in $T_{n-1}$ ways.
- If it is a $1\times2$ domino, the remaining $1\times(n-2)$ strip can be tiled in $T_{n-2}$ ways.

These two cases cannot overlap and cover everything, so

$$T_n=T_{n-1}+T_{n-2}\qquad(n\ge2).$$

For the start, an empty strip has exactly one tiling (use no tiles), so $T_0=1$, and $T_1=1$. Then

$$T_0,\dots,T_8 = 1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34.$$

**Answer.** A $1\times8$ strip has

$$T_8=34$${key}

tilings. In general $T_n=F_{n+1}$, where $F$ is the Fibonacci sequence $1,1,2,3,5,\dots$.

**Solution to (iii): the $2\times n$ strip.** Splitting on the first tile no longer works cleanly, because a horizontal domino in one row can stick out into the next column and leave the other row ragged. So we track the shape of what is left. Define:

- $A_n$: the number of complete tilings of a $2\times n$ rectangle.
- $B_n$: the number of tilings of a $2\times n$ rectangle in which one cell of the first column, in one fixed row, is already occupied (by a horizontal domino coming in from the left).

By top-bottom symmetry it does not matter which row is occupied, so $B_n$ is well defined. The boundary values are

$$A_0=1,\quad A_1=2,\quad B_0=0,\quad B_1=1.$$

Here $A_1=2$ because a $2\times1$ column is either two squares or one vertical domino. $B_0=0$ because a domino cannot protrude into a column that does not exist. $B_1=1$ because exactly one free cell remains, which takes one $1\times1$ tile.

**The recurrence for $A_{n+1}$** (for $n\ge1$). Look at the first column of a $2\times(n+1)$ rectangle. There are exactly five ways to cover its two cells:

- two $1\times1$ squares: the rest is a $2\times n$ rectangle, giving $A_n$ ways;
- one vertical domino: again $A_n$ ways;
- a square on top and a horizontal domino on the bottom: the domino protrudes into column $2$, so the rest is counted by $B_n$;
- a horizontal domino on top and a square on the bottom: $B_n$ again, by symmetry;
- **two horizontal dominoes at once**, one in each row: columns $1$ and $2$ are completely filled, leaving a $2\times(n-1)$ rectangle, giving $A_{n-1}$ ways.

This last case is easy to forget. Adding up,

$$A_{n+1}=2A_n+2B_n+A_{n-1}.$$

**The recurrence for $B_{n+1}$.** Take a $2\times(n+1)$ rectangle whose first column already has its top cell filled. Only the bottom cell of column $1$ is free, and it can be covered in two ways. It can take a square, which leaves a full $2\times n$ rectangle: $A_n$ ways. Or it can take a horizontal domino, which leaves a $2\times n$ rectangle with its bottom-left cell filled: $B_n$ ways. A vertical domino is impossible, since the cell above is filled. So

$$B_{n+1}=A_n+B_n.$$

**Calculating.** Using the two recurrences with $A_0=1$, $A_1=2$, $B_0=0$, $B_1=1$:

$$
\begin{aligned}
B_2&=A_1+B_1=3, & A_2&=2A_1+2B_1+A_0=4+2+1=7,\\
B_3&=A_2+B_2=10, & A_3&=2A_2+2B_2+A_1=14+6+2=22,\\
B_4&=A_3+B_3=32, & A_4&=2A_3+2B_3+A_2=44+20+7=71,\\
B_5&=A_4+B_4=103, & A_5&=2A_4+2B_4+A_3=142+64+22=228.
\end{aligned}
$$

**Eliminating $B_n$.** From the first recurrence, $2B_n=A_{n+1}-2A_n-A_{n-1}$. Substituting this and the same identity one step later into $B_{n+1}=A_n+B_n$ (multiplied by $2$):

$$A_{n+2}-2A_{n+1}-A_n=2A_n+A_{n+1}-2A_n-A_{n-1}.$$

Simplifying gives $A_{n+2}=3A_{n+1}+A_n-A_{n-1}$ for $n\ge1$, or, shifting the index (now valid for $n\ge0$),

$$A_{n+3}=3A_{n+2}+A_{n+1}-A_n.$$

Check with the values above: $A_3=3\cdot7+2-1=22$ and $A_4=3\cdot22+7-2=71$, both correct. Continuing:

$$A_5=3\cdot71+22-7=228,\quad A_6=3\cdot228+71-22=733,\quad A_7=3\cdot733+228-71=2356,$$

$$A_8=3\cdot2356+733-228=7573.$$

**Answer.** A $2\times8$ strip can be tiled in

$$A_8=7573$${key}

ways.

I also checked this number by computer, by enumerating all tilings of $2\times n$ directly for $n=1,\dots,8$. The counts $2,7,22,71,228,733,2356,7573$ match the recurrence.

**Key insight.** When the simplest recursion fails because pieces overlap into the next stage, add a **state** that records the overlap. Here two states ($A_n$ and $B_n$) are enough to describe every partial tiling you can meet.

**Mathematical areas tested.** Counting, recurrence relations, Fibonacci numbers, state-based recursion (dynamic programming), modelling.

**Interview takeaway.** For (i) and (ii) the interviewer wants the "look at the first tile" move stated clearly, with the initial conditions justified. For (iii) they want to see you notice why the naive recursion breaks, and then check a small case by hand. Count $2\times2$ yourself: seven tilings, matching $A_2=7$.

## Q7. Fibonacci identities and mathematical induction

> **Question.** Let $F_1=1$, $F_2=1$, and $F_{n+2}=F_{n+1}+F_n$. (i) Calculate the first few values of $F_{n+1}F_{n-1}-F_n^2$. (ii) Prove the pattern you find.

**(i) Calculate.** The sequence is $F_1,F_2,\dots=1,1,2,3,5,8,13,\dots$. Write $D_n=F_{n+1}F_{n-1}-F_n^2$:

- $D_2=F_3F_1-F_2^2=2\cdot1-1=1$
- $D_3=F_4F_2-F_3^2=3\cdot1-4=-1$
- $D_4=F_5F_3-F_4^2=5\cdot2-9=1$
- $D_5=F_6F_4-F_5^2=8\cdot3-25=-1$

(If we extend the sequence backwards with $F_0=F_2-F_1=0$, then $D_1=F_2F_0-F_1^2=-1$ as well.) The values alternate between $1$ and $-1$, with $D_n=1$ for even $n$ and $D_n=-1$ for odd $n$. The conjecture is

$$F_{n+1}F_{n-1}-F_n^2=(-1)^n.$$

**(ii) Prove.** A handful of correct cases does not prove anything. A pattern can hold for the first thousand terms and then fail, so we need an argument that works for all $n$. We use induction.

*Base case.* $D_1=-1=(-1)^1$, as computed.

*Inductive step.* Assume $D_n=(-1)^n$ for some $n\ge1$. We show $D_{n+1}=-D_n$. Start from the definition and use $F_{n+2}=F_{n+1}+F_n$:

$$D_{n+1}=F_{n+2}F_n-F_{n+1}^2=(F_{n+1}+F_n)F_n-F_{n+1}^2=F_{n+1}F_n+F_n^2-F_{n+1}^2.$$

Now rewrite $-D_n$ using $F_{n-1}=F_{n+1}-F_n$:

$$-D_n=F_n^2-F_{n+1}F_{n-1}=F_n^2-F_{n+1}(F_{n+1}-F_n)=F_n^2-F_{n+1}^2+F_{n+1}F_n.$$

The two expressions are identical, so $D_{n+1}=-D_n=-(-1)^n=(-1)^{n+1}$. By induction the identity holds for all $n\ge1$.

**Result.**

$$F_{n+1}F_{n-1}-F_n^2=(-1)^n.$${key}

**Key insight.** The inductive step is not "assume and hope". It is the observation that the quantity flips sign each time $n$ increases by $1$. Proving $D_{n+1}=-D_n$ is easier than proving $D_n=(-1)^n$ directly, because the recurrence for $F$ lets you replace $F_{n+2}$ and $F_{n-1}$ by terms you already have.

**Mathematical areas tested.** Fibonacci sequences, pattern recognition, mathematical induction, algebraic manipulation, proof technique.

**Interview takeaway.** The interviewer wants two things: that you compute enough cases to see a pattern, and that you then say clearly that the pattern is only a conjecture until proved. In the write-up, state the base case, state the inductive hypothesis, and show exactly where it is used. Here, the hypothesis is used only to say that $-D_n$ equals $(-1)^{n+1}$.

## Q8. Algebraic optimisation

> **Question.** Let $a,b,c$ be real numbers with $a+b+c=0$ and $a^2+b^2+c^2=6$. What is the maximum possible value of $abc$?

**Solution.** Use the elementary symmetric functions of the three numbers. Let

$$e_1=a+b+c=0,\qquad e_2=ab+bc+ca,\qquad e_3=abc.$$

Since $(a+b+c)^2=a^2+b^2+c^2+2e_2$, we get $0=6+2e_2$, so $e_2=-3$. Therefore $a,b,c$ are the three roots of

$$x^3-e_1x^2+e_2x-e_3=x^3-3x-p,\qquad p=abc,$$

by Vieta's formulas. The question becomes: for which $p$ does this cubic have three real roots?

A cubic $x^3+qx+r$ has three real roots (counted with multiplicity) exactly when its discriminant is non-negative, and the discriminant is $-4q^3-27r^2$. Here $q=-3$ and $r=-p$, so

$$\Delta=-4(-3)^3-27p^2=108-27p^2\ \ge 0 \quad\Longleftrightarrow\quad p^2\le4 \quad\Longleftrightarrow\quad -2\le p\le 2.$$

So $abc\le2$.

**Equality is attainable.** Take $a=2$, $b=c=-1$. Then $a+b+c=0$, $a^2+b^2+c^2=4+1+1=6$, and $abc=2\cdot(-1)\cdot(-1)=2$. Indeed $x^3-3x-2=(x-2)(x+1)^2$.

**Answer.** The maximum value is

$$abc=2.$${key}

**An alternative that avoids the discriminant.** Eliminate $c=-(a+b)$. Then $a^2+b^2+(a+b)^2=6$ gives $a^2+ab+b^2=3$, and $abc=-ab(a+b)$. For fixed $s=a+b$, the product $ab$ is at most $s^2/4$ (since $(a-b)^2\ge0$), and the constraint reads $s^2-ab=3$, so $ab=s^2-3$. Reality of $a,b$ requires $s^2-3\le s^2/4$, that is $s^2\le4$. Then $abc=-s(s^2-3)=3s-s^3$, which has derivative $3-3s^2$, so on $-2\le s\le2$ its largest value is $2$. It is reached at $s=1$ (then $ab=-2$, so $\{a,b\}=\{2,-1\}$ and $c=-1$) and at the endpoint $s=-2$ (then $a=b=-1$ and $c=2$). The maximum is $2$ again, at the same roots.

**Key insight.** Two conditions on three numbers hide a single free quantity. Writing the numbers as roots of a cubic turns "three real numbers with these properties exist" into a clean inequality on one parameter. The extreme case is a repeated root, which is exactly where the discriminant is $0$.

**Mathematical areas tested.** Symmetric polynomials, Vieta's formulas, discriminants of cubics, inequalities, constrained optimisation.

**Interview takeaway.** Do not stop at "$p\le2$". The interviewer will ask whether the bound is reached, and the check with $2,-1,-1$ is part of the answer. If you do not remember the cubic discriminant, the two-variable route above needs only $(a-b)^2\ge0$, so you can always rebuild the argument from basics.

## What does this interview test?

The eight questions are not eight separate exercises. Each one tests a skill, and several of them link to each other.

- **Mathematical proof and logical reasoning** (Q1, Q7). Proof by contradiction and by induction, and the discipline of saying why a step is valid. A pattern is not a proof.
- **Geometry and inequalities** (Q2, Q4). Turning a statement into a picture, and using an exact inequality (a chord is shorter than its arc, each piece is less than $\tfrac12$) in place of an estimate.
- **Functions and graph sketching** (Q3). Reasoning about composite functions through domain, range, symmetry, period and turning points, instead of plotting points.
- **Probability** (Q4, Q5). Defining the sample space carefully, then using area, symmetry or the binomial theorem.
- **Combinatorics and recurrence relations** (Q5, Q6). Counting by structure: look at the first tile, add states, check small cases.
- **Sequences and induction** (Q6, Q7). Recurrences, Fibonacci numbers, and the link between a recurrence and a proof.
- **Algebraic optimisation** (Q8). Symmetric functions, Vieta's formulas, discriminants, and checking that a bound is attained.

What connects them is a small set of habits: recognise a pattern, try small cases, choose the representation that makes the problem simple (an area, a bijection, a cubic), construct an argument, and explain it in plain words. The Fibonacci numbers appear in both Q6 and Q7, and the triangle inequality appears in Q4 as a tool for geometry. An interviewer is watching whether you notice such connections and whether you can communicate your reasoning while you work, not whether you have seen these exact problems before.

*This is a mock interview in the style of Oxford problem solving. The questions are not official Oxford interview questions.*
