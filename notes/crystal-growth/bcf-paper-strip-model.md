# Paper-strip model of Burton-Cabrera-Frank step spacing

## The idea

A crystal grown from vapor or solution can spiral. A screw dislocation that reaches the surface leaves a step that never closes, so every turn of the step winds around the emerging dislocation line like the thread of a screw. Burton, Cabrera and Frank (1951) showed that the spacing between these turns depends on supersaturation: more driving force packs the spirals closer together.

A paper model makes the geometry visible:

- Cut strips of paper, each a little narrower than the one before it.
- Wind them around a pencil (the screw axis), one strip per turn, so the outer turns sit over the inner ones.
- Each strip is one terrace. Its width is the distance between neighboring steps. Its edge height is one step height.

Reading the model: where the strips are wide, steps are far apart and the surface is flat for longer. Where they narrow toward the center, the steps crowd together. Shrinking the strip widths steadily toward the axis gives a spiral whose step spacing falls off as you approach the dislocation.

## What the paper gets right

- The topology: one continuous stepped surface wound around one axis, with a single step height per turn.
- The qualitative link: tighter spacing of emerging spirals means narrower terraces.

## What the paper leaves out

- **Surface diffusion.** In the real crystal, adatoms (atoms that sit on a terrace) wander until they meet a step. The diffusion length sets how far an adatom gets before attaching. Paper has no diffusion, so a terrace width is just a number I chose.
- **Kink density.** Steps are not smooth lines. They have kinks, and atoms attach at kinks first. Kink density controls step stiffness and how the step moves. The strip edges are perfectly straight, so this is absent.
- **Supersaturation.** This is the driving force. In the BCF picture it sets the adatom concentration on the terraces and therefore the spacing. In the paper model, supersaturation is hidden in my choice of width ratio. Nothing in the paper says what value it should have.
- **Time.** Real spirals grow and their spacing can change as the crystal grows. The paper is one frozen snapshot.

## Why I still like it

It is a cheap way to see the claim that a single screw dislocation makes a self-similar staircase, and to check my intuition that closer spacing must mean narrower strips. The places where it fails (diffusion, kinks, supersaturation) are exactly the physics that the full BCF theory is about, so the model shows where the theory has to do work.
