# When can a new image keep an old action label?

A recording may contain one good grasp and many possible appearances. If a generated video lifts the object a few frames too soon, the recorded action and the picture now teach different things. ManyWorlds measures the value of checking this alignment.

[ManyWorlds](https://arxiv.org/html/2612.43752v1#S8.T5) · [Dataset](https://huggingface.co/datasets/Suchenl/ManyWorlds-81K) · [Index recount](audit/creation/manyworlds.txt) · [Audit](audit/creation/README.md)

## Count source motions as well as pictures

The two public indexes contain 80,894 accepted variants from 6,413 deduplicated source IDs. The original IDs recover 6,414 records. A source contributes a median of fourteen variants. More variants can expand visual coverage while repeating the same action.

| Selection | Pairs | Sources | Embodiment labels |
|---|---:|---:|---:|
| Published | 80,894 | 6,413 | 25 |
| All four core checks | 63,512 | 5,050 | 25 |
| Strict motion check | 20,990 | 2,111 | 12 |

These are subsets of released data. The strict subset removes entire embodiments. A training comparison needs to track what disappeared along with the suspect frames. The indexes do not label whether each original robot attempt succeeded.

## Does screening help?

The authors compared the same number of variants per source, using 625 variants per selection. Four hundred were shared. On RoboTwin across six equally weighted conditions, success rose from 29.2% for random selection to 38.3% after screening. The stronger conventional image augmentation averaged 32.9% and still led on clean scenes and strong lighting. In the physical study, across the three visual shifts, the reported rates imply 64/180 with random variants and 81/180 after screening. The study drew the random comparison pool once.

[ReShoot](https://arxiv.org/html/2609.19661v1#S5.T3) checks another risk. After adding color edits, the robot picked the new blue object beside a red distractor on 9/21 attempts, up from zero. On the original red task the observed count went from 14/20 to 10/20. The latter difference was inconclusive.

## What a reusable record needs

Where a simulator state exists, [INVAR](invar.md) can render both views from that state. With video alone, preserve the source ID, camera, frame map, edit request, screening evidence and ambiguous contacts. We checked 14,020,620 frame references. All were in range and nondecreasing, yet 48,303 pairs contained repeated indices. An ordered index cannot by itself certify contact timing. A rejected edit and a failed robot action require separate labels.
