# How does RoboRAS turn calibration into domain randomization?

RoboRAS projects calibration errors onto the parameters a simulator can vary. In the authors’ dual-arm pick-and-place test, the projected configuration succeeded in 88 of 100 trials. The configuration that retained the original covariance succeeded in 76. The center, covariance and residual camera error changed together, leaving the effect of correlation alone unresolved.

23 December 2026 · [Paper, section 4.2](https://arxiv.org/html/2612.12589v2#S4.SS2) · [Implementation](https://github.com/Roboparty/RoboRAS/tree/af4e386d1d536855fa72247562b06811b9031a9d) · [Reproduction guide](audit/roboras/README.md) · [中文详解](roboras-zh.md)

## Many observations can share one error

A camera can move every corner in a frame in the same direction. Counting each corner as independent evidence then understates the uncertainty. A [synthetic check](audit/roboras/covariance-results.txt) held the number of readings per axis at 768. Twelve poses with 64 readings each gave a variance estimate of 0.084635 under a shared bias. With 192 poses and four readings each, it fell to 0.006510. The independent model returned 0.001302 in both cases.

The next step is to choose changes to 16 simulator parameters that approximate the effect of calibration uncertainty across the poses used by the task. The projection adjusts the mean as well as the covariance. An extra camera term accounts for part of the remaining error.

## What the sampler reproduced

The [sampler audit](audit/roboras/saep-results.txt) drew 20,000 samples per arm from the published configuration. For a point half a meter along the optical axis, the left camera mount contributed an estimated 0.925 mm of lateral standard deviation. Keeping the marginal variances and dropping the correlations raised that estimate to 1.881 mm. This local calculation covers mount geometry only.

## What transferred to hardware

The authors report the following [Piper results](https://arxiv.org/pdf/2612.12589v2#page=1) with 100 pick-and-place trials per group.

| Configuration | Successes |
| --- | ---: |
| G1 · No calibration perturbation | 74 |
| G2 · Independent observations | 73 |
| G3 · Hand-set uniform ranges | 59 |
| G4 · Direct covariance and camera correction | 76 |
| G5 · Projected distribution and residual camera error | 88 |

G4 already includes correlated errors. A direct test of correlation would hold the means, marginal variances, camera noise, training budget and initial states fixed, then compare the full covariance with its diagonal.

The Atlas rates this paper **A/L3**. The audit checked the numerical routines and the released configuration. It did not collect new hardware measurements, retrain a policy or reproduce the hardware trials. Calibration covered three embodiments. The transfer comparison covered one dual-arm setup.

[More research notes](../../README.md)
