---
title: From Complex Numbers to π²/6: The Basel Problem in STEP III
date: 2026-11-30
tags: Mathematics
summary: How De Moivre's theorem, Vieta's formulas and the squeeze theorem prove that the sum of reciprocal squares is π²/6.
---
A sum of reciprocal squares looks like pure number theory. Yet it can be settled with A-level tools: complex numbers, trigonometry, polynomial roots and inequalities.

The idea is to avoid summing the infinite series directly. Instead we build a polynomial whose roots are trigonometric values, read off their sum with Vieta's formulas, and then let the number of terms go to infinity.

## 1. Introduction: the connection to the Riemann Hypothesis

The Riemann Hypothesis is one of the most famous problems in mathematics. It concerns the zeros of the Riemann zeta function, which is first defined by

$$\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s},\qquad \operatorname{Re}(s)>1.$$

The case $s=2$ gives

$$\zeta(2)=1+\frac{1}{2^2}+\frac{1}{3^2}+\cdots$$

and this sum has an exact value:

$$\zeta(2)=\frac{\pi^2}{6}$${key}

This is the Basel Problem, first solved by Leonhard Euler in 1734. To be precise, the Riemann Hypothesis is about the locations of the non-trivial zeros of $\zeta(s)$, not about this value. The Basel identity is a special value of the same function, which makes it a natural way into the subject.

The Riemann Hypothesis has also just been in the news. On 20 November 2026, Levent Alpöge, a mathematician at Anthropic, publicly claimed a proof, developed with an internal version of Claude and written as Lean code. As of 30 November 2026, the Lean FRO and the Mathlib Initiative have said they have full confidence in it, but no complete human-readable account has been published, and I found no report of a Clay Mathematics Institute decision or journal acceptance. So it is best described as a machine-verified proof that mathematicians are still working to understand, not yet a settled result ([Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis), [Al Jazeera](https://www.aljazeera.com/news/2026/11/21/riemann-hypothesis-has-the-worlds-most-famous-maths-problem-been-cracked)).

There are several proofs, including Fourier series and Euler's infinite product. Here we follow a different route, using complex numbers and trigonometry. It comes from Question 7 of the 2018 STEP III paper.

## 2. The plan

We want to prove

$$\sum_{m=1}^{\infty}\frac{1}{m^2}=\frac{\pi^2}{6}.$$

The question breaks this into three steps.

1. **Construct a polynomial.** Use De Moivre's theorem to show that the roots of a certain polynomial are $x_m=\cot^2\left(\frac{m\pi}{2n+1}\right)$.
2. **Sum its roots.** Apply Vieta's formulas to show $\sum_{m=1}^{n}x_m=\frac{n(2n-1)}{3}$.
3. **Pass to the infinite sum.** Use trigonometric inequalities and the squeeze theorem to show that $\sum_{m=1}^{n}\frac{1}{m^2}\to\frac{\pi^2}{6}$.

The clever part is the first step: how do complex numbers produce a polynomial involving cotangent?

## 3. Part (i): De Moivre's theorem and the polynomial

We are asked to prove

$$\frac{(\cot\theta+i)^{2n+1}-(\cot\theta-i)^{2n+1}}{2i}=\frac{\sin((2n+1)\theta)}{\sin^{2n+1}\theta}.$$

### Step 1. Write cotangent with sine and cosine

Since $\cot\theta=\frac{\cos\theta}{\sin\theta}$, putting everything over a common denominator gives

$$\cot\theta+i=\frac{\cos\theta+i\sin\theta}{\sin\theta},\qquad \cot\theta-i=\frac{\cos\theta-i\sin\theta}{\sin\theta}.$$

The numerators have exactly the form De Moivre's theorem needs.

### Step 2. Apply De Moivre's theorem

Recall that $(\cos\theta+i\sin\theta)^N=\cos(N\theta)+i\sin(N\theta)$. With $N=2n+1$:

$$(\cot\theta+i)^{2n+1}=\frac{\cos((2n+1)\theta)+i\sin((2n+1)\theta)}{\sin^{2n+1}\theta},$$

$$(\cot\theta-i)^{2n+1}=\frac{\cos((2n+1)\theta)-i\sin((2n+1)\theta)}{\sin^{2n+1}\theta}.$$

### Step 3. Subtract

The cosine terms cancel, leaving $\frac{2i\sin((2n+1)\theta)}{\sin^{2n+1}\theta}$. Dividing by $2i$:

$$\frac{(\cot\theta+i)^{2n+1}-(\cot\theta-i)^{2n+1}}{2i}=\frac{\sin((2n+1)\theta)}{\sin^{2n+1}\theta}$${key}

An expression with complex numbers has become a purely real trigonometric one. That is what lets us find the roots of a polynomial.

### Step 4. Expand with the binomial theorem

Let $x=\cot^2\theta$. In the binomial expansions of $(\cot\theta+i)^{2n+1}$ and $(\cot\theta-i)^{2n+1}$, the terms with even powers of $i$ are the same in both and cancel on subtraction. The terms with odd powers of $i$ are doubled. After dividing by $2i$ we get

$$\binom{2n+1}{1}\cot^{2n}\theta-\binom{2n+1}{3}\cot^{2n-2}\theta+\binom{2n+1}{5}\cot^{2n-4}\theta-\cdots+(-1)^n.$$

In terms of $x$ this is the polynomial

$$P(x)=\binom{2n+1}{1}x^n-\binom{2n+1}{3}x^{n-1}+\binom{2n+1}{5}x^{n-2}-\cdots+(-1)^n,$$

which has degree $n$.

### Step 5. Find the roots

By the identity above, $P(\cot^2\theta)=\frac{\sin((2n+1)\theta)}{\sin^{2n+1}\theta}$. This is zero when $\sin((2n+1)\theta)=0$ and $\sin\theta\neq0$. So $(2n+1)\theta=m\pi$ for an integer $m$, which gives

$$\theta=\frac{m\pi}{2n+1}.$$

Taking $m=1,2,\ldots,n$ gives $n$ angles in the interval $(0,\pi/2)$. Cotangent is strictly decreasing there, so the values $\cot^2\theta$ are distinct. A polynomial of degree $n$ has at most $n$ roots, so we have found all of them:

$$x_m=\cot^2\left(\frac{m\pi}{2n+1}\right),\qquad m=1,2,\ldots,n.$$

## 4. Part (ii): Vieta's formulas

Vieta's formulas say that for a polynomial $ax^n+bx^{n-1}+\cdots$ with roots $x_1,\ldots,x_n$,

$$x_1+x_2+\cdots+x_n=-\frac{b}{a}.$$

We never need the roots themselves, only the coefficients. For $P(x)$ we have $a=\binom{2n+1}{1}$ and $b=-\binom{2n+1}{3}$, so

$$\sum_{m=1}^{n}x_m=\frac{\binom{2n+1}{3}}{\binom{2n+1}{1}}=\frac{\frac{(2n+1)!}{3!\,(2n-2)!}}{\frac{(2n+1)!}{1!\,(2n)!}}=\frac{(2n)(2n-1)}{6}.$$

Hence

$$\sum_{m=1}^{n}\cot^2\left(\frac{m\pi}{2n+1}\right)=\frac{n(2n-1)}{3}$${key}

As a check, take $n=2$:

$$\cot^2\left(\frac{\pi}{5}\right)+\cot^2\left(\frac{2\pi}{5}\right)=2,$$

which matches $\frac{2\cdot3}{3}=2$. We found the exact value of a sum of $n$ awkward trigonometric terms without evaluating any of them.

## 5. Part (iii): the squeeze theorem

Now we turn the finite cotangent sum into the sum of reciprocal squares. The question gives the inequality

$$0<\sin\theta<\theta<\tan\theta,\qquad 0<\theta<\frac{\pi}{2}.$$

### Step 1. Bound $1/\theta^2$

All quantities are positive, so taking reciprocals reverses the inequalities:

$$\cot\theta<\frac{1}{\theta}<\frac{1}{\sin\theta}.$$

Squaring, and using $1+\cot^2\theta=\frac{1}{\sin^2\theta}$:

$$\cot^2\theta<\frac{1}{\theta^2}<1+\cot^2\theta.$$

### Step 2. Use the special angles

Put $\theta=\frac{m\pi}{2n+1}$, which lies in $(0,\pi/2)$ for $m=1,\ldots,n$:

$$\cot^2\left(\frac{m\pi}{2n+1}\right)<\frac{(2n+1)^2}{m^2\pi^2}<1+\cot^2\left(\frac{m\pi}{2n+1}\right).$$

### Step 3. Add the $n$ inequalities

Summing over $m=1,\ldots,n$ and using Part (ii):

$$\frac{n(2n-1)}{3}<\frac{(2n+1)^2}{\pi^2}\sum_{m=1}^{n}\frac{1}{m^2}<n+\frac{n(2n-1)}{3}=\frac{2n(n+1)}{3}.$$

Multiplying by the positive number $\frac{\pi^2}{(2n+1)^2}$:

$$\frac{\pi^2\,n(2n-1)}{3(2n+1)^2}<\sum_{m=1}^{n}\frac{1}{m^2}<\frac{2\pi^2\,n(n+1)}{3(2n+1)^2}.$$

### Step 4. Let $n\to\infty$

Divide the top and bottom of each bound by $n^2$. For the lower bound:

$$\frac{\pi^2}{3}\cdot\frac{2-\frac1n}{4+\frac4n+\frac1{n^2}}\longrightarrow\frac{\pi^2}{3}\cdot\frac{2}{4}=\frac{\pi^2}{6}.$$

For the upper bound:

$$\frac{2\pi^2}{3}\cdot\frac{1+\frac1n}{4+\frac4n+\frac1{n^2}}\longrightarrow\frac{2\pi^2}{3}\cdot\frac{1}{4}=\frac{\pi^2}{6}.$$

Both bounds tend to $\pi^2/6$, so by the squeeze theorem the sum in the middle does too:

$$\sum_{m=1}^{\infty}\frac{1}{m^2}=\frac{\pi^2}{6}$${key}

## 6. What this proof used

- **De Moivre's theorem** turns complex powers into trigonometric expressions.
- **The binomial theorem** builds the polynomial.
- **Trigonometry** identifies its roots.
- **Vieta's formulas** give the sum of the roots from the coefficients.
- **The inequality $\sin\theta<\theta<\tan\theta$** connects cotangent to reciprocal squares.
- **The squeeze theorem** turns the finite result into the infinite one.

Two ideas are worth keeping. First, you do not always need the roots of a polynomial to find their sum, because the coefficients already hold that information. Second, an infinite series can sometimes be evaluated by first solving a finite problem exactly, bounding it, and then letting the number of terms grow. We never summed the infinite series directly.

This is not the only proof. Euler's infinite product for sine, Fourier series, complex analysis and double integrals all reach the same value.
