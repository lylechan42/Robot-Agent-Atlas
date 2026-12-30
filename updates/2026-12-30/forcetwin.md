# Let go of the door to test the model

A person can pull harder when a door resists. After release, the closing motion depends on the door itself. ForceTwin uses that distinction to check dynamics inferred from human interaction.

[ForceTwin, Tables II–III](https://arxiv.org/html/2609.21751v1#S4.T3.fig2) · [Released assets](https://huggingface.co/datasets/timengelbracht/forcetwin-assets/tree/3fbeaf1842ada03bc2d388cb4592feb058a77f6c) · [Source and checks](audit/capture/README.md)

## What happens after the person stops helping?

An instrumented handheld gripper records motion and force during deliberately varied pulls. After fitting the joint and its dynamics, the authors release two doors at two angles. The model predicts closing time without a person controlling the door.

| Door and angle | Real | Visual prior | ForceTwin |
|---|---:|---:|---:|
| Metal 45° | 5.6 s | 2.1 s | 5.9 s |
| Metal 90° | 8.4 s | 2.5 s | 8.8 s |
| Wood 45° | 3.7 s | 2.0 s | 5.0 s |
| Wood 90° | 5.0 s | 2.4 s | 6.0 s |

The authors report 57.7% versus 16.3% mean absolute relative error. A separate six-second test begins with the robot already grasping the handle. Mean progress across nine robot–object pairs rises from 59.7% to 87.3%. This leaves grasp acquisition untested.

[PhysVLMM](https://arxiv.org/html/2610.40539v1#S3.T2) shows how much the operator matters. In 253 held-out human pulls across 18 homes, 74% ended in the last fifth of travel. Always predicting the end stop gave a final-position score of 0.164 against the model’s 0.315, lower being better. In a separate simulation of 12,320 fixed-force pulls the order reversed, 0.743 against 0.062. The latter used synthetic dynamics.

## What must travel with the asset?

The five public assets include joint properties and a mechanism file. Inertia, Coulomb friction and viscous damping already live in the USD. The [callback](https://huggingface.co/datasets/timengelbracht/forcetwin-assets/blob/3fbeaf1842ada03bc2d388cb4592feb058a77f6c/forcetwin_mechanism.py) adds the remaining position-dependent and directional effects each step. An importer can display the door correctly while losing its closing behavior.

We checked the manifest, USD attributes, companion files and forward and inverse terms at [45 joint states](audit/capture/check_twin.txt). The values agree internally. We did not run the engine. A useful import test would release the door at both angles before and after conversion, with the callback disabled as a negative control.

[Cloth prediction](has.md) · [Policy transfer](twinscaler.md)
