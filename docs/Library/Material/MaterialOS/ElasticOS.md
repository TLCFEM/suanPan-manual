# ElasticOS

Isotropic Elastic Material For Open Sections

[Cell3DOS](../../Section/SectionOS/Cell3DOS.md) supplies the axial strain and two engineering shear strains, including the effects of twist and warping.
`ElasticOS` returns the corresponding stresses with $$G=E/[2(1+\nu)]$$.

$$
\begin{bmatrix}\sigma_{11}\\\tau_{12}\\\tau_{13}\end{bmatrix}
=\begin{bmatrix}E&0&0\\0&G&0\\0&0&G\end{bmatrix}
\begin{bmatrix}\varepsilon_{11}\\\gamma_{12}\\\gamma_{13}\end{bmatrix}.
$$

## Syntax

```text title="ElasticOS"
material ElasticOS (1) (2) (3) [4]
# (1) int, unique tag
# (2) double, elastic modulus
# (3) double, Poisson's ratio
# [4] double, density, default: 0.0
```

## Remarks

* The constructor takes absolute values of both the elastic modulus and Poisson's ratio, so negative inputs cannot be used to change the sign of the stiffness.
* The stiffness is constant and the material has no history variables, so `trial_stress` is simply the matrix-vector product with `trial_strain`.
* For a nonlinear axial response with the same shear behaviour use [`OS146S`](../Wrapper/OS146S.md), which wraps a one-dimensional material and keeps an independent shear modulus.

## References

1. [ISBN 978-0-486-41181-1](https://search.worldcat.org/search?q=bn:9780486411811)
