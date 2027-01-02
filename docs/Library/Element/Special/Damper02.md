# Damper02/Damper04

Maxwell Model

* Does Not Support Body Force

The `Damper02` and `Damper04` are Maxwell models that use **displacement** and **velocity** as inputs, that is, element length is not used to compute strain or strain rate.

## References

The Maxwell model allows combinations of nonlinear springs and dampers.
The algorithm implemented is documented in the following paper.

1. [10.1016/j.ymssp.2021.108795](https://doi.org/10.1016/j.ymssp.2021.108795)

## Damper02

The `Damper02` is the 2D version.

* Number of Nodes: 2
* Number of DoFs: 2 (Translation, Translation)
* DoF Label: U1, U2

## Damper04

The `Damper04` is the 3D version.

* Number of Nodes: 2
* Number of DoFs: 3 (Translation, Translation, Translation)
* DoF Label: U1, U2, U3

## Background

A Maxwell model connects a spring and a dashpot in series.
For a prescribed end displacement $$\epsilon$$ and velocity $$\dot\epsilon$$, the two components carry the same force $$N$$ but share the deformation,

$$
\epsilon=\epsilon_s+\epsilon_d,\qquad
N=f_s(\epsilon_s)=f_d(\dot\epsilon_d).
$$

Eliminating $$\epsilon_d$$ gives a scalar evolution equation for the internal spring strain $$\epsilon_s$$, which has to be solved locally at every trial state.
The implementation uses the Newton--Raphson based state-determination algorithm of Chang and Lee, so the spring may be a rate-independent nonlinear model and the dashpot coefficient may depend on both displacement and velocity.

The element projects the end displacements and velocities onto the initial axis $$\mathbf c$$ and passes $$u=\mathbf c\cdot(\mathbf u_j-\mathbf u_i)$$ and $$v=\mathbf c\cdot(\mathbf v_j-\mathbf v_i)$$ to the Maxwell material, so the element length is again not used.
With $$\beta$$ the local time-integration parameter and $$\Delta t$$ the time increment, the factor $$\beta\Delta t$$ controls how the spring strain is interpolated over the increment; the source takes $$|\beta|$$ and clamps it to $$[0,1]$, with default $$0.5$$.
The element assembles the resulting force as $$\mathbf R_j=\mathbf c\,N$$, $$\mathbf R_i=-\mathbf R_j$$, and forms both a trial tangent stiffness and a trial damping matrix from the Maxwell material.

!!! info "deviation from theory"
    As in [`Damper01`](Damper01.md), the raw projected displacement and velocity are passed to the material without division by the element length.

!!! note "developer note"
    The series spring--dashpot state is found by a local iterative solution rather than by an analytical integration of the governing ODE.

## Syntax

```text title="Damper02"
element Damper02 (1) (2) (3) (4) (5) [6] [7] [8]
element Damper04 (1) (2) (3) (4) (5) [6] [7] [8]
# (1) int, unique tag
# (2) int, node i
# (3) int, node j
# (4) int, damper tag
# (5) int, spring tag
# [6] bool string, whether to use matrix in iteration, default: true
# [7] int, the maximum delay number, default: 0
# [8] double, beta, default: 0.5
```

## Remarks

1. Parameter `[7]` is the maximum consecutive local-failure count.
   With `[7]` equal to $$0$$ or $$1$$, any failed local iteration returns failure immediately.
   With `[7]=n>1`, the first $$n-1$$ consecutive failures reset the trial state to the converged state and return success, while the $$n$$-th consecutive failure returns failure.
   A successful local iteration resets the consecutive-failure count.
2. The `[8]` parameter controls the local time integration.
   It is stored as $$|\beta|$$ clamped to $$[0,1]$$; the default is $$0.5$$.
3. The parameter `[6]` selects the local solver, with `true` giving a three-by-three matrix Newton iteration and `false` a scalar iteration; the matrix form is more robust but costs more per iteration.
4. Both a tangent stiffness and a damping matrix are returned by the Maxwell material, in contrast to [`Damper01`](Damper01.md) where the spring is optional.
5. This element sets `modify_viscous` to false, so element damping modifiers such as [`LinearViscosity`](../Modifier/LinearViscosity.md) skip it.
6. The element assembles no mass matrix.

## Variants

`Damper05` is the revised 2D damper: `element Damper05 (1) (2) (3) (4)` takes two nodes and a damper material tag only.
It is not a Maxwell model: it inherits from `Damper01` rather than `Damper02` and has no spring, delay or beta arguments.
Its update calls the material with zero displacement and the projected relative velocity alone, and assembles only `trial_viscous_force` and `trial_viscous`; material stress resistance and trial stiffness are not assembled in `update_status()`.
`Damper06` is the same revised update in 3D, with three translational DoFs per node; see [Damper01](Damper01.md).
