# B31OS

3D Displacement Based Beam With Torsion and Warping

* Number of Nodes: 2
* Number of DoFs per node: 7 (Translation, Translation, Translation, Rotation, Rotation, Rotation, Warping)
* DoF Label: U1, U2, U3, UR1, UR2, UR3, WARP
* Consistent mass
* Does Not Support Body Force

## Background

`B31OS` integrates the response of an open section along the beam.
Use a [Fibre3DOS](../../Section/SectionOS/Fibre3DOS.md) section assembled from [Cell3DOS](../../Section/SectionOS/Cell3DOS.md) cells for elastic or inelastic material response.
For an elastic beam defined directly by seven properties, see [EB31OS](EB31OS.md).

Each node has three translations, three rotations and a scalar warping DoF.
`WARP` is the derivative of twist $$\phi'$$ along the beam.
Fixing this DoF restrains warping at the node while leaving the twist angle free unless separately restrained.

## References

1. [Distributed plasticity analysis of steel building structural systems](https://www.proquest.com/dissertations-theses/distributed-plasticity-analysis-steel-building/docview/304696456/se-2)
2. [Thin-Walled Elastic Beams](https://search.worldcat.org/search?q=ti:Thin-Walled+Elastic+Beams)
3. [ISBN 978-0-486-41181-1](https://search.worldcat.org/search?q=bn:9780486411811)

## Syntax

```text title="B31OS"
element B31OS (1) (2) (3) (4) (5) [6] [7]
# (1) int, unique element tag
# (2) int, node i
# (3) int, node j
# (4) int, section tag
# (5) int, orientation tag
# [6] int, number of integration points, default: 6
# [7] bool string, nonlinear geometry switch, default: false
```

## Interpolation and integration

Use [B3DOSL](Orientation.md) with the default geometry switch or [B3DOSC](Orientation.md) with the switch set to `true`.
The element checks both the orientation type and the switch during initialisation.
It clamps the requested number of Lobatto points between 4 and 20.

The orientation maps the 14 nodal DoFs to nine local deformations in the following order.

$$
\mathbf q=\begin{bmatrix}
\Delta L&\theta_{z,i}&\theta_{z,j}&\theta_{y,i}&\theta_{y,j}&\phi_i&\phi_j&\phi'_i&\phi'_j
\end{bmatrix}^{\mathrm T}
$$

The axial strain is uniform, $$u'=\Delta L/L_0$$, where $$L_0$$ is the initial length.
Cubic Hermite interpolation uses the end slopes $$v'=\theta_z$$ and $$w'=-\theta_y$$ for bending and the end values of $$\phi$$ and $$\phi'$$ for twist.
The [section strain calculation](../../Section/SectionOS/Fibre3DOS.md) uses the four end bending rotations to compute a uniform quadratic contribution to axial strain.

The section retains its nonlinear strain terms with either orientation.
With `B3DOSL`, the section geometric stiffness enters the element tangent directly.
With `B3DOSC`, the element combines it with the geometric stiffness of the transformation.

## Mass

For positive section mass per unit length, the element forms a constant $$14\times14$$ consistent mass matrix in the initial frame.
It includes axial and transverse inertia with bending rotation coupling.
There is no local torsional inertia, and both warping rows and columns are zero.

## Recording

Each Lobatto point contributes 12 section deformations for `E` or six section resultants for `S`, ordered from node i to node j.
See [Fibre3DOS](../../Section/SectionOS/Fibre3DOS.md) for the component order and signs.
With six points, a text recorder writes the time followed by 72 deformation values or 36 force values.

```text
recorder 1 plain Element E 1
recorder 2 plain Element S 1
```

## Example

See the [thin-walled section example](../../../Example/Structural/Statics/thin-walled-section.md).

## Benchmarks

We present some benchmark problems for the B31OS element.

For further references, please see [this](https://doi.org/10.1016/j.engstruct.2021.112239) paper and the references therein.

### Angle Section

![cantilever beam with angle section](Angle.svg)

The cantilever beam with the angle section is under an axial load applied at the shear centre.

#### Remarks

1. The section is not rotated.
2. The axial load is applied at the shear centre.
   The section is defined in the local coordinate system in which the shear centre is the origin.

```python
from subprocess import run
import shutil

from sectionproperties.post.fibre import to_fibre_section
from sectionproperties.pre import Geometry

b = 51
t = 6.5
a = 76
points = [(0, 0), (b, 0), (b, t), (t, t), (t, a), (0, a)]

facets = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]

geom = Geometry.from_points(
    points=points, facets=facets, control_points=[(t / 2, t / 2)]
).shift_section(-t / 2, -t / 2)
geom.create_mesh(mesh_sizes=2)
geom.plot_geometry()

to_fibre_section(geom, save_to="angle.sp", material_mapping={"default": 1})

pass
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_1_0.png)
    

We use the following model to test.

```python
from matplotlib import pyplot as plt
from h5py import File

model = """# cantilever beam with angle section
node 1 0 0 0
node 2 350 0 0
node 3 700 0 0
node 4 1050 0 0
node 5 1400 0 0

material ElasticOS 1 193.05 .3

file angle.sp

orientation B3DOSC 1 0. 0. -1.

element B31OS 1 1 2 1 1 6 1
element B31OS 2 2 3 1 1 6 1
element B31OS 3 3 4 1 1 6 1
element B31OS 4 4 5 1 1 6 1

fix2 1 E 1

cload 1 0 -60 1 5

hdf5recorder 1 Node U 5

step static 1
set ini_step_size 1E-2
set fixed_step_size true

converger RelIncreDisp 1 1E-10 20 1

analyze

save recorder 1

exit
"""

with open("angle.analysis.sp", "w") as f:
    f.write(model)

executable = ["suanPan", "suanPan.exe", "suanpan"]
is_run = False

for exe in executable:
    if shutil.which(exe):
        run([exe, "-f", "angle.analysis.sp"])
        is_run = True
        break

if is_run:
    with File("R1-U.h5", "r") as f:
        data = f["R1-U/R1-U5"]
        U1 = -data[:, 1]
        U2 = data[:, 2]
        U3 = -data[:, 3]
        LOAD = data[:, 0] * 60
    plt.plot(U1, LOAD, label="|U1|")
    plt.plot(U2, LOAD, label="|U2|")
    plt.plot(U3, LOAD, label="|U3|")
    plt.xlabel("displacement magnitude")
    plt.ylabel("axial load")
    plt.legend()
    plt.show()
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_3_0.png)
    

### Flat Bar

![cantilever beam with flat bar](Flat.svg)

```python
from sectionproperties.pre.library import rectangular_section

geom = rectangular_section(d=30, b=0.6).shift_section(-0.3, -15)
geom.create_mesh(mesh_sizes=0.05)
geom.plot_geometry()

to_fibre_section(geom, save_to="flat.sp", material_mapping={"default": 1})

pass
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_5_0.png)
    

Here we use the arc-length algorithm to solve the problem.

```python
model = """# cantilever beam with angle section
node 1 0 0 0
node 2 60 0 0
node 3 120 0 0
node 4 180 0 0
node 5 240 0 0

material ElasticOS 1 71.24 .31

file flat.sp

orientation B3DOSC 1 0. 0. -1.

element B31OS 1 1 2 1 1 6 1
element B31OS 2 2 3 1 1 6 1
element B31OS 3 3 4 1 1 6 1
element B31OS 4 4 5 1 1 6 1

fix2 1 E 1

hdf5recorder 1 Node U 5

refload 1 0 .001 2 5

step arclength 1
set ini_step_size 1
set fixed_step_size true

criterion MaxResistance 1 5 2 .1

converger RelIncreDisp 1 1E-10 20 1

analyze

save recorder 1

exit
"""

with open("flat.analysis.sp", "w") as f:
    f.write(model)

is_run = False

for exe in executable:
    if shutil.which(exe):
        run([exe, "-f", "flat.analysis.sp"])
        is_run = True
        break

if is_run:
    with File("R1-U.h5", "r") as f:
        data = f["R1-U/R1-U5"]
        U2 = data[:, 2]
        LOAD = data[:, 0] * 0.001  # reference load
    plt.plot(U2, LOAD, label="U2")
    plt.xlabel("displacement magnitude")
    plt.ylabel("transverse load")
    plt.legend()
    plt.show()
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_7_0.png)
    

### Flat Bar Twisting

```python
geom = rectangular_section(d=200, b=10).shift_section(-5, -100)
geom.create_mesh(mesh_sizes=2)
geom.plot_geometry()

to_fibre_section(geom, save_to="flat2.sp", material_mapping={"default": 1})

pass
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_9_0.png)
    

```python
model = """# cantilever beam with angle section
node 1 0 0 0
node 2 250 0 0
node 3 500 0 0
node 4 750 0 0
node 5 1000 0 0

material ElasticOS 1 200 .25

file flat2.sp

orientation B3DOSC 1 0. 0. -1.

element B31OS 1 1 2 1 1 6 1
element B31OS 2 2 3 1 1 6 1
element B31OS 3 3 4 1 1 6 1
element B31OS 4 4 5 1 1 6 1

fix2 1 E 1

displacement 1 0 1.4 4 5

hdf5recorder 1 Node RF 5

step static 1
set ini_step_size 1E-2
set fixed_step_size true

converger RelIncreDisp 1 1E-10 20 1

analyze

save recorder 1

exit
"""

with open("flat2.analysis.sp", "w") as f:
    f.write(model)

is_run = False

for exe in executable:
    if shutil.which(exe):
        run([exe, "-f", "flat2.analysis.sp"])
        is_run = True
        break

if is_run:
    with File("R1-RF.h5", "r") as f:
        data = f["R1-RF/R1-RF5"]
        torque = data[:, 4]
        twist = data[:, 0] * 1.4
    plt.plot(twist, torque)
    plt.xlabel("twist")
    plt.ylabel("torque")
    plt.show()
```

    
![png](B31OS.BENCHMARK_files/B31OS.BENCHMARK_10_0.png)
    

