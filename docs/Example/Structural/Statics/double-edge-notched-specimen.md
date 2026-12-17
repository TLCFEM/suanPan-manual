# [★★★☆☆] Double Edge Notched Specimen

The double edge notched specimen was investigated by [Nooru-Mohamed (1992)](http://resolver.tudelft.nl/uuid:a6a773f1-dacd-4598-aa6a-960dddf71117).
The specimen is a 200x200x50 mm plate of 2 mm mortar with 25 mm deep saw cuts on both sides, so the notch to depth ratio is $$a/d=.125$$.
The analysis follows load-path 4a of the thesis: a lateral shear force is applied first and held constant while axial tension is applied in displacement control.
This example is taken from the [thesis](https://doi.org/10.5281/zenodo.3731921).
The details of the model can be seen in Section 6.3.

The model can be downloaded [here](double-edge-notched-specimen.zip).

## Model Setup

The definitions of nodes and elements can be seen in `element_f.supan` and `node_f.supan`.

The model parameters are collected at the beginning of `dens_f.supan` so they can be edited without touching the rest of the file.
The `variable` command defines a macro that the parser replaces where it is referenced.

```
# elastic modulus and Poisson's ratio
variable E 3E4
variable nu .2
# tensile and compressive strengths
variable ft 3.3
variable fc 38.4
# normalized crack energy, gt = Gf / lc
variable gt 16E-3
# normalized crush energy
variable gc 8E-1
# constant lateral shear force in N, load-path 4a: 5E3, 4b: 10E3
variable Ps 5E3
# axial displacement in mm
variable ua .1
# initial sub-step size
variable dt 2E-3
# relative convergence tolerance
variable tol 1E-9
```

The material parameters follow the numerical simulation of the thesis, namely $$E=30\,\mathrm{GPa}$$, $$\nu=.2$$ and $$f_t=3.3\,\mathrm{MPa}$$.
The normalized crack energy is $$g_t=G_F/l_c$$, where $$G_F=.1\,\mathrm{N/mm}$$ and the characteristic element length is $$l_c=6.25\,\mathrm{mm}$$.

To ease the work of defining boundary conditions and load, some node groups can be defined first.
In total, four edges are used.
Here the `generatebypoint` command is used to find all relevant nodes.

```
# find all nodes on the line segment defined by (0,0) and (200,0)
generatebypoint nodegroup 1 0. 0. 200. 0.

# find all nodes on the line segment defined by (200,0) and (200,100)
generatebypoint nodegroup 2 200. 0. 200. 100.

# find all nodes on the line segment defined by (0,200) and (200,200)
generatebypoint nodegroup 3 0. 200. 200. 200.

# find all nodes on the line segment defined by (0,100) and (0,200)
generatebypoint nodegroup 4 0. 100. 0. 200.
```

The boundary conditions reproduce the two stiff loading frames of the mixed-mode machine.
The inner frame is fixed in the horizontal direction and the outer frame is fixed in the vertical direction.

```
# the drilling DoFs of all four edges are constrained
grouppenaltybc 1 ur3 1 2 3 4

# the inner frame is fixed in the horizontal direction
grouppenaltybc 2 1 2
# the outer frame is fixed in the vertical direction
grouppenaltybc 3 2 1
```

The lateral shear is applied as a total force of 5kN on the loading platen of edge 4.
A [`GroupUniformDisplacement`](../../../Library/Constraint/UniformDisplacement.md) constraint makes the platen rigid, so all its nodes share the same horizontal displacement and the nodal force is redistributed over the edge.

```
# all nodes of the lateral loading platen share the same horizontal displacement
groupuniformdisp 4 1 4

# lateral shear force
amplitude Tabular 1 h
cload 1 1 -$Ps 1 13
```

The axial tension is applied as a displacement on edges 2 and 3.
Two files `h` and `v` are used to define the amplitudes.

```
amplitude Tabular 2 v
groupdisplacement 2 2 $ua 2 3
```

If **VTK** is enabled, it is possible to record the distribution of tension damage at each converged substep.

```
hdf5recorder 1 Visualisation DT width 3 scale 0
```

Since we are not interested in the displacement, `scale` is simply set to zero.
The output files are automatically numbered with a total width of four.
The width is changed to three in this example.
The generated visualisation files can be loaded into **ParaView** as a group to generate animations.

The analysis has a duration of two seconds.
In the first second, the lateral shear force is ramped up while the axial DoFs are held at zero displacement.
In the second second, the axial displacement is ramped up while the lateral force is held constant.
The axial direction is displacement controlled since stable crack growth in tension requires deformation control.
The lateral direction is load controlled, as in load-path 4a of the thesis.
The thesis maintains zero axial load with free axial deformation during the lateral phase; in this single-step model the axial DoFs are held at zero displacement instead.

```
step static 1 2
set fixed_step_size 1
set ini_step_size $dt
converger RelIncreDisp 1 $tol 20 1
```

## Results

Results are shown as follows, which agree with experimental results.

![tension damage distribution](double-edge-notched-specimen-a.png)

![the first principal stress distribution](double-edge-notched-specimen-b.png)

## Element Deletion

It is possible to further define a criterion so that elements that exceed a certain value of $$d_t$$ are removed from the model.
This is an approach adopted widely to simulate crack propagation.

```
criterion MaxHistory 1 DT .9
```

The animation of crack development is shown as follows.

![crack development](double-edge-notched-specimen.gif)

## Performance

See a typical [profiling](double-edge-notched-specimen.html).
