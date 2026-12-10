# RelIncreEnergy

Relative Energy Increment

In the governing equation,

$$
\mathbf{K\cdot\Delta{}U=R},
$$

this converger tests the magnitude of the product of displacement increment and residual, viz.,

$$
\frac{\left|\mathbf{\Delta{}U\cdot{}R}\right|_\infty}{\left|\mathbf{\Delta{}U^0\cdot{}R^0}\right|_\infty}\leqslant{}tol,
$$

where $$\mathbf{\Delta{}U^0}$$ and $$\mathbf{R}^0$$ are the values of the first iteration.
