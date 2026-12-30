# What can a recording tell us about cloth?

Crobotia reports 6.1 mm of cloth prediction error on held-out phases. Simply continuing the last velocity gives 3.3 mm. For a robot about to change its grip, the useful question is what happens once that velocity changes.

[Crobotia film, 2:10–2:35](https://x.com/crobotia_ai/status/2138276205103358017) · [HAS viewer](https://crobotia.com/) · [Source checks](audit/capture/README.md)

## Three numbers from one shirt

The [first announcement](https://x.com/crobotia_ai/status/2133015790417072353) describes support for wearable cameras, handheld grippers and teleoperation. The later film reconstructs manipulation and varies cloth stiffness under the same recorded motion. At 2:25 it reports mean position error over 37 windows of eight frames at 50 Hz.

| Black shirt, 160 ms | Mean position error |
|---|---:|
| Initial fabric | 12.1 mm |
| Held-out phases | 6.1 mm |
| Constant velocity | 3.3 mm |

The comparison is against reconstructed motion. The 37 windows come from one recording. The striped shirt at 2:34 is a different experiment. The two simulated materials separate by 43.8 mm on average at 0.20 s. This measures how much the output changes with the material. Either prediction could still miss the real shirt.

The public viewer aligns images, depth, body motion and gripper trajectories. In the [two viewer payloads](audit/capture/check_has.txt), each excerpt indexes 660 frames from a longer take. We also recomputed the median position RMSE across 20 UMI recordings from the [separate trajectory report](https://crobotia.com/vio-accuracy). It is 22.57 mm, consistent with the published 22.6 mm. Those measurements concern device tracking. They cannot validate fabric motion or the estimated tension shown at 1:18.

## What does the simulator get to know?

- **Known contact.** [HermiteTwin](https://arxiv.org/html/2611.27282v1#S4.T2) fits the first 300 frames of eight recordings. It predicts the rest with recorded gripper motion and contact timing. The mean squared Chamfer distance falls from 120.40 to 67.75 mm² against the adapted PhysTwin baseline. Predicting when contact breaks remains a separate test.
- **Contact through the gripper.** In [RGBench](https://arxiv.org/html/2511.06434v2#A3.T5), directly moving cloth vertices gives 24.17 mm mean real-to-sim Chamfer distance across seven garment types for GarmentDynamics. Simulating the arm and gripper gives 40.99 mm. Both the arm and contact treatment change.
- **Repeatability.** [Same Action, Different Outcome](https://arxiv.org/html/2610.10801v1#S5.F8) collected 269 physical trials across 27 conditions. Four calibrated engines struggled to reproduce which conditions produced the most variation. Measure the range of real outcomes before treating one trajectory as the unique target.

## A test worth running

Fit on one set of grasps. Freeze the model. Change the grasp location and release time on hardware, then replay only the measured gripper commands. Compare cloth position before release and after settling, contact loss and measured tension. Include constant velocity and repeated real trials. This is a proposed test. Crobotia has not published the raw cloth forecasts or this comparison in the sources reviewed.

[How to measure a release](forcetwin.md) · [When fitting helps a policy](twinscaler.md)
