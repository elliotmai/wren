# Burton-Cabrera-Frank step model: spiral spacing from step speed

Status: working notebook page, written from memory. Constants and the
exact geometry still need checking against the 1951 paper and a textbook
before I trust any number here.

## The setup

A crystal grows from vapor or solution by adding molecules at steps on
its surface. A screw dislocation that reaches the surface gives a step
that never runs out: it winds around the dislocation core and forms a
spiral. Burton, Cabrera and Frank (1951) asked how fast such a spiral
advances and how its turns are spaced.

## What I am fairly sure of

- Each step moves at a normal speed v that depends on its radius of
  curvature r around the core. Steps with larger r grow faster in the
  driving-force sense, because a tightly curved step is less stable
  (Gibbs-Thomson effect).
- In the simple BCF form, v(r) = v_inf (1 - r_c / r), where r_c is a
  critical radius set by supersaturation and step energy, and v_inf is
  the speed of a straight step. Steps with r < r_c retreat.
- The spiral is roughly Archimedean. If the dislocation emits one
  revolution of step every period T, the spacing between successive
  turns is lambda = v * T, where v is the speed of the step that makes
  the turn. This is the kinematic core of the "spacing from step speed"
  idea.
- At low supersaturation r_c becomes large and the spiral spacing is
  controlled by the balance between step speed and the emission period.
  At high supersaturation spacing shrinks toward r_c-scale values.

## What I have not worked out

- The exact prefactor relating lambda to v_inf and r_c. My guess is a
  factor involving 2*pi and the tangential velocity, but I have not
  derived it.
- Whether T is set by the dislocation itself or by the step train
  (self-consistency). I need to read this.
- Whether the spiral is a steady state or a transient.

## Departures I have not verified: GAP

[GAP: protein crystals. Growth steps in proteins are often
two-dimensional nucleation-limited, with slow kinetics and strong
impurity effects. I do not yet know how far the linear v(r) law holds
for them, or whether lambda-from-v still applies when steps are
rough or kinetically blocked. Leave open until I have data or a paper.]

[GAP: organic molecular crystals. Anisotropic attachment energies,
solvent-mediated step kinetics, and polymorphic surfaces may break the
isotropic step-velocity assumption. Not yet checked.]

## Questions for later

- Does the BCF spacing law hold quantitatively for any measured system,
  or only as a scaling?
- Which constant in v(r) changes most between vapor, solution and
  melt growth?
