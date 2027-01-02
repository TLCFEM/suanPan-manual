# SphericalParticle2D

Spherical DEM Particle in 2D

A discrete-element particle that attaches a circular disc of given radius to a single node and carries the properties used by pairwise particle interactions: elastic modulus, Poisson ratio and damping, together with its mass.
The element defines no stiffness of its own; it contributes a constant diagonal mass matrix and exposes its parameters to the DEM contact constraints.

* Number of Nodes: 1
* Number of DoFs: 2 (Translation, Translation), or 3 if inertia is supplied
* DoF Label: U1, U2, optionally UR3
* Element Type: DEM
* Constant Mass Matrix, No Stiffness
* Does Not Support Body Force

## Background

The discrete element method (DEM) represents a particulate assembly as individual bodies whose motion is integrated in time and whose interactions are evaluated pairwise at contacts.
A `SphericalParticle2D` element attaches a circular disc of radius $$R$$ to one node and stores the parameters needed to evaluate a contact, but it defines no stiffness of its own.
It contributes only a constant diagonal mass matrix, $$\mathrm{diag}(m,m)$$, or $$\mathrm{diag}(m,m,I)$$ when rotational inertia is supplied.

For two particles $$i$$ and $$j$$ with centre distance $$d$$, the overlap or compression is

$$
\delta=R_i+R_j-d .
$$

A contact exists only for $$\delta>0$.
The implementation uses a Hertzian normal law with pair properties

$$
E^*=\left[\dfrac{1-\nu_i^2}{E_i}+\dfrac{1-\nu_j^2}{E_j}\right]^{-1},
\qquad
R^*=\left[\dfrac1{R_i}+\dfrac1{R_j}\right]^{-1},
\qquad
\eta^*=\dfrac{\eta_i+\eta_j}{2}.
$$

The unit chord is $$\hat{\mathbf r}_{ij}=(\mathbf x_i-\mathbf x_j)/d$$, directed from $$j$$ to $$i$$, and the relative normal velocity is $$v_n=(\mathbf v_i-\mathbf v_j)\cdot\hat{\mathbf r}_{ij}$$.
With

$$
k_n=\dfrac43 E^*\sqrt{R^*\,\delta},\qquad
c_n=k_n\,\eta^*,\qquad
F_n=c_n\,v_n-k_n\,\delta ,
$$

the interaction contributes the resistance $$F_n\hat{\mathbf r}_{ij}$$ to particle $$i$$ and $$-F_n\hat{\mathbf r}_{ij}$$ to particle $$j$.
The interaction is unilateral: it returns immediately when $$\delta\le0$$ and also skips the pair when $$F_n>0$$.
When assembled with `full=true` in an implicit integrator, the consistent tangent of $$F_n\hat{\mathbf r}_{ij}$$ is added to the global stiffness and $$c_n\hat{\mathbf r}_{ij}\hat{\mathbf r}_{ij}^{\mathrm T}$$ is added to the global damping with the same opposing nodal pattern.
Explicit integration skips tangent and damping assembly.

!!! warning "source sign convention"
    The source evaluates $$F_n=c_n v_n-k_n\delta$$ and skips the pair when $$F_n>0$$.
    At zero relative velocity a compressed pair therefore gives $$F_n<0$$, so the assembled force points opposite to the conventional repulsive Hertz direction.

General DEM formulations often add a tangential spring and Coulomb friction, but the current `Hertzian` interaction is frictionless and acts only along the line of centres.
Neighbour search is performed with a cell list whose cell size is twice the largest particle radius.

!!! warning "implementation limitation"
    The `Hertzian` interaction implements only the normal force law.
    Tangential springs and Coulomb friction, which are standard in DEM, are absent.

!!! warning "implementation limitation"
    The contact law uses only translational positions and velocities.
    Rotational DoFs do not affect pairwise contact.

!!! note "developer note"
    Rotational inertia is stored on the particle.
    The `MolecularDynamics2D` constraint is instantiated with rotation disabled.

## Syntax

```text title="SphericalParticle2D"
element SphericalParticle2D (1) (2) (3) (4) (5) (6) (7) [8]
# (1) int, unique element tag
# (2) int, node tag
# (3) double, particle radius
# (4) double, elastic modulus
# (5) double, Poisson ratio
# (6) double, damping
# (7) double, mass
# [8] double, optional rotational inertia
```

## Remarks

1. With five parameters `(3)...(7)`, the element is `SphericalParticle2D`: it has DoFs U1 and U2 and a mass matrix $$\mathrm{diag}(m,m)$$.
2. If the inertia `(8)` is given, `InertialSphericalParticle2D` is created instead: the UR3 DoF is added and the mass matrix becomes $$\mathrm{diag}(m,m,I)$$.
3. The radius, damping, elastic modulus and Poisson ratio are read by DEM interactions to build the effective radius, damping and modulus of a particle pair, so use a unit system consistent with the rest of the model.
4. Use this element together with an [interaction](../../../Collection/Define/interaction.md) and a `MolecularDynamics2D` constraint, as in the `Other/MD2D` example.
5. The interaction reads radius, elastic modulus, Poisson ratio and damping through the element parameter interface, while the mass only enters the diagonal mass matrix.
6. The storage scheme must be `full`, `sparse` or `sparse symmetric` so that the constraint can assemble the contact contributions into the global matrices.
7. The spatial variant with the same contact law is [`SphericalParticle3D`](SphericalParticle3D.md).

## References

1. [10.1680/geot.1979.29.1.47](https://doi.org/10.1680/geot.1979.29.1.47)
2. Über die Berührung fester elastischer Körper
3. [ISBN 978-0-521-34796-9](https://search.worldcat.org/search?q=bn:9780521347969)

## Example

```text
element SphericalParticle2D 1 1 1. 1e3 .2 1e-4 1.
```
