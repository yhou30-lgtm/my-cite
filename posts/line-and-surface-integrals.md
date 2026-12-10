---
title: Line and Surface Integrals, and What They Measure
date: 2026-12-10
tags: Mathematics
summary: Four integrals over curves and surfaces (scalar and vector, line and surface), what each one measures, one worked example each, and why a surface integral over a curve has no meaning.
---
An ordinary integral adds up a function over an interval. Line and surface integrals do the same thing over a curve or a surface in space. They look different, but each one has the same shape:

$$\text{(a quantity at each point)} \times \text{(a small piece of the shape)}, \text{ added up}$$

The two choices are what you measure at each point (a number or a vector) and what shape you add over (a curve or a surface). That gives four integrals.

## 1. Scalar line integral: a function along a curve

Let $C$ be a curve and $f$ a function that gives a number at each point. Parametrize the curve as $\mathbf{r}(t)$ for $a \le t \le b$. The scalar line integral is:

$$\int_{C} f \, ds = \int_{a}^{b} f(\mathbf{r}(t))\,\lvert \mathbf{r}'(t) \rvert \, dt$${key}

The piece $ds$ is a small length of the curve. In time $dt$ the point moves a distance $\lvert \mathbf{r}'(t)\rvert\,dt$, which is where the factor $\lvert \mathbf{r}'(t)\rvert$ comes from.

**Meaning.** Picture a fence built along the curve, with height $f$ at each point. The integral is the area of the fence. If $f$ is the density of a wire, the integral is its mass. If $f = 1$, it is the length of the curve.

**Example.** Take $f(x, y) = y$ on the upper unit semicircle, $\mathbf{r}(t) = (\cos t, \sin t)$ for $0 \le t \le \pi$. Here $\lvert \mathbf{r}'(t)\rvert = 1$, so:

$$\int_{C} y \, ds = \int_{0}^{\pi} \sin t \, dt = 2$$

The direction of travel does not matter here. Walking the curve backward gives the same fence.

## 2. Vector line integral: work and circulation

Now let $\mathbf{F}$ be a vector field, a vector at each point. The vector line integral is:

$$\int_{C} \mathbf{F} \cdot d\mathbf{r} = \int_{a}^{b} \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t) \, dt$${key}

At each point, the dot product keeps only the part of $\mathbf{F}$ that points along the curve.

**Meaning.** If $\mathbf{F}$ is a force, the integral is the work done moving along $C$. Pushing with the path adds positive work, pushing against it adds negative work, and pushing sideways adds nothing. For a closed curve, the integral is called the circulation of $\mathbf{F}$: how much the field flows around the loop.

**Example.** Take $\mathbf{F}(x, y) = (-y, x)$ and the unit circle traveled counterclockwise, $\mathbf{r}(t) = (\cos t, \sin t)$ for $0 \le t \le 2\pi$. Then $\mathbf{F}(\mathbf{r}(t)) = (-\sin t, \cos t)$ and $\mathbf{r}'(t) = (-\sin t, \cos t)$, so the dot product is $1$:

$$\oint_{C} \mathbf{F} \cdot d\mathbf{r} = \int_{0}^{2\pi} 1 \, dt = 2\pi$$

The field swirls counterclockwise, so going counterclockwise earns positive work all the way. Going clockwise would give $-2\pi$. Unlike the scalar case, **direction matters**: reversing the curve flips the sign.

## 3. Scalar surface integral: a function over a surface

Let $S$ be a surface parametrized by $\mathbf{r}(u, v)$ for $(u, v)$ in some region $D$. The tangent vectors $\mathbf{r}_u$ and $\mathbf{r}_v$ span a small parallelogram on the surface, and its area is $\lvert \mathbf{r}_u \times \mathbf{r}_v \rvert \, du\,dv$. So:

$$\iint_{S} f \, dS = \iint_{D} f(\mathbf{r}(u, v))\,\lvert \mathbf{r}_u \times \mathbf{r}_v \rvert \, du\, dv$${key}

**Meaning.** This is the two-dimensional version of section 1. If $f$ is the thickness or density per unit area of a sheet, the integral is its total mass. If $f = 1$, it is the area of the surface.

**Example.** Take $f = z$ on the upper unit hemisphere, with $\mathbf{r}(\varphi, \theta) = (\sin\varphi\cos\theta,\ \sin\varphi\sin\theta,\ \cos\varphi)$ for $0 \le \varphi \le \pi/2$ and $0 \le \theta \le 2\pi$. For the unit sphere, $\lvert \mathbf{r}_\varphi \times \mathbf{r}_\theta \rvert = \sin\varphi$, so:

$$\iint_{S} z \, dS = \int_{0}^{2\pi}\int_{0}^{\pi/2} \cos\varphi \,\sin\varphi \, d\varphi\, d\theta = 2\pi \cdot \frac{1}{2} = \pi$$

## 4. Flux: a vector field through a surface

For a vector field $\mathbf{F}$, we measure how much of it passes through the surface. Pick a unit normal $\mathbf{n}$ on the surface, which chooses a "forward" side. The flux is:

$$\iint_{S} \mathbf{F} \cdot \mathbf{n} \, dS = \iint_{D} \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v) \, du\, dv$${key}

The two forms agree because $\mathbf{n}\,dS = (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$: the cross product already has the right direction and the right length.

**Meaning.** If $\mathbf{F}$ is the velocity of a fluid, the flux is the volume of fluid crossing the surface per unit time. Flow along the surface contributes nothing. Only the component through the surface counts. Positive means crossing in the direction of $\mathbf{n}$.

**Example.** Take $\mathbf{F} = (x, y, z)$ and the unit sphere with the outward normal. On the sphere, $\mathbf{n} = (x, y, z)$, so $\mathbf{F} \cdot \mathbf{n} = x^{2} + y^{2} + z^{2} = 1$, and:

$$\iint_{S} \mathbf{F} \cdot \mathbf{n} \, dS = 1 \cdot \text{(area of the sphere)} = 4\pi$$

This agrees with the Divergence Theorem: $\nabla \cdot \mathbf{F} = 3$, and the ball has volume $4\pi/3$, so the triple integral is $3 \cdot \frac{4\pi}{3} = 4\pi$.

Like section 2, **orientation matters**. Flipping $\mathbf{n}$ flips the sign of the flux.

## 5. What does not make sense

The question "what is a surface integral over a curve?" has a short answer: nothing useful. A surface integral adds over small pieces of area. A curve has no area, so every piece has size zero and the integral is $0$ for any reasonable function. The same holds for a line integral over a surface: a surface is not a path, so there is nothing to travel along.

Two nearby ideas are meaningful, and are often what people have in mind:

- **A curve that lies on a surface.** A line integral can be taken along it. The surface only supplies the values of $f$ or $\mathbf{F}$ at those points. The integral itself is still computed along the curve, as in sections 1 and 2.
- **Flux across a curve in the plane.** In two dimensions, a curve plays the role that a surface plays in three. The flux of $\mathbf{F}$ across a plane curve $C$ is $\int_{C} \mathbf{F} \cdot \mathbf{n}\, ds$, where $\mathbf{n}$ is a unit normal to the curve. It measures how much of the field crosses the curve, and it is the idea behind the normal form of Green's Theorem.

## 6. Summary

- A **scalar** integral needs only lengths or areas. It does not depend on direction or orientation.
- A **vector** integral keeps one component of $\mathbf{F}$ using a dot product. It depends on direction (curves) or on the choice of normal (surfaces).
- Along a curve, the vector field's tangent component is what counts (work, circulation). Through a surface, the normal component is what counts (flux).
- In every case, you parametrize the shape, find the size of the small piece ($\lvert \mathbf{r}' \rvert\,dt$ or $\lvert \mathbf{r}_u \times \mathbf{r}_v\rvert\,du\,dv$), and integrate the ordinary way.
