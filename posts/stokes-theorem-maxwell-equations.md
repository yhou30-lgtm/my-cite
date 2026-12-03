---
title: Stokes' Theorem and Maxwell's Equations: Faraday's Law and Ampère's Law
date: 2026-12-02
tags: Mathematics, Physics
summary: How Stokes' Theorem turns the two curl equations of electromagnetism into Faraday's law and the Ampère-Maxwell law, and what they say about changing fields.
---
Two of Maxwell's equations connect the electric field $\vec E$ and the magnetic field $\vec B$. They are written with the curl, which describes how a field circulates at a point:

$$\nabla \times \vec E = -\frac{\partial \vec B}{\partial t}$$

$$\nabla \times \vec B = \mu_0 \vec J + \mu_0 \varepsilon_0 \frac{\partial \vec E}{\partial t}$$

Stokes' Theorem from Calculus III turns each of these into a statement about a closed loop. The first becomes Faraday's law of induction. The second becomes the Ampère-Maxwell law.

## 1. Stokes' Theorem

Let $S$ be a surface with a boundary curve $\partial S$. Orient the boundary with the right-hand rule: if the thumb points along the normal of the surface, the fingers curl in the direction of the boundary. For a vector field $\vec F$ with continuous partial derivatives:

$$\oint_{\partial S} \vec F \cdot d\vec s = \iint_{S} (\nabla \times \vec F) \cdot d\vec S$$

The curl measures how much the field circulates around a single point. The theorem says that if we add up all of this small-scale circulation across the surface, we get the total circulation around the edge.

## 2. The fields and what the symbols mean

- $\vec E$ is the electric field.
- $\vec B$ is the magnetic field. It may change with time.
- $\vec J$ is the current density, the electric current flowing per unit area.
- $\mu_0$ and $\varepsilon_0$ are constants of nature, the permeability and permittivity of free space.

Both equations above link a curl in space to a rate of change in time. This is why Stokes' Theorem is the right tool: it converts a statement about circulation at a point into a statement about a whole loop.

## 3. Faraday's law from Stokes' Theorem

Start with the first Maxwell equation:

$$\nabla \times \vec E = -\frac{\partial \vec B}{\partial t}$$

It says that a changing magnetic field creates an electric field that circulates around it. Now integrate both sides over a surface $S$:

$$\iint_{S} (\nabla \times \vec E) \cdot d\vec S = -\iint_{S} \frac{\partial \vec B}{\partial t} \cdot d\vec S$$

By Stokes' Theorem, the left side equals the circulation of $\vec E$ around the boundary. On the right side, suppose the surface does not move or change in time. Then the time derivative can be taken outside the integral:

$$\oint_{\partial S} \vec E \cdot d\vec s = -\frac{d}{dt} \iint_{S} \vec B \cdot d\vec S$$

The two sides have names. The left side is the electromotive force, or EMF, around the loop, written $\mathcal{E}$. The surface integral on the right is the magnetic flux $\Phi_B$ through the surface. So:

$$\mathcal{E} = -\frac{d\Phi_B}{dt}$${key}

This is Faraday's law. The voltage induced around a closed loop equals the negative rate of change of the magnetic flux through it.

## 4. The minus sign: Lenz's law

The negative sign is Lenz's law. The induced effect opposes the change in flux that produces it.

If the flux through a loop increases, the induced electric field drives a current in the direction whose own magnetic field points against the increase. If the flux decreases, the current flows so that its field helps to keep the flux up. Without the minus sign, an increase in flux would produce an effect that increases the flux even more, and energy would not be conserved.

## 5. A worked example

Take a circular loop of radius $R$ in the $xy$-plane. A uniform magnetic field points along $z$ and increases at a constant rate:

$$\frac{dB}{dt} = k$$

Let the surface be the flat disk inside the loop, with its normal along $+z$. By the right-hand rule, the boundary is traced counterclockwise when viewed from above. The flux is:

$$\Phi_B = B\,\pi R^{2}$$

so the EMF is:

$$\mathcal{E} = -\frac{d\Phi_B}{dt} = -\pi R^{2} k$$

Now assume the setup is symmetric around the $z$-axis, so $\vec E$ points around circles and has the same size everywhere on the loop. Then the circulation is simply the size of $E$ times the circumference:

$$E \cdot 2\pi R = -\pi R^{2} k$$

$$E = -\frac{R k}{2}$$

The negative sign means $\vec E$ points clockwise when viewed from above. A current driven clockwise creates a magnetic field pointing down, against the increasing upward field, which agrees with Lenz's law.

For illustration only, take $R = 0.10\ \text{m}$ and $k = 2\ \text{T/s}$. Then:

$$\mathcal{E} = -\pi (0.10)^{2} (2) \approx -0.063\ \text{V}$$

## 6. The other curl equation: Ampère-Maxwell

The second equation is:

$$\nabla \times \vec B = \mu_0 \vec J + \mu_0 \varepsilon_0 \frac{\partial \vec E}{\partial t}$$

Integrate it over a surface $S$ and apply Stokes' Theorem to the left side. For a fixed surface, the time derivative moves outside the integral:

$$\oint_{\partial S} \vec B \cdot d\vec s = \mu_0 \iint_{S} \vec J \cdot d\vec S + \mu_0 \varepsilon_0 \frac{d}{dt} \iint_{S} \vec E \cdot d\vec S$$

The first term on the right is the total current through the surface, $I_{\text{enc}}$. The second contains the electric flux $\Phi_E$. So:

$$\oint_{\partial S} \vec B \cdot d\vec s = \mu_0 I_{\text{enc}} + \mu_0 \varepsilon_0 \frac{d\Phi_E}{dt}$${key}

This is the Ampère-Maxwell law. A magnetic field circulates around a loop if current flows through it, and also if the electric flux through it is changing.

The second term is Maxwell's addition. Ampère's original law had only the current term. It fails for a charging capacitor: current flows in the wire, but no charge crosses the gap between the plates. A surface that passes through the wire catches the current, while a surface that passes through the gap catches none, and both have the same boundary. The changing electric field in the gap fixes this, because its flux term makes the two answers agree.

## 7. Summary

The two laws mirror each other:

**(1) Faraday's law:** a changing magnetic field creates a circulating electric field. $\mathcal{E} = -\dfrac{d\Phi_B}{dt}$.

**(2) Ampère-Maxwell law:** a current, or a changing electric field, creates a circulating magnetic field. $\oint \vec B \cdot d\vec s = \mu_0 I_{\text{enc}} + \mu_0 \varepsilon_0 \dfrac{d\Phi_E}{dt}$.

**(3) Stokes' Theorem** is the bridge. It converts each local statement about a curl into a statement about a whole loop, which is the form we can measure with a wire.

The negative sign in Faraday's law is Lenz's law: the induced effect opposes the change that produced it. The Ampère-Maxwell law has a positive sign.

## 8. Extension

In empty space there is no current, so $\vec J = 0$. Each changing field then produces the other: a changing $\vec B$ creates $\vec E$, and a changing $\vec E$ creates $\vec B$. Combining the two curl equations leads to waves, and the speed of these waves turns out to be $1/\sqrt{\mu_0 \varepsilon_0}$, which matches the measured speed of light. This is the result that showed light is an electromagnetic wave.

The other two Maxwell equations, Gauss's laws for $\vec E$ and $\vec B$, involve the divergence, not the curl, and they use the Divergence Theorem instead of Stokes' Theorem.
