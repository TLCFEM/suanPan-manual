# Modifier

## Brief

Sometimes it is necessary to modify the existing element data.
A concrete example is the damping matrix used in dynamic analyses.

In a standard element, stiffness matrix could be solely computed according to its formulation.
However, mass matrix could be formulated in multiple ways such as consistent, lumped, to name a few.
For lumped formulation, there are also several versions.
If the Rayleigh type damping is used, damping matrix shall be related to both mass matrix and stiffness matrix.
Furthermore, the weights shall be computed based on global structure properties, in other words, it is not possible to determine those weights within the element.
Besides, other types of damping formulation could also be used.

Such variance existing in element formulation raises a demand of the `Modifier` class.
A `Modifier` object can exist independently and can access and modify some data of the target elements.
This provides great convenience in defining customizable behavior for different elements.

## Background

The semi-discrete equations of motion of a structure are

$$
\mathbf M\ddot{\mathbf u}+\mathbf C\dot{\mathbf u}+\mathbf K\mathbf u=\mathbf f ,
$$

with assembled mass, damping and stiffness matrices.
A modifier acts on the element matrices $$\mathbf M_e$$, $$\mathbf C_e$$ and $$\mathbf K_e$$ before assembly, so it can implement choices that an individual element cannot make on its own.

The mass matrix is not unique.
The consistent form

$$
\mathbf M_e^c=\int_{\Omega_e}\rho\,\mathbf N^{\mathrm T}\mathbf N\,\mathrm d\Omega_e
$$

uses the same shape functions $$\mathbf N$$ as the displacement interpolation and preserves the kinetic energy of the interpolated field, but it couples neighbouring DoFs.
A lumped matrix keeps the total mass while removing the coupling,

$$
M^{l}_{ii}=\sum_j M^c_{ij}.
$$

Diagonal mass is cheaper and is required by many explicit integrators, while consistent mass is usually more accurate for wave propagation.
Rotational DoFs carry entries representing the rigid-body kinetic energy $$\tfrac12\mathbf\omega\cdot\mathbf I\mathbf\omega$$; the point-mass elements on the [`Mass`](../Special/Mass.md) page are already lumped.

The damping matrix is even less uniquely defined.
Rayleigh damping assumes $$\mathbf C=a\mathbf M+b\mathbf K$$, and the general form used below is a linear combination of mass, initial, current and trial stiffness matrices.
The weights depend on global modal properties and therefore cannot be chosen inside an element; a modifier computes the element damping matrices once and lets the assembly build the global matrix.

Nonviscous damping replaces $$\mathbf C\dot{\mathbf u}$$ by a hereditary convolution,

$$
\mathbf f_d(t)=\int_0^t\mathbf g(t-\tau)\dot{\mathbf u}(\tau)\,\mathrm d\tau .
$$

With an exponential kernel $$\mathbf g(t)=\sum_k\mathbf m_k e^{-s_k t}$$ the integral can be advanced recursively from the current and previous velocities without storing the whole history, which is the idea behind [`ElementalNonviscous`](ElementalNonviscous.md).
A related approach forms a bell-shaped frequency-dependent damping ratio from mass and stiffness matrices at element level, as in [`ElementalLee`](ElementalLee.md), whereas [`LinearViscosity`](LinearViscosity.md) simply sets a diagonal element damping matrix proportional to velocity.

!!! info "deviation from theory"
    An element-level damping matrix is assembled from the modified element matrices, whereas a global Rayleigh model forms the damping matrix after global assembly.
    The two approaches do not in general give the same modal damping ratios for the same coefficients.

## Remarks

1. For all the following modifiers presented, if no element tag is provided, the modifier applies to all local elements in the domain; an explicitly listed element is included only when it is active and local.
2. All modifiers would be applied in the order of how they are defined.
   This is because the modified data would be used in another modifier, for example, it is possible to apply a lumped mass modifier and then use the modified mass matrix to form a Rayleigh damping matrix.
3. The lumped mass modifiers operate on element mass matrices; the lumped point masses themselves are defined by [`Mass`](../Special/Mass.md) and [`MassPoint2D`](../Special/MassPoint.md).
4. The elemental damping modifiers [`ElementalLee`](ElementalLee.md), [`ElementalNonviscous`](ElementalNonviscous.md), [`LinearViscosity`](LinearViscosity.md) and [`ElementalModal`](#elemental-modal-damping) work on element matrices, so each element can record its own dissipated energy.
   In a global model such as [`RayleighNewmark`](../../Integrator/Implicit/Newmark/RayleighNewmark.md) the dissipated energy can only be recovered from global quantities.
5. Dynamic modifiers are applied only in a dynamic analysis and only to elements that allow the corresponding matrix to be modified.

## Simple Lumped Mass

The `LumpedSimple` modifier replaces each nonempty targeted trial mass matrix by a diagonal matrix whose diagonal entries are the column sums of the matrix; for a symmetric mass matrix these equal the row sums.
It skips elements that disallow mass modification, including the [`Mass`](../Special/Mass.md) elements.

```
modifier LumpedSimple (1) (2...)
# (1) int, unique modifier tag
# (2...) int, element tags
```

## Scale Lumped Mass

For each local DoF index, the `LumpedScale` modifier sums the corresponding column masses and diagonal entries over all nodes of the element, computes the ratio of the two sums, and scales the diagonal entries of that index by the ratio.
All off-diagonal entries are then set to zero, a zero diagonal sum leaves that DoF index at zero, and elements with an empty trial mass or that disallow mass modification are skipped.

```
modifier LumpedScale (1) (2...)
# (1) int, unique modifier tag
# (2...) int, element tags
```

## Rayleigh Damping

The damping matrix would be defined as

$$
C=aM+bK_C+cK_I+dK_T,
$$

where $$M$$ is the mass matrix, $$K_C$$ is the current tangent stiffness matrix (converged from the last step), $$K_I$$ is the initial stiffness and $$K_T$$ is the trial stiffness of current iteration.
When `nlgeom` is active, the current geometric stiffness is added only to the $$bK_C$$ term and the trial geometric stiffness only to the $$dK_T$$ term; the $$cK_I$$ term has no geometric contribution.
To retain quadratic convergence rate, one shall only use $$K_I$$ and $$K_C$$.
But $$K_I$$ also leads to unwanted response.

```
modifier Rayleigh (1) (2) (3) (4) (5) (6...)
# (1) int, unique modifier tag
# (2) double, a
# (3) double, b
# (4) double, c
# (5) double, d
# (6...) int, element tags
```

## Elemental Modal Damping

The rigid body modes are assumed to be undamped, and modes whose absolute eigenvalue is at least the squared cut-off frequency are ignored.
For each targeted element that allows viscous modification and has nonempty current mass and stiffness matrices, the generalised eigenproblem is solved; no consistency requirement is imposed on the mass matrix.
With eigenvector $$\phi_i$$ and eigenvalue $$\lambda_i$$, the damping matrix adds $$2D\sqrt{\lambda_i}\,\theta_i\theta_i^{\mathrm T}/(\theta_i^{\mathrm T}M\theta_i)$$ for $$|\lambda_i|<f_c^2$$, where $$\theta_i=M\phi_i$$ and $$f_c$$ is the cut-off frequency.
The assembled matrix is replaced by its element-wise modulus, stored as `trial_viscous`, and multiplied by the trial velocity to form `trial_damping_force`.

```
modifier ElementalModal (1) (2) (3) (4...)
# (1) int, unique modifier tag
# (2) double, cut-off frequency
# (3) double, damping ratio
# (4...) int, element tags
```
