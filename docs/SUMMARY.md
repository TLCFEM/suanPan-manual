# Introduction

* [Introduction](README.md)

## Basic

* [Overview](Basic/Overview.md)
* Getting Started
    * [Obtain the Application](Basic/GettingStarted/Obtain.md)
    * [Your First Analysis](Basic/GettingStarted/Analyze.md)
    * [Model Syntax](Basic/GettingStarted/Syntax.md)
    * [Model Structure](Basic/GettingStarted/Structure.md)
* Usage
    * [Command-Line Configuration](Basic/Usage/Config.md)
    * [Editor Setup](Basic/Usage/Editors.md)
    * [Performance Tweaks](Basic/Usage/Performance.md)
    * [Automation and System Integration](Basic/Usage/Automation.md)
* Building
    * [Compile the Application](Basic/Building/Compile.md)
    * Platform Guides
        * [Windows](Basic/Building/Platforms/Windows.md)
        * [Linux](Basic/Building/Platforms/Linux.md)
        * [macOS](Basic/Building/Platforms/MacOS.md)
    * [Build Options](Basic/Building/Options.md)
    * [Build the Manual](Basic/Building/Build.md)
* Advanced
    * [Architecture Design](Basic/Advanced/Architecture.md)
    * [Parallelism Mechanisms](Basic/Advanced/Parallelism.md)
    * [Run on Clusters](Basic/Advanced/Cluster.md)

## Example

* Developer
    * [element template](Example/Developer/element-template.md)
    * [material template](Example/Developer/material-template.md)
* Solid
    * [wave propagation](Example/Solid/wave-propagation.md)
* Geotechnical
    * [triaxial compression of sand](Example/Geotechnical/triaxial-compression-of-sand.md)
    * [triaxial compression and strip footing settlement](Example/Geotechnical/triaxial-compression-and-strip-footing-settlement.md)
    * [slope analysis](Example/Geotechnical/slope-analysis.md)
* Structural
    * Statics
        * [bending of a cantilever beam](Example/Structural/Statics/bending-of-a-cantilever-beam.md)
        * [bifurcation of a cantilever beam](Example/Structural/Statics/bifurcation-of-a-cantilever-beam.md)
        * [double-edge notched specimen](Example/Structural/Statics/double-edge-notched-specimen.md)
        * [lees frame](Example/Structural/Statics/lees-frame.md)
        * [notched beam under cyclic loading](Example/Structural/Statics/notched-beam-under-cyclic-loading.md)
        * [rc section analysis](Example/Structural/Statics/rc-section-analysis.md)
        * [truss roof](Example/Structural/Statics/truss-roof.md)
        * [uniform tension of a rubber specimen](Example/Structural/Statics/uniform-tension-of-a-rubber-specimen.md)
        * [thin-walled section analysis for frame structures](Example/Structural/Statics/thin-walled-section.md)
        * [calibration of subloading surface model](Example/Structural/Statics/calibration-subloading.md)
    * Dynamics
        * [bouncing of a ball](Example/Structural/Dynamics/bouncing-of-a-ball.md)
        * [mass-spring-dashpot system](Example/Structural/Dynamics/mass-spring-dashpot-system.md)
        * [dynamic analysis of a portal frame](Example/Structural/Dynamics/dynamic-analysis-of-a-portal-frame.md)
        * [modal analysis of a shear building](Example/Structural/Dynamics/modal-analysis-of-a-shear-building.md)
        * [elemental damping](Example/Structural/Dynamics/elemental-damping.md)
        * [particle collision](Example/Structural/Dynamics/particle-collision.md)
        * [response history analysis of an elastic coupled wall](Example/Structural/Dynamics/response-history-analysis-of-an-elastic-coupled-wall.md)
        * [multi-support excitation](Example/Structural/Dynamics/multi-support-excitation.md)
        * [triple pendulum](Example/Structural/Dynamics/triple-pendulum.md)
        * [computing response spectrum](Example/Structural/Dynamics/computing-response-spectrum.md)
        * [integrate with python](Example/Structural/Dynamics/integrating-preprocessing-with-python.md)
        * [process ground motion](Example/Structural/Dynamics/process-ground-motion.md)
    * Hybrid
        * [vibration of a displaced beam](Example/Structural/Hybrid/vibration-of-a-displaced-beam.md)
    * Buckling
        * [buckling analysis of a cantilever beam](Example/Structural/Buckling/buckling-analysis-of-a-cantilever-beam.md)
    * Contact
        * [contact between beam and block](Example/Structural/Contact/contact-between-beam-and-block.md)
        * [contact in 3d space](Example/Structural/Contact/contact-in-3d-space.md)
    * Optimization
        * [evolutionary structural optimization](Example/Structural/Optimization/evolutionary-structural-optimization.md)
    * Isogeometric Analysis
        * [linear analysis of a single element](Example/Structural/IGA/linear-analysis-of-a-single-element.md)
* Miscellaneous
    * [batch execution for automation](Example/Miscellaneous/batch-execution.md)

## Command Collection

* [Overview](Collection/Overview.md)
* Define
    * [amplitude](Collection/Define/amplitude.md)
    * [bc](Collection/Define/bc.md)
    * [constraint](Collection/Define/constraint.md)
    * [domain](Collection/Define/domain.md)
    * [element](Collection/Define/element.md)
    * [expression](Collection/Define/expression.md)
    * [file](Collection/Define/file.md)
    * [generate](Collection/Define/generate.md)
    * [group](Collection/Define/group.md)
    * [import](Collection/Define/import.md)
    * [initial](Collection/Define/initial.md)
    * [interaction](Collection/Define/interaction.md)
    * [load](Collection/Define/load.md)
    * [mass](Collection/Define/mass.md)
    * [material](Collection/Define/material.md)
    * [modifier](Collection/Define/modifier.md)
    * [node](Collection/Define/node.md)
    * [orientation](Collection/Define/orientation.md)
    * [recorder](Collection/Define/recorder.md)
    * [section](Collection/Define/section.md)
    * [variable](Collection/Define/variable.md)
* Configure
    * [analyze](Collection/Configure/analyze.md)
    * [converger](Collection/Configure/converger.md)
    * [criterion](Collection/Configure/criterion.md)
    * [integrator](Collection/Configure/integrator.md)
    * [precheck](Collection/Configure/precheck.md)
    * [solver](Collection/Configure/solver.md)
    * [step](Collection/Configure/step.md)
* Process
    * [benchmark](Collection/Process/benchmark.md)
    * [clear](Collection/Process/clear.md)
    * [command](Collection/Process/command.md)
    * [enable](Collection/Process/enable.md)
    * [example](Collection/Process/example.md)
    * [exit](Collection/Process/exit.md)
    * [fullname](Collection/Process/fullname.md)
    * [license](Collection/Process/license.md)
    * [lis](Collection/Process/lis.md)
    * [list](Collection/Process/list.md)
    * [magma](Collection/Process/magma.md)
    * [materialtest](Collection/Process/materialtest.md)
    * [materialtestbyload](Collection/Process/materialtestbyload.md)
    * [overview](Collection/Process/overview.md)
    * [peek](Collection/Process/peek.md)
    * [plot](Collection/Process/plot.md)
    * [protect](Collection/Process/protect.md)
    * [pwd](Collection/Process/pwd.md)
    * [qrcode](Collection/Process/qrcode.md)
    * [reset](Collection/Process/reset.md)
    * [save](Collection/Process/save.md)
    * [sectiontest](Collection/Process/sectiontest.md)
    * [set](Collection/Process/set.md)
    * [sleep](Collection/Process/sleep.md)
    * [summary](Collection/Process/summary.md)
    * [suspend](Collection/Process/suspend.md)
    * [terminal](Collection/Process/terminal.md)
    * [upsampling](Collection/Process/upsampling.md)
    * [use](Collection/Process/use.md)
    * [version](Collection/Process/version.md)
    * [sdof_response](Collection/Process/sdof_response.md)
    * [response_spectrum](Collection/Process/response_spectrum.md)

## Model Library

### Amplitude

* [Amplitude](Library/Amplitude/Amplitude.md)
* Special
    * [NZStrongMotion](Library/Amplitude/Special/NZStrongMotion.md)
* Universal
    * [Combine](Library/Amplitude/Universal/Combine.md)
    * [Constant](Library/Amplitude/Universal/Constant.md)
    * [Custom](Library/Amplitude/Universal/Custom.md)
    * [Decay](Library/Amplitude/Universal/Decay.md)
    * [Linear](Library/Amplitude/Universal/Linear.md)
    * [Modulated](Library/Amplitude/Universal/Modulated.md)
    * [Tabular](Library/Amplitude/Universal/Tabular.md)
    * [TabularSpline](Library/Amplitude/Universal/TabularSpline.md)
    * [Trig](Library/Amplitude/Universal/Trig.md)

### [Constraint](Library/Constraint/Constraint.md)

* [Interaction](Library/Constraint/Interaction.md)
* [LinearSpring2D](Library/Constraint/LinearSpring2D.md)
* [MPC](Library/Constraint/MPC.md)
* [UniformDisplacement](Library/Constraint/UniformDisplacement.md)
* [GroupUniformDisplacement](Library/Constraint/GroupUniformDisplacement.md)
* [MolecularDynamics2D](Library/Constraint/MolecularDynamics2D.md)
* [MolecularDynamics3D](Library/Constraint/MolecularDynamics3D.md)
* [ParticleCollision](Library/Constraint/ParticleCollision.md)
* [Sleeve2D](Library/Constraint/Sleeve2D.md)
* [Sleeve3D](Library/Constraint/Sleeve3D.md)
* [RigidWall](Library/Constraint/RigidWall.md)
* [RestitutionWall](Library/Constraint/RestitutionWall.md)
* [FixedLength](Library/Constraint/FixedLength.md)
* [MaxForce](Library/Constraint/MaxForce.md)
* [NodeLine](Library/Constraint/NodeLine.md)
* [NodeFacet](Library/Constraint/NodeFacet.md)
* [Embed2D](Library/Constraint/Embed2D.md)
* [Embed3D](Library/Constraint/Embed3D.md)
* [LJPotential2D](Library/Constraint/LJPotential2D.md)
* [MaximumGap2D](Library/Constraint/MaximumGap2D.md)
* [MinimumGap2D](Library/Constraint/MinimumGap2D.md)
* [MaximumGap3D](Library/Constraint/MaximumGap3D.md)
* [MinimumGap3D](Library/Constraint/MinimumGap3D.md)

### Converger

* [Converger](Library/Converger/Converger.md)
* Absolute
    * [AbsDisp](Library/Converger/Absolute/AbsDisp.md)
    * [AbsError](Library/Converger/Absolute/AbsError.md)
    * [AbsIncreDisp](Library/Converger/Absolute/AbsIncreDisp.md)
    * [AbsIncreAcc](Library/Converger/Absolute/AbsIncreAcc.md)
    * [AbsIncreEnergy](Library/Converger/Absolute/AbsIncreEnergy.md)
    * [AbsResidual](Library/Converger/Absolute/AbsResidual.md)
* Other
    * [FixedNumber](Library/Converger/Other/FixedNumber.md)
    * [Logic](Library/Converger/Other/Logic.md)
* Relative
    * [RelDisp](Library/Converger/Relative/RelDisp.md)
    * [RelError](Library/Converger/Relative/RelError.md)
    * [RelIncreDisp](Library/Converger/Relative/RelIncreDisp.md)
    * [RelIncreAcc](Library/Converger/Relative/RelIncreAcc.md)
    * [RelIncreEnergy](Library/Converger/Relative/RelIncreEnergy.md)
    * [RelResidual](Library/Converger/Relative/RelResidual.md)

### Criterion

* [Criterion](Library/Criterion/Criterion.md)
* [Logic](Library/Criterion/Logic.md)
* [MaxDisplacement](Library/Criterion/MaxDisplacement.md)
* [MaxHistory](Library/Criterion/MaxHistory.md)
* [MaxResistance](Library/Criterion/MaxResistance.md)
* [MinDisplacement](Library/Criterion/MinDisplacement.md)
* [MinHistory](Library/Criterion/MinHistory.md)
* [MinResistance](Library/Criterion/MinResistance.md)
* [StrainEnergyEvolution](Library/Criterion/StrainEnergyEvolution.md)

### Element

* Beam
    * [B21](Library/Element/Beam/B21.md)
    * [B21E](Library/Element/Beam/B21E.md)
    * [B21H](Library/Element/Beam/B21H.md)
    * [B31](Library/Element/Beam/B31.md)
    * [B31OS](Library/Element/Beam/B31OS.md)
        * [B31OS benchmarks](Library/Element/Beam/B31OS.BENCHMARK.md)
    * [EB21](Library/Element/Beam/EB21.md)
    * [EB31OS](Library/Element/Beam/EB31OS.md)
    * [F21](Library/Element/Beam/F21.md)
    * [F21H](Library/Element/Beam/F21H.md)
    * [F31](Library/Element/Beam/F31.md)
    * [NMB21](Library/Element/Beam/NMB21.md)
    * [NMB21E](Library/Element/Beam/NMB21E.md)
    * [NMB31](Library/Element/Beam/NMB31.md)
    * [MVLEM](Library/Element/Beam/MVLEM.md)
    * [Orientation](Library/Element/Beam/Orientation.md)
* Cube
    * [C3D20](Library/Element/Cube/C3D20.md)
    * [C3D4](Library/Element/Cube/C3D4.md)
    * [C3D8](Library/Element/Cube/C3D8.md)
    * [C3D8I](Library/Element/Cube/C3D8I.md)
    * [CIN3D8](Library/Element/Cube/CIN3D8.md)
    * [DC3D4](Library/Element/Cube/DC3D4.md)
    * [DC3D8](Library/Element/Cube/DC3D8.md)
* Membrane
    * [Couple Stress](Library/Element/Membrane/CS.md)
    * Phase Field
        * [DCP3](Library/Element/Membrane/PFM/DCP3.md)
        * [DCP4](Library/Element/Membrane/PFM/DCP4.md)
    * Axisymmetric
        * [CAX3](Library/Element/Membrane/Axisymmetric/CAX3.md)
        * [CAX4](Library/Element/Membrane/Axisymmetric/CAX4.md)
        * [CAX8](Library/Element/Membrane/Axisymmetric/CAX8.md)
    * Plane
        * [CP3](Library/Element/Membrane/Plane/CP3.md)
        * [CP4](Library/Element/Membrane/Plane/CP4.md)
        * [CP4I](Library/Element/Membrane/Plane/CP4I.md)
        * [CP5](Library/Element/Membrane/Plane/CP5.md)
        * [CP6](Library/Element/Membrane/Plane/CP6.md)
        * [CP7](Library/Element/Membrane/Plane/CP7.md)
        * [CP8](Library/Element/Membrane/Plane/CP8.md)
    * Mixed
        * [PS](Library/Element/Membrane/Mixed/PS.md)
        * [QE2](Library/Element/Membrane/Mixed/QE2.md)
    * Drilling
        * [Allman](Library/Element/Membrane/Drilling/Allman.md)
        * [GCMQ](Library/Element/Membrane/Drilling/GCMQ.md)
        * [GQ12](Library/Element/Membrane/Drilling/GQ12.md)
    * Infinite
        * [CINP4](Library/Element/Membrane/Plane/CINP4.md)
    * Geotechnical
        * [PCPE4DC](Library/Element/Membrane/Porous/PCPE4DC.md)
        * [PCPE4UC](Library/Element/Membrane/Porous/PCPE4UC.md)
        * [PCPE8DC](Library/Element/Membrane/Porous/PCPE8DC.md)
        * [PCPE8UC](Library/Element/Membrane/Porous/PCPE8UC.md)
    * [Membrane](Library/Element/Membrane/Membrane.md)
* Modifier
    * [Modifier](Library/Element/Modifier/Modifier.md)
    * [ElementalLee](Library/Element/Modifier/ElementalLee.md)
    * [ElementalNonviscous](Library/Element/Modifier/ElementalNonviscous.md)
    * [LinearViscosity](Library/Element/Modifier/LinearViscosity.md)
* Patch
    * [Patch](Library/Element/Patch/Patch.md)
    * [PatchCube](Library/Element/Patch/PatchCube.md)
    * [PatchQuad](Library/Element/Patch/PatchQuad.md)
* Plate
    * [DKT3](Library/Element/Plate/DKT3.md)
    * [DKT4](Library/Element/Plate/DKT4.md)
    * [Mindlin](Library/Element/Plate/Mindlin.md)
* Shell
    * [DKTS3](Library/Element/Shell/DKTS3.md)
    * [S4](Library/Element/Shell/S4.md)
    * [SGCMS](Library/Element/Shell/SGCMS.md)
    * [ShellBase](Library/Element/Shell/ShellBase.md)
* Special
    * [Contact2D](Library/Element/Special/Contact2D.md)
    * [Contact3D](Library/Element/Special/Contact3D.md)
    * [Damper01](Library/Element/Special/Damper01.md)
    * [Damper02](Library/Element/Special/Damper02.md)
    * [Embedded2D](Library/Element/Special/Embedded2D.md)
    * [Embedded3D](Library/Element/Special/Embedded3D.md)
    * [Joint](Library/Element/Special/Joint.md)
    * [Mass](Library/Element/Special/Mass.md)
    * [SingleSection](Library/Element/Special/SingleSection.md)
    * [Spring01](Library/Element/Special/Spring01.md)
    * [SphericalParticle2D](Library/Element/Special/SphericalParticle2D.md)
    * [SphericalParticle3D](Library/Element/Special/SphericalParticle3D.md)
    * [Spring02](Library/Element/Special/Spring02.md)
    * [Tie](Library/Element/Special/Tie.md)
    * [TranslationConnector](Library/Element/Special/TranslationConnector.md)
* Truss
    * [T2D2](Library/Element/Truss/T2D2.md)
    * [T2D2S](Library/Element/Truss/T2D2S.md)
    * [T3D2](Library/Element/Truss/T3D2.md)
    * [T3D2S](Library/Element/Truss/T3D2S.md)

### Group

* [CustomNodeGroup](Library/Group/CustomNodeGroup.md)
* [NodeGroup](Library/Group/NodeGroup.md)
* [ElementGroup](Library/Group/ElementGroup.md)
* [GroupGroup](Library/Group/GroupGroup.md)

### Integrator

* [Overview](Library/Integrator/Overview.md)
* [Linear](Library/Integrator/Linear.md)
* Implicit
    * [BatheTwoStep](Library/Integrator/Implicit/BatheTwoStep.md)
    * [GeneralizedAlpha](Library/Integrator/Implicit/GeneralizedAlpha.md)
    * [GSSSS](Library/Integrator/Implicit/GSSSS.md)
    * [OALTS](Library/Integrator/Implicit/OALTS.md)
    * Newmark
        * [LeeElementalNewmark](Library/Integrator/Implicit/Newmark/LeeElementalNewmark.md)
        * [LeeNewmark](Library/Integrator/Implicit/Newmark/LeeNewmark.md)
        * [LeeNewmarkFull](Library/Integrator/Implicit/Newmark/LeeNewmarkFull.md)
        * [LeeNewmarkIterative](Library/Integrator/Implicit/Newmark/LeeNewmarkIterative.md)
        * [Newmark](Library/Integrator/Implicit/Newmark/Newmark.md)
        * [NonviscousNewmark](Library/Integrator/Implicit/Newmark/NonviscousNewmark.md)
        * [UDNewmark](Library/Integrator/Implicit/Newmark/UDNewmark.md)
        * [UDANewmark](Library/Integrator/Implicit/Newmark/UDANewmark.md)
        * [RayleighNewmark](Library/Integrator/Implicit/Newmark/RayleighNewmark.md)
        * [WilsonPenzienNewmark](Library/Integrator/Implicit/Newmark/WilsonPenzienNewmark.md)
* Explicit
    * [BatheExplicit](Library/Integrator/Explicit/BatheExplicit.md)
    * [GeneralizedAlphaExplicit](Library/Integrator/Explicit/GeneralizedAlphaExplicit.md)
    * [GSSE](Library/Integrator/Explicit/GSSE.md)
    * [ICL](Library/Integrator/Explicit/ICL.md)
    * [Tchamwa](Library/Integrator/Explicit/Tchamwa.md)
    * [WAT2](Library/Integrator/Explicit/WAT2.md)

### Material

* Guide
    * [Metal](Library/Material/Guide/Metal.md)
    * [Customisation](Library/Material/Guide/Customisation.md)
* [Material1D](Library/Material/Material1D/Material1D.md)
    * Concrete
        * [ConcreteCM](Library/Material/Material1D/Concrete/ConcreteCM.md)
        * [ConcreteExp](Library/Material/Material1D/Concrete/ConcreteExp.md)
        * [ConcreteTsai](Library/Material/Material1D/Concrete/ConcreteTsai.md)
        * [ConcreteTable](Library/Material/Material1D/Concrete/ConcreteTable.md)
        * [ConcreteK4](Library/Material/Material1D/Concrete/ConcreteK4.md)
    * Degradation
        * [Degradation](Library/Material/Material1D/Degradation/Degradation.md)
        * [CustomStrainDegradation](Library/Material/Material1D/Degradation/CustomStrainDegradation.md)
        * [CustomStressDegradation](Library/Material/Material1D/Degradation/CustomStressDegradation.md)
        * [Dhakal](Library/Material/Material1D/Degradation/Dhakal.md)
        * [TrilinearStrainDegradation](Library/Material/Material1D/Degradation/TrilinearStrainDegradation.md)
    * Elastic
        * [BilinearElastic1D](Library/Material/Material1D/Elastic/BilinearElastic1D.md)
        * [Elastic1D](Library/Material/Material1D/Elastic/Elastic1D.md)
        * [AsymmElastic1D](Library/Material/Material1D/Elastic/AsymmElastic1D.md)
        * [MultilinearElastic1D](Library/Material/Material1D/Elastic/MultilinearElastic1D.md)
        * [PolyElastic1D](Library/Material/Material1D/Elastic/PolyElastic1D.md)
        * [NLE1D01](Library/Material/Material1D/Elastic/NLE1D01.md)
        * [Sinh1D](Library/Material/Material1D/Elastic/Sinh1D.md)
        * [Tanh1D](Library/Material/Material1D/Elastic/Tanh1D.md)
        * [CustomElastic1D](Library/Material/Material1D/Elastic/CustomElastic1D.md)
    * Hysteresis
        * [AFC](Library/Material/Material1D/Hysteresis/AFC.md)
        * [AFCN](Library/Material/Material1D/Hysteresis/AFCN.md)
        * [BilinearOO](Library/Material/Material1D/Hysteresis/BilinearOO.md)
        * [BilinearPO](Library/Material/Material1D/Hysteresis/BilinearPO.md)
        * [BoucWen](Library/Material/Material1D/Hysteresis/BoucWen.md)
        * [BWBN](Library/Material/Material1D/Hysteresis/BWBN.md)
        * [Flag](Library/Material/Material1D/Hysteresis/Flag.md)
        * [MPF](Library/Material/Material1D/Hysteresis/MPF.md)
        * [MultilinearOO](Library/Material/Material1D/Hysteresis/MultilinearOO.md)
        * [MultilinearPO](Library/Material/Material1D/Hysteresis/MultilinearPO.md)
        * [RambergOsgood](Library/Material/Material1D/Hysteresis/RambergOsgood.md)
        * [SimpleHysteresis](Library/Material/Material1D/Hysteresis/SimpleHysteresis.md)
        * [SlipLock](Library/Material/Material1D/Hysteresis/SlipLock.md)
        * [SteelBRB](Library/Material/Material1D/Hysteresis/SteelBRB.md)
        * [Trivial](Library/Material/Material1D/Hysteresis/Trivial.md)
        * [Gap01](Library/Material/Material1D/Hysteresis/Gap01.md)
    * Viscosity
        * [Kelvin](Library/Material/Material1D/Viscosity/Kelvin.md)
        * [Maxwell](Library/Material/Material1D/Viscosity/Maxwell.md)
        * [NonlinearViscosity](Library/Material/Material1D/Viscosity/NonlinearViscosity.md)
        * [BilinearViscosity](Library/Material/Material1D/Viscosity/BilinearViscosity.md)
        * [CustomViscosity](Library/Material/Material1D/Viscosity/CustomViscosity.md)
        * [Viscosity01](Library/Material/Material1D/Viscosity/Viscosity01.md)
        * [Viscosity02](Library/Material/Material1D/Viscosity/Viscosity02.md)
        * [CoulombFriction](Library/Material/Material1D/Viscosity/CoulombFriction.md)
        * [Nonviscous01](Library/Material/Material1D/Viscosity/Nonviscous01.md)
    * vonMises
        * [Subloading1D](Library/Material/Material1D/vonMises/Subloading1D.md)
        * [MultiSubloading1D](Library/Material/Material1D/vonMises/MultiSubloading1D.md)
        * [SubloadingViscous1D](Library/Material/Material1D/vonMises/SubloadingViscous1D.md)
        * [Balloon1D](Library/Material/Material1D/vonMises/Balloon1D.md)
        * [ArmstrongFrederick1D](Library/Material/Material1D/vonMises/ArmstrongFrederick1D.md)
        * [AFCO1D](Library/Material/Material1D/vonMises/AFCO1D.md)
        * [Bilinear1D](Library/Material/Material1D/vonMises/Bilinear1D.md)
        * [BilinearMises1D](Library/Material/Material1D/vonMises/BilinearMises1D.md)
        * [CustomGurson1D](Library/Material/Material1D/vonMises/CustomGurson1D.md)
        * [CustomMises1D](Library/Material/Material1D/vonMises/CustomMises1D.md)
        * [ExpGurson1D](Library/Material/Material1D/vonMises/ExpGurson1D.md)
        * [ExpMises1D](Library/Material/Material1D/vonMises/ExpMises1D.md)
        * [Mises1D](Library/Material/Material1D/vonMises/Mises1D.md)
        * [Multilinear1D](Library/Material/Material1D/vonMises/Multilinear1D.md)
        * [NonlinearGurson1D](Library/Material/Material1D/vonMises/NonlinearGurson1D.md)
        * [VAFCRP1D](Library/Material/Material1D/vonMises/VAFCRP1D.md)
* [Material2D](Library/Material/Material2D/Material2D.md)
    * [AxisymmetricElastic](Library/Material/Material2D/AxisymmetricElastic.md)
    * [Concrete21](Library/Material/Material2D/Concrete21.md)
    * [Concrete22](Library/Material/Material2D/Concrete22.md)
    * [DuncanSelig](Library/Material/Material2D/DuncanSelig.md)
    * [Elastic2D](Library/Material/Material2D/Elastic2D.md)
    * [Rebar2D](Library/Material/Material2D/Rebar2D.md)
* [Material3D](Library/Material/Material3D/Material3D.md)
    * CamClay
        * [BilinearCC](Library/Material/Material3D/Clay/CamClay/BilinearCC.md)
        * [ExpCC](Library/Material/Material3D/Clay/CamClay/ExpCC.md)
        * [CustomCC](Library/Material/Material3D/Clay/CamClay/CustomCC.md)
        * [NonlinearCamClay](Library/Material/Material3D/Clay/CamClay/NonlinearCamClay.md)
        * [ParabolicCC](Library/Material/Material3D/Clay/CamClay/ParabolicCC.md)
    * Concrete
        * [CDP](Library/Material/Material3D/Concrete/CDP.md)
        * [CDPM2](Library/Material/Material3D/Concrete/CDPM2.md)
        * [Rebar3D](Library/Material/Material3D/Concrete/Rebar3D.md)
        * [TableCDP](Library/Material/Material3D/Concrete/TableCDP.md)
        * [AbaqusCDP](Library/Material/Material3D/Concrete/AbaqusCDP.md)
        * [CustomCDP](Library/Material/Material3D/Concrete/CustomCDP.md)
    * Damage
        * [IsotropicDamage](Library/Material/Material3D/Damage/IsotropicDamage.md)
        * [LinearDamage](Library/Material/Material3D/Damage/LinearDamage.md)
    * DruckerPrager
        * [BilinearDP](Library/Material/Material3D/DruckerPrager/BilinearDP.md)
        * [ExpDP](Library/Material/Material3D/DruckerPrager/ExpDP.md)
        * [CustomDP](Library/Material/Material3D/DruckerPrager/CustomDP.md)
        * [NonlinearDruckerPrager](Library/Material/Material3D/DruckerPrager/NonlinearDruckerPrager.md)
    * Elastic
        * [BlatzKo](Library/Material/Material3D/Elastic/BlatzKo.md)
        * [IsotropicElastic3D](Library/Material/Material3D/Elastic/IsotropicElastic3D.md)
        * [IsotropicNonlinearElastic3D](Library/Material/Material3D/Elastic/IsotropicNonlinearElastic3D.md)
        * [MooneyRivlin](Library/Material/Material3D/Elastic/MooneyRivlin.md)
        * [NLE3D01](Library/Material/Material3D/Elastic/NLE3D01.md)
        * [NonlocalIsotropicElastic3D](Library/Material/Material3D/Elastic/NonlocalIsotropicElastic3D.md)
        * [OrthotropicElastic3D](Library/Material/Material3D/Elastic/OrthotropicElastic3D.md)
        * [Yeoh](Library/Material/Material3D/Elastic/Yeoh.md)
    * Orthotropic
        * [BilinearHoffman](Library/Material/Material3D/Orthotropic/BilinearHoffman.md)
        * [BilinearTsaiWu](Library/Material/Material3D/Orthotropic/BilinearTsaiWu.md)
        * [CustomHoffman](Library/Material/Material3D/Orthotropic/CustomHoffman.md)
        * [CustomTsaiWu](Library/Material/Material3D/Orthotropic/CustomTsaiWu.md)
        * [ExpHoffman](Library/Material/Material3D/Orthotropic/ExpHoffman.md)
        * [ExpTsaiWu](Library/Material/Material3D/Orthotropic/ExpTsaiWu.md)
        * [NonlinearHill](Library/Material/Material3D/Orthotropic/NonlinearHill.md)
        * [NonlinearHoffman](Library/Material/Material3D/Orthotropic/NonlinearHoffman.md)
        * [TimberPD](Library/Material/Material3D/Orthotropic/TimberPD.md)
        * [YLD0418P](Library/Material/Material3D/Orthotropic/YLD0418P.md)
    * Sand
        * [SimpleSand](Library/Material/Material3D/Sand/SimpleSand.md)
        * [DafaliasManzari](Library/Material/Material3D/Sand/DafaliasManzari.md)
    * vonMises
        * [ArmstrongFrederick](Library/Material/Material3D/vonMises/ArmstrongFrederick.md)
        * [BilinearJ2](Library/Material/Material3D/vonMises/BilinearJ2.md)
        * [BilinearPeric](Library/Material/Material3D/vonMises/BilinearPeric.md)
        * [CustomGurson](Library/Material/Material3D/vonMises/CustomGurson.md)
        * [TableGurson](Library/Material/Material3D/vonMises/TableGurson.md)
        * [CustomJ2](Library/Material/Material3D/vonMises/CustomJ2.md)
        * [ExpGurson](Library/Material/Material3D/vonMises/ExpGurson.md)
        * [ExpJ2](Library/Material/Material3D/vonMises/ExpJ2.md)
        * [MultilinearJ2](Library/Material/Material3D/vonMises/MultilinearJ2.md)
        * [NonlinearGurson](Library/Material/Material3D/vonMises/NonlinearGurson.md)
        * [NonlinearJ2](Library/Material/Material3D/vonMises/NonlinearJ2.md)
        * [NonlinearPeric](Library/Material/Material3D/vonMises/NonlinearPeric.md)
        * [PolyJ2](Library/Material/Material3D/vonMises/PolyJ2.md)
        * [VAFCRP](Library/Material/Material3D/vonMises/VAFCRP.md)
        * [Subloading](Library/Material/Material3D/vonMises/Subloading.md)
        * [Balloon](Library/Material/Material3D/vonMises/Balloon.md)
* MaterialOS
    * [ElasticOS](Library/Material/MaterialOS/ElasticOS.md)
* Wrapper
    * [Axisymmetric](Library/Material/Wrapper/Axisymmetric.md)
    * [Laminated](Library/Material/Wrapper/Laminated.md)
    * [Parallel](Library/Material/Wrapper/Parallel.md)
    * [PlaneStrain](Library/Material/Wrapper/PlaneStrain.md)
    * [PlaneSymmetric](Library/Material/Wrapper/PlaneSymmetric.md)
    * [PlaneStress](Library/Material/Wrapper/PlaneStress.md)
    * [Rotation2D](Library/Material/Wrapper/Rotation2D.md)
    * [Rotation3D](Library/Material/Wrapper/Rotation3D.md)
    * [Sequential](Library/Material/Wrapper/Sequential.md)
    * [Stacked](Library/Material/Wrapper/Stacked.md)
    * [Uniaxial](Library/Material/Wrapper/Uniaxial.md)
    * [OS146](Library/Material/Wrapper/OS146.md)
    * [OS146S](Library/Material/Wrapper/OS146S.md)
    * [Substepping](Library/Material/Wrapper/Substepping.md)
    * [Prestrain](Library/Material/Wrapper/Prestrain.md)

### Recorder

* [Recorder](Library/Recorder/Recorder.md)
* [ModalRecorder](Library/Recorder/ModalRecorder.md)
* [OutputType](Library/Recorder/OutputType.md)

### Section

* Code
    * [EU](Library/Section/Code/EU.md)
        * [EU validation](Library/Section/Code/EU.Validation.md)
    * [NZ](Library/Section/Code/NZ.md)
        * [NZ validation](Library/Section/Code/NZ.Validation.md)
    * [US](Library/Section/Code/US.md)
        * [US validation](Library/Section/Code/US.Validation.md)
* Section1D
    * [Circle1D](Library/Section/Section1D/Circle1D.md)
    * [Fibre1D](Library/Section/Section1D/Fibre1D.md)
    * [Rectangle1D](Library/Section/Section1D/Rectangle1D.md)
    * [TrussSection](Library/Section/Section1D/TrussSection.md)
* Section2D
    * [Bar2D](Library/Section/Section2D/Bar2D.md)
    * [Box2D](Library/Section/Section2D/Box2D.md)
    * [Circle2D](Library/Section/Section2D/Circle2D.md)
    * [CircularHollow2D](Library/Section/Section2D/CircularHollow2D.md)
    * [Fibre2D](Library/Section/Section2D/Fibre2D.md)
    * [HSection2D](Library/Section/Section2D/HSection2D.md)
    * [ISection2D](Library/Section/Section2D/ISection2D.md)
    * [Rectangle2D](Library/Section/Section2D/Rectangle2D.md)
    * [TSection2D](Library/Section/Section2D/TSection2D.md)
* Section3D
    * [Bar3D](Library/Section/Section3D/Bar3D.md)
    * [Box3D](Library/Section/Section3D/Box3D.md)
    * [Circle3D](Library/Section/Section3D/Circle3D.md)
    * [CircularHollow3D](Library/Section/Section3D/CircularHollow3D.md)
    * [Fibre3D](Library/Section/Section3D/Fibre3D.md)
    * [ISection3D](Library/Section/Section3D/ISection3D.md)
    * [Rectangle3D](Library/Section/Section3D/Rectangle3D.md)
    * [TSection3D](Library/Section/Section3D/TSection3D.md)
* SectionOS
    * [Cell3DOS](Library/Section/SectionOS/Cell3DOS.md)
    * [Fibre3DOS](Library/Section/SectionOS/Fibre3DOS.md)
* SectionNM
    * [SectionNM](Library/Section/SectionNM/SectionNM.md)
    * [NM2D1](Library/Section/SectionNM/NM2D1.md)
    * [NM2D2](Library/Section/SectionNM/NM2D2.md)
    * [NM2D3](Library/Section/SectionNM/NM2D3.md)
    * [NM2D3K](Library/Section/SectionNM/NM2D3K.md)
    * [NM3D1](Library/Section/SectionNM/NM3D1.md)
    * [NM3D2](Library/Section/SectionNM/NM3D2.md)
    * [NM3D3](Library/Section/SectionNM/NM3D3.md)
    * [NM3D3K](Library/Section/SectionNM/NM3D3K.md)

### Solver

* [BFGS](Library/Solver/BFGS.md)
* [MPDC](Library/Solver/MPDC.md)
* [Newton](Library/Solver/Newton.md)
* [AICN](Library/Solver/AICN.md)
* [Ramm](Library/Solver/Ramm.md)

### Step

* [Overview](Library/Step/Overview.md)
* [ArcLength](Library/Step/ArcLength.md)
* [Buckle](Library/Step/Buckle.md)
* [Dynamic](Library/Step/Dynamic.md)
* [Frequency](Library/Step/Frequency.md)
* [Optimization](Library/Step/Optimization.md)
* [Static](Library/Step/Static.md)

## Developer

* [Prerequisites](Developer/Prerequisites.md)
* C Style Interface
    * [material](Developer/C/material.md)
* CPP Style Interface
    * [material](Developer/CPP/material.md)
    * [element](Developer/CPP/element.md)
    * [constraint](Developer/CPP/constraint.md)
