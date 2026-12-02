---
title: The Area of an Ellipse from Green's Theorem
date: 2026-12-02
tags: Mathematics
summary: How Green's Theorem turns an area into a line integral around the boundary, and why that gives the area of an ellipse as πab.
---
The area of a circle with radius $r$ is $\pi r^{2}$. An ellipse is a stretched circle, and its area is:

$$A = \pi a b$$

where $a$ and $b$ are the lengths of the semi-axes. Green's Theorem lets us derive this formula using only a line integral around the edge of the ellipse.

## 1. Green's Theorem

Let $C$ be a simple closed curve in the plane that is traced once, counterclockwise, and let $D$ be the region it encloses. If $P(x, y)$ and $Q(x, y)$ have continuous partial derivatives on $D$, then:

$$\oint_{C} P\,dx + Q\,dy = \iint_{D} \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dA$$

The left side adds up a quantity along the boundary. The right side adds up a related quantity over the whole region inside. The theorem says the two are equal.

## 2. Choosing P and Q so that the right side is an area

The area of $D$ is the double integral of the constant function $1$:

$$A = \iint_{D} 1\, dA$$

So we want to choose $P$ and $Q$ so that:

$$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 1$$

Many choices work. A symmetric one is:

$$P = -\frac{y}{2}, \qquad Q = \frac{x}{2}$$

Check:

$$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{1}{2} - \left(-\frac{1}{2}\right) = 1$$

Putting these into Green's Theorem gives a formula for area that uses only the boundary:

$$A = \frac{1}{2} \oint_{C} \left( x\,dy - y\,dx \right)$$

## 3. Parametrizing the ellipse

Take the ellipse with its center at the origin:

$$\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$$

We can trace it with:

$$x = a\cos t, \qquad y = b\sin t, \qquad 0 \le t \le 2\pi$$

This satisfies the equation, because $\cos^{2} t + \sin^{2} t = 1$. As $t$ increases from $0$ to $2\pi$, the point starts at $(a, 0)$ and moves counterclockwise once around the ellipse, which is the direction Green's Theorem requires.

The differentials are:

$$dx = -a\sin t\, dt, \qquad dy = b\cos t\, dt$$

## 4. Computing the integral

First, the expression inside the integral:

$$x\,dy - y\,dx = (a\cos t)(b\cos t)\,dt - (b\sin t)(-a\sin t)\,dt$$

$$= ab\left(\cos^{2} t + \sin^{2} t\right) dt = ab\, dt$$

The area is then:

$$A = \frac{1}{2} \int_{0}^{2\pi} ab\, dt = \frac{1}{2}\, ab\,(2\pi)$$

$$A = \pi a b$${key}

## 5. Checking the answer

If $a = b = r$, the ellipse becomes a circle of radius $r$, and the formula gives $\pi r^{2}$. This matches the area of a circle, so the result passes this check.

The orientation matters. If we traced the ellipse clockwise instead, the line integral would change sign and we would get $-\pi a b$. Green's Theorem requires the counterclockwise direction, and that is why the parametrization had to be checked.

## 6. Summary

The calculation has three steps:

**(1) Choose $P$ and $Q$** so that $\partial Q / \partial x - \partial P / \partial y = 1$, which turns the double integral into the area.

**(2) Parametrize the boundary** with $x = a\cos t$ and $y = b\sin t$, going counterclockwise.

**(3) Evaluate one ordinary integral.** The expression $x\,dy - y\,dx$ simplifies to the constant $ab\,dt$, so the integral is easy.

## 7. Extension

Other choices of $P$ and $Q$ also work. For example, $P = 0$ and $Q = x$ also give $\partial Q / \partial x - \partial P / \partial y = 1$, so:

$$A = \oint_{C} x\,dy$$

For the ellipse:

$$\oint_{C} x\,dy = \int_{0}^{2\pi} (a\cos t)(b\cos t)\,dt = ab \int_{0}^{2\pi} \cos^{2} t\, dt = ab\,\pi$$

since $\int_{0}^{2\pi} \cos^{2} t\, dt = \pi$. This is the same answer, $\pi a b$, from a different choice. Using $P = -y$ and $Q = 0$ gives $A = -\oint_{C} y\,dx$, which also leads to $\pi a b$.
