# ElementalNonviscous

Nonviscous Elemental Damping

## References

1. [10.1016/j.ymssp.2024.111156](https://doi.org/10.1016/j.ymssp.2024.111156)

The kernel function is defined as a summation of exponential functions.

$$
g(t)=\sum_{i=1}^n m_i\exp(-s_it)
$$

The parameters $$m_i$$ and $$s_i$$ are complex numbers.

## Background

A nonviscous damping force is the convolution of the velocity history with a kernel, as described on the [`Modifier`](Modifier.md) page.
For an exponential kernel the convolution can be updated recursively instead of storing the whole velocity history.
With $$\Delta t$$ the time increment, the implementation forms the complex coefficients

$$
p_i=\dfrac{2}{\Delta t}+s_i,\qquad
s_i'=\dfrac{p_i-2s_i}{p_i},\qquad
m_i'=\dfrac{m_i}{p_i},
$$

and advances the element history force by

$$
\mathbf f_{d,e}^{n+1}=\mathbf f_{d,e}^{n}\operatorname{diag}(s')
+\big(\dot{\mathbf u}_e^{n}+\dot{\mathbf u}_e^{n+1}\big)\mathbf m'^{\mathrm T}.
$$

A diagonal tangent $$\operatorname{Re}\big(\sum_i m_i'\big)\mathbf I$$ is added to the element damping matrix.
Only matrix--vector products are needed, so the cost per step is low and no velocity history is stored.

!!! warning "implementation limitation"
    The added tangent is diagonal.
    Off-diagonal coupling between DoFs in the nonviscous kernel is not represented.

!!! note "developer note"
    The tangent uses only the real part of the summed coefficients.
    The convolution history is advanced with a trapezoidal combination of the current and previous velocities.

The parser reads repeated four-value groups and performs only two aggregate checks.
It rejects inputs if the signed sum of all imaginary parts of `m` and `s` exceeds $$10^{-10}$$, or if the squared magnitude $$|\sum_i m_i\exp(-10^8 s_i)|^2>10^{-10}$$.
It does not validate each conjugate pair individually and does not reject negative imaginary sums within that threshold.

## Syntax

```text title="ElementalNonviscous"
modifier ElementalNonviscous (1) (2) ((3) (4) (5) (6)...)
# (1) int, unique modifier tag
# (2) int, element tag
# (3) double, real part of `m_i`
# (4) double, imaginary part of `m_i`
# (5) double, real part of `s_i`
# (6) double, imaginary part of `s_i`

modifier ElementalNonviscousGroup (1) (2) ((3) (4) (5) (6)...)
# (1) int, unique modifier tag
# (2) int, element group tag
# (3) double, real part of `m_i`
# (4) double, imaginary part of `m_i`
# (5) double, real part of `s_i`
# (6) double, imaginary part of `s_i`
```

## Example

```text
modifier ElementalNonviscous 1 1 8. 0 2. 0 4. 0 1. 0
```

This defines a kernel function of the following form.

$$
g(t)=8\exp(-2t)+4\exp(-t)
$$

## Remarks

1. The four coefficients are supplied in the order real and imaginary parts of $$m_i$$, then real and imaginary parts of $$s_i$$; the parser accepts repeated four-value groups for additional exponential terms.
2. The parser only checks that the signed sum of the imaginary parts does not exceed $$10^{-10}$$ and that the squared kernel sum $$|\sum_i m_i\exp(-10^8 s_i)|^2$$ does not exceed $$10^{-10}$$; individual conjugate pairing is not strictly enforced.
3. `ElementalNonviscousGroup` takes an element group tag instead of a single element tag and applies the same kernel to all elements in that group.
4. During initialisation each targeted element receives a zero history matrix with $$n$$ columns, one per exponential term; if any targeted element already has a nonempty nonviscous history force, the modifier is disabled.
5. During update, elements failing the viscous-update or modification flags are skipped, and elements whose history column count does not match the number of terms are skipped.
6. The modifier applies only in a dynamic analysis and only to elements that permit modification of their nonviscous force and tangent.
