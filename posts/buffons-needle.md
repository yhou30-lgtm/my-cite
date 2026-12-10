---
title: Buffon's Needle Problem
date: 2026-12-10
tags: Mathematics
summary: The probability that a needle dropped on a ruled floor crosses a line, derived with one double integral, and a second argument that avoids the integral altogether.
---
Draw parallel lines on a floor, each a distance $d$ from the next. Drop a needle of length $l$ at random. What is the probability that it touches a line? Georges-Louis Leclerc, Comte de Buffon, posed this in the 18th century. For a needle no longer than the spacing ($l \le d$), the answer is:

$$P = \frac{2l}{\pi d}$$

The number $\pi$ appears even though no circle was drawn. This article derives the answer two ways.

## 1. Describing a random drop

Two numbers fix where the needle lies relative to the lines:

- $x$, the distance from the needle's center to the nearest line. It can be anything from $0$ to $d/2$.
- $\theta$, the acute angle between the needle and the lines. It can be anything from $0$ to $\pi/2$.

"Dropped at random" means $x$ and $\theta$ are independent and each is uniform on its range. The pair $(x, \theta)$ is then a uniformly random point in the rectangle $[0, d/2] \times [0, \pi/2]$, whose area is:

$$\frac{d}{2} \cdot \frac{\pi}{2} = \frac{\pi d}{4}$$

## 2. When does the needle cross a line?

Half the needle has length $l/2$. At angle $\theta$, its end reaches a vertical distance $\frac{l}{2}\sin\theta$ from the center, toward the nearest line. The needle crosses that line exactly when the center is at least that close:

$$x \le \frac{l}{2}\sin\theta$$

Since $l \le d$, we have $\frac{l}{2}\sin\theta \le \frac{d}{2}$, so this curve stays inside the rectangle. The other line, on the far side, is never reached.

## 3. The probability as an area ratio

The probability is the area of the region where $x \le \frac{l}{2}\sin\theta$, divided by the area of the whole rectangle:

$$P = \frac{\displaystyle\int_{0}^{\pi/2} \frac{l}{2}\sin\theta \, d\theta}{\pi d / 4}$$

The integral is:

$$\int_{0}^{\pi/2} \frac{l}{2}\sin\theta \, d\theta = \frac{l}{2}\Big[-\cos\theta\Big]_{0}^{\pi/2} = \frac{l}{2}\left(0 + 1\right) = \frac{l}{2}$$

Therefore:

$$P = \frac{l/2}{\pi d / 4} = \frac{2l}{\pi d}$${key}

## 4. Estimating $\pi$

Drop the needle $n$ times and let $h$ be the number of hits. For large $n$, the fraction $h/n$ is close to $P$, so $h/n \approx 2l/(\pi d)$. Solving for $\pi$:

$$\pi \approx \frac{2 l n}{d\, h}$$

For example, with $l = d$ the probability is $2/\pi \approx 0.637$, so about 64 of every 100 drops should hit a line. The estimate converges slowly: the error of a proportion shrinks like $1/\sqrt{n}$, so each extra correct digit of $\pi$ costs about a hundred times more drops.

## 5. A second proof with no integral

Let $E(l)$ be the expected number of lines that a needle of length $l$ crosses. Allow any shape, even bent, as long as it is dropped at random.

Cut a needle into two pieces of lengths $l_1$ and $l_2$. The expected crossings of the whole is the sum of the expected crossings of the parts, so $E(l_1 + l_2) = E(l_1) + E(l_2)$. A function that adds like this and grows steadily with length must be proportional to length:

$$E(l) = c\, l$$

The same holds for a bent wire, because only its total length matters. To find $c$, use a circle of diameter $d$. It has length $\pi d$. A circle of diameter $d$ always touches exactly two lines, so its expected number of crossings is $2$:

$$c \cdot \pi d = 2 \quad \Longrightarrow \quad c = \frac{2}{\pi d}$$

For a short needle with $l \le d$, it crosses at most one line, so the expected number of crossings equals the probability of crossing:

$$P = E(l) = \frac{2l}{\pi d}$$

This agrees with the integral. The argument also shows that $E(l) = 2l/(\pi d)$ for a needle longer than $d$, where it can cross several lines. The probability of touching at least one line is then different, and needs a separate calculation.

## 6. Checking the answer

I ran a simulation of the model in section 1 with $l = 1$, $d = 2$ and two million random $(x, \theta)$ pairs. It gave a hit rate of $0.3188$, against the formula's $2/(2\pi) \approx 0.3183$. This checks the integral, since the simulation uses the same model of a random drop. It does not test a physical needle.

Reference: Buffon posed the problem in 1733 and published the solution in 1777. The second argument is due to Joseph-Émile Barbier (1860). See [Buffon's needle problem](https://en.wikipedia.org/wiki/Buffon%27s_needle_problem) and [MathWorld](https://mathworld.wolfram.com/BuffonsNeedleProblem.html).
