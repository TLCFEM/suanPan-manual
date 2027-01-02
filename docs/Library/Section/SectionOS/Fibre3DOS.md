# Fibre3DOS

3D OS Fibre Section

## References

1. [Distributed plasticity analysis of steel building structural systems](https://www.proquest.com/dissertations-theses/distributed-plasticity-analysis-steel-building/docview/304696456/se-2)
2. [ISBN 978-0-470-17266-7](https://search.worldcat.org/search?q=bn:9780470172667)

## Syntax

```text title="Fibre3DOS"
section Fibre3DOS (1) [(2)...]
# (1) int, unique section tag
# [(2)...] int, associated section tags
```

## Section assembly

List the tags of [Cell3DOS](Cell3DOS.md) cells or other OS3D sections.
The section skips unavailable or incompatible entries with a warning.
It sums the area, mass per unit length, resistance and stiffness contributions of the accepted sections.
All cells share the same reference axis and local coordinate system.

## Section deformations

At each [B31OS](../../Element/Beam/B31OS.md) integration point, `E` records the following 12 committed quantities.

$$
\begin{bmatrix}
u'&v'&w'&v''&w''&\phi&\phi'&\phi''&\theta_{z,i}&\theta_{z,j}&\theta_{y,i}&\theta_{y,j}
\end{bmatrix}
$$

Primes denote derivatives along the beam.
The cell uses the four end rotations in the vector $$\boldsymbol\theta$$ in the order shown above.
The slopes $$v'$$ and $$w'$$ are recorded but do not enter the cell strain directly.

## Cell strains

For a cell at $$(y,z)$$, let $$r^2=y^2+z^2$$.
The uniform contribution from bending is

$$
\varepsilon_b=\boldsymbol\theta^{\mathrm T}\mathbf H\boldsymbol\theta,
\qquad
\mathbf H=\frac{1}{60}
\begin{bmatrix}
4&-1&0&0\\
-1&4&0&0\\
0&0&4&-1\\
0&0&-1&4
\end{bmatrix}.
$$

The cell passes three strains to its material.

$$
\begin{aligned}
\varepsilon_{11} &= u'+\varepsilon_b-yv''-zw''+\omega\phi''+(zv''-yw'')\phi+\tfrac12 r^2(\phi')^2,\\
\gamma_{12} &= (p_y-z)\phi',\\
\gamma_{13} &= (p_z+y)\phi'.
\end{aligned}
$$

Here $$p_y$$ and $$p_z$$ are the local derivatives of the warping function $$\omega$$.

## Section resultants

`S` records six committed resultants in the order $$[P,M_z,M_y,W,B,T_{sv}]$$.
With cell axial force $$N=A\sigma_{11}$$, the sums over all cells are

$$
\begin{aligned}
P &= \sum N, & M_z &= -\sum yN, & M_y &= \sum zN,\\
W &= \sum r^2 N, & B &= \sum \omega N, &
T_{sv} &= \sum A\big[(p_y-z)\tau_{12}+(p_z+y)\tau_{13}\big].
\end{aligned}
$$

The last three entries are the Wagner stress resultant, bimoment and St. Venant torque.
The internal resistance conjugate to $$\phi'$$ is $$T_{sv}+\phi'W$$.
The recorder reports these two contributions separately through $$T_{sv}$$ and $$W$$.

## Example

See the [thin-walled section example](../../../Example/Structural/Statics/thin-walled-section.md).
