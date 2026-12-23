# Robot Agent Atlas · 阅读清单 · 2026-12-23

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 637 篇论文及报告，245 项关联资料，0 篇论文尚无分级记录。

S 32 · A 136 · B 239 · C 230

本轮 155 条增量中，0 条待判断或复核，其中论文 0 篇。

- S 超出建议预算 12 项。复查同题工作是否仍值得独立阅读。
- A 超出建议预算 76 项。复查同题工作是否仍值得独立阅读。
- B 超出建议预算 89 项。复查同题工作是否仍值得独立阅读。

## 关联复评

评级变化 1 篇，复评维持 106 篇，待处理 0 项。

- **StreamingRUA** · B → A · B 升 A。把此前仅摘录的可达性结果扩展到可执行验收。复核六档时钟与接触开关后，可把正确答复、下发时机和障碍几何分别测试。接物数字两稿共有，只计一次。跨领域时间扫描进一步说明需分析机器人单项。原有实验单独控制下发时刻和接触位置，维持 A。 (2026-12-23 · 触发项 2612.08593 zenodo-25306657 · [Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8](https://arxiv.org/html/2612.37232v1#S1.T1))
- **Act-Observe-Rewrite** · C → C · 仍是用关键帧重写整个控制器的早期对照。新重试实验指出提示和预算也会影响结果，原工作没有隔离这两项。 (2026-12-23 · 触发项 2611.06863 orbit-replays tensororbit · [§§4–5, 6.2–6.3, 8, Tables 2–3](https://arxiv.org/html/2603.04466v1#S6.SS2.SSS0.Px1.p6.1))
- **CaP-X** · B → B · LOGIC 仍提供等预算的几何分支对照。TempoPlan 冻结首次成功，不能替代 CaP-X 对程序奖励的基线。 (2026-12-23 · 触发项 2612.30258 2612.36513 · [§§2.1, 5, Table 4](https://arxiv.org/html/2603.22435v2#S5.T4.6.1.4))
- **ENPIRE** · S → S · COHERE 复核无人复位，ENPIRE 测试研发记录能否迁到新项目。两种经验的验收单位不同。 (2026-12-23 · 触发项 2612.27471 · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **ASPIRE** · S → S · Raiden 让 ASPIRE 生成餐具分类训练轨迹并复测真机学生，扩展了技能库本身的价值。单任务不足以替代原跨任务复用证据。RoboAuto 的单任务搜索对照并未覆盖跨任务积累技能后冻结迁移这一问题。 (2026-12-23 · 触发项 2610.36533 2612.36361 raiden-sim · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **Agentic Real2Sim** · B → B · Swim2Real 用反馈提出参数方向，苹果采摘研究合并辨识分布。这里的 500 条 DROID 刚体回放能检查大范围物体重建的通过与失败，仍缺真机留出，保留 B。 (2026-12-23 · 触发项 2603.20827 2612.03552 · [§§III-A, IV-A–B, V](https://arxiv.org/html/2607.19190v5#S4.SS2.SSS0.Px1.p1.1))
- **HINT** · B → B · TSV 使用固定仿真计划，真机探针也同时改变框架，仍需保留 HINT 的更新频率对照。 (2026-12-23 · 触发项 2612.24688 · [v4 §§III–V, Tables I, V–VI](https://arxiv.org/html/2609.02653v4#S4.T5))
- **Show-Harness** · C → C · RUA-RSI 在自身预算下重跑该框架，短步工具常耗尽步数。接口粒度的早期对照仍可读，跨框架排名受预算影响。 (2026-12-23 · 触发项 rua-rsi · [§3.2, §5.3.1, §6](https://arxiv.org/html/2609.10522v1#S3.SS2.p1.1))
- **123 Rounds** · S → S · RUA-RSI 能传递可编译的技能，仍未要求旧任务全部回归。123 轮里局部通过却无法完成全程的反例依然关键。 (2026-12-23 · 触发项 rua-rsi rua-rsi-code · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **RLE-Bench** · S → S · 配对门槛可筛选候选，但不能替代受限开发预算和隐藏测试。 (2026-12-23 · 触发项 roboagentlab-platform · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **NavHarness** · C → C · Etak 更正基线差距，未增加对局部目标调节的单独检验。保留导航子目标的早期参照。 (2026-12-23 · 触发项 2612.30218 · [§§3.2–3.5, 4.4–4.5, Table 3](https://arxiv.org/html/2609.39915v1#S4.SS5.p2.1))
- **PyRUA-Lean** · B → B · 结束后禁止追加工具提高了记录可信度，原论文的成功率没有重跑。 (2026-12-23 · 触发项 github-dagroup-pku-pyrua-lean rua-scope-eval · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **RPG** · B → B · v2 相关实验正文未变。RUA-RSI 从首帧自建世界，RPG 的特权诊断和旧任务回归仍提供不同权限下的对照。 (2026-12-23 · 触发项 2610.02204 rua-rsi · [§§III-B–D, IV-E, Table V, Appendix A](https://arxiv.org/html/2610.02204v2#S4.SS5.p4.1))
- **OpenRUA** · A → A · LongRua-Mech 的外部终止会截断完成声明。OpenRUA 保留原生接口与结束权限的独立对照。 (2026-12-23 · 触发项 2612.36158 longrua-code · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **Video2World** · A → A · 轨迹展示和逐例一致率都无法替代交换场景与动作的实验。该实验仍能发现相互抵消的错误。 (2026-12-23 · 触发项 2612.26425 orbit-trajectories · [§§3.3, 10.1, Tables A13, A15, §13](https://arxiv.org/html/2610.04432v3#S10.T15.4.3))
- **Agentic RSR** · C → C · 10 项仿真已完成任务有 8 项真机成功，分母不同于 X2Real 的跨任务相关，也未拆出本体标定的贡献。作为迁移口径对照，保留 C。 (2026-12-23 · 触发项 2603.20827 2609.27449 2612.12589 · [§§3.1–3.3, 4.4, Table 4](https://arxiv.org/html/2610.10479v2#S4.SS4.p4.1))
- **RAX** · A → A · CORES 只允许 RAX 在合成本体上探索。末端动作接口限制了全臂关抽屉，不能据此改判有现场探索权限的程序复用。 (2026-12-23 · 触发项 2611.33158 2612.31577 omniact-bench-data · [§§3.3–3.5, 5.3.1, Table 7](https://arxiv.org/html/2610.22496v1#S5.SS3.SSS1.p1.1))
- **FlashRT-PAI** · A → A · EngineTailor 的同场请求和 PipeKV 的流水线测量仍未覆盖中途切回旧上下文的代价，保留原级。 (2026-12-23 · 触发项 2611.37129 2612.37657 engine-orin · [§§4.1–4.5, Tables 4, 6–7, App. A.2, Tables 10–12](https://arxiv.org/html/2610.24349v2#S4.T6))
- **LIBERO-Dynamic** · A → A · 三项传送带研究分别测新增件、动作块和速度分布。LIBERO-Dynamic 仍提供 40 个任务上的推理频率与队列断供对照，固定延迟对抖动的限制不变，维持 A。VSAP 用真值投影、零延迟，固定控制器的扰动消融可用。与异步策略比较时仍需基准里的校准时钟。拦球任务的频率反转和桌上足球的单方延迟支持继续分开测断供和过期。TSV 的历史消融说明移动目标下的状态信息重要，原基准仍能独立控制队列。 (2026-12-23 · 触发项 2608.14379 2610.16782 2611.30637 2612.15836 2612.24688 2612.25945 2612.36946 · [§§3, 4.2, 5, Fig. 4, App. A](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1))
- **CUE** · B → B · ASBI 选信息量大的真实实验，FrankaTwin 留出未见波形。CUE 依据拟合最差区域主动选下一杆，并用隐藏球位测误差，保留 B 作为不同采样准则。 (2026-12-23 · 触发项 2510.15331 frankatwin-sysid · [§2, Fig. 1](https://arxiv.org/html/2611.02691v1#S2.SS0.SSS0.Px1.p1.1))
- **VLALagBench** · A → A · 延长动作块能减少空等，也可能推迟使用新观测。移动盘任务在 20 Hz 下直接区分观察过期和更新频率，补充了新工单的超时与速度测试，维持 A。实测负载和策略排名补充了时序证据，固定速度和延迟的移动盘子仍能隔离策略滞后。 (2026-12-23 · 触发项 2608.14379 2611.30637 2611.32233 2612.08038 2612.25945 asyncrobosim lagen-calibration · [§§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1))
- **PyRUA-DataFarm** · A → A · INVAR 和 RoboRender 把已有轨迹变成不同训练信号。原工作逐项记录标定、渲染和复核成本，仍可判断新增外观是否划算。 (2026-12-23 · 触发项 2606.27375 2606.30645 2610.09254 2612.23888 abc-replay abc-sim-224 · [§§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1))
- **VLA inference bottlenecks** · B → B · 同一台 Orin 上局部优化拖慢完整请求，进一步说明跨设备时仍需独立计时。 (2026-12-23 · 触发项 2611.37129 engine-orin · [§§3.1, 5.2–5.3, 6, Apps. C, G–H](https://arxiv.org/html/2611.06710v1#S5.SS3.p1.1))
- **RSIJudge** · S → S · 装配连接数、几何公差和工单最终件数说明判据影响结论。RSIJudge 在同批轨迹上重判，读过判据的优势会消失，仍能直接检验开发时暴露判据的偏差，维持 S。LongRua-Mech 补充了声明能否被观测的问题，RSIJudge 仍独立测量更换验收规则能否改变改进结论。 (2026-12-23 · 触发项 2611.41336 2612.36158 deploybench deploybench-code · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **Embodied First Exam** · S → S · CoMeBench 揭示平均分可掩盖历史依赖，未控制重试和真值读取权限，原权限消融仍不可替代。按配对结果验收仍需未参与修改的正式考试。 (2026-12-23 · 触发项 2612.36576 roboagentlab-platform · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **H2E** · B → B · v5 的 3,189 例消融改善了证据覆盖。仅保留末节点结束标签一轮更好、两轮略差，仍缺重复训练与跨域证据来解读差值。 (2026-12-23 · 触发项 2611.16246 · [v5 §§4.1–4.6, Tables 4–8, §5](https://arxiv.org/html/2611.16246v5#S4.T8))
- **ACE-CaP-0** · A → A · 按需调用仿真与全程在学习式环境开发回答不同问题。充电器的对照有独立价值，但每组只开发一次。 (2026-12-23 · 触发项 2610.36533 2611.06863 orbit-replays tensororbit · [§§2.2, 3.3, Fig. 4](https://arxiv.org/pdf/2611.16872v1#page=5))
- **Grid · Agentic Robotics** · A → A · RoboAide 改变家庭请求和开局，强化分开判定任务完成与用户意图的理由。框架依然是分类依据，缺直接跨工位验证。 (2026-12-23 · 触发项 roboaide · [§2 Fig. 5, §§3.3, 4.3](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1))
- **PEAR** · S → S · FlashRobo 与 Robota-PD 都以 PEAR 为起点。目录复算还分出了未执行动作和中断前缀，原推理策略训练基线仍重要。Robota-PD 的第一阶段复现投入更少，不能用它重写 PEAR 原始迁移结果。 (2026-12-23 · 触发项 2612.36461 flashrobo-code oar-pear-libero robota-pd robota-pd-replay · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **ForceHarness** · B → B · ForceDuplex 新增命令撤销与卡阻恢复对照，原冻结模型接入力反馈的方法仍是较窄的接口参照。 (2026-12-23 · 触发项 2612.36391 · [§§3.2–3.3, 5.1, Table 3](https://arxiv.org/html/2611.21099v1#S5.SS1.SSS0.Px2.p1.1))
- **Real2Worlds2Real** · A → A · 固定示范量改变场景多样性，仍能补充 PneuTac 固定增强量改变数据来源的对照。 (2026-12-23 · 触发项 2609.38418 · [§§3.1–3.3, 4.2, Fig. 4](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1))
- **X-Harness** · S → S · VSAP 交付固定阶段与伺服器，TempoPlan 冻结首次成功。X-Harness 仍独立改变部署时的模型调用与补救权限。TensorOrbit 没有逐次列出部署时调用，原有调用时机和干预频率的对照仍不可缺。 (2026-12-23 · 触发项 2612.36513 2612.36946 tensororbit · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · A → A · 工单监测器对掉出纸箱的物品撤销计分，RoboBuilder 另测连接后公差。PCW 在六项任务中注入故障，检查 Agent 自己能否发现并重做失效步骤，仍是不同的恢复实验，维持 A。 (2026-12-23 · 触发项 2611.41336 deploybench deploybench-code · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **Tactile oversight** · C → C · TouchICL 直接比较中断和跨轮退步，原作仍是触觉程序接口的背景对照。 (2026-12-23 · 触发项 2612.37035 · [§§3.2–3.3, 4.1–4.4, Fig. 4, Table 3](https://arxiv.org/html/2611.38632v1#S4.SS2.SSS0.Px1.p1.1))
- **RoboAgentLab** · A → A · 工单监测器能复算计分，专家训练集仍缺可直接关联的回合验收结果。RoboAgentLab 还连接状态试演与研发版本验收，两库同样提示执行轨迹需要出处，维持 A。RoboRAS 的示例能分别核验分布与写入。RoboAgentLab 还覆盖从试演到候选版本验收，补充了下一步如何比较不同随机化配置的实验方法。HiPhys-RSI 的隐藏集退步提示要记录版本差异。RoboAgentLab 仍提供按用例追溯技能退化的实现证据。新增可选单侧检验和配对计数，有助于筛选技能，但尚未证明独立测试收益提升。 (2026-12-23 · 触发项 2612.35965 deploybench-code deploybench-expert-v1 roboagentlab-platform roboras-saep · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Code2RSI** · B → B · ASBI 按信息增益选倾倒条件，Code2RSI 消融重建技能中的重力、穿透和形状检查。对照的是重建质量，缺少分布覆盖或部署收益，维持 B。 (2026-12-23 · 触发项 2510.15331 · [§§3.2–3.3, 4.3, Tables 2–3](https://arxiv.org/html/2611.40749v1#S4.SS3.p4.1))
- **RA-RT** · B → B · 新工作规定停机窗口或动作块长度，RA-RT 在已有执行保护下比较串行与并行调度。200 秒内的任务完成率与每小时合格件数不可换算，保留 B。 (2026-12-23 · 触发项 2611.32233 2612.25945 deploybench · [§§3.1, 4.1–4.4, Table 2](https://arxiv.org/html/2611.40946v1#S4.T2.23.1))
- **Harness²** · S → S · AgenDexGrasp 迭代几何程序，未重新验证自主训练、视觉蒸馏与逐段替换的整条路径。STRING 复用物理关系，BoTBench 修改控制程序，两者均未复现逐阶段替换教师和学生的检验。 (2026-12-23 · 触发项 2611.39251 2612.37328 2612.37604 · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **RoboSimReady** · S → S · Genie Sim 校验接触和分数，RoboRAS 核对本体。RoboSimReady 用正常与损坏资产检验判据，能区分加载、导航和实际操作，仍是独立的资产验收证据，维持 S。USDCraft 会更新验收器，SimNet++ 衡量静置，原作的成对破损资产对照仍适合检查误判。TwinTrial 检验结果是否与真机一致，资产损坏对照仍是定位判分器漏检的独立手段。 (2026-12-23 · 触发项 2610.11322 2611.15020 2612.03411 2612.13621 2612.26425 2612.34577 roboras-saep usdcraft-daily usdcraft-physics · [§§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1))
- **TouchMem** · B → B · TouchICL 在仿真里有逐版退步明细，TouchMem 仍提供窄任务上的真机技能修订。 (2026-12-23 · 触发项 2611.39251 2612.37035 touchicl-pairs · [§3.3, Appendix A.1, Table S2, Appendix B.4](https://arxiv.org/html/2612.01109v1#A2.SS2.p1.1))
- **Online distillation** · B → B · 新增日志只是部分批次，LoopEngine 用回合结果分配奖励，原作对学生前缀的教师监督仍独立。 (2026-12-23 · 触发项 2612.06147 loop-rua · [§3, Table 2](https://arxiv.org/html/2612.03077v1#S4.SS2.SSS0.Px1.p1.1))
- **DexScale** · A → A · 新抓取程序扩展构型覆盖，未对常驻训练器在线改奖励的等待时间给出对照。 (2026-12-23 · 触发项 2612.37328 · [§§III-D, V-A, Fig. 2](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1))
- **PAT** · A → A · H2E 扩大导航消融。PAT 单独固定调度器、利用执行器实际达成的子目标，仍能区分两类监督来源。 (2026-12-23 · 触发项 2611.16246 · [§§3.2, 4.3, Fig. 3](https://arxiv.org/html/2612.04896v1#S4.SS3.SSS0.Px1.p1.1))
- **RoboIntervene** · A → A · Duplex C2 提供未介入的尝试分母。原数据记录同状态介入、交还与失败分支，这些反事实仍缺不可。 (2026-12-23 · 触发项 2612.24820 duplex-c2 duplex-c2-attempts · [§§3–5, Figs. 4–5](https://arxiv.org/html/2612.05133v1#S5.p8.1))
- **Fast-RUA** · A → A · OAR 收录的是已选轨迹，不能替代五项真机配对。FlashRobo 与 Robota-PD 的长度对照也没有重复该硬件实验。桌面加速显示工具调用变快后完成率可能持平。Fast-RUA 仍提供训练后在相同真机接口的比较。RUA-Scope 为按结果筛选的评测片段，不能用它重估在线通过率。 (2026-12-23 · 触发项 2609.40284 2612.36461 2612.36607 flashcua flashcua-live oar-fast-rua robota-pd rua-scope-eval · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · 新证据涵盖扩大任务池、变换奖励与修复示范。仍需原工作通过学生失败定位生成器缺口的闭环。固定轨迹后改变外观可改善下游结果，但对齐也受混合比例影响。原研究仍单独测量由学生失败驱动的数据修订。 (2026-12-23 · 触发项 2603.16861 2604.13645 2610.09254 2612.23888 2612.35592 2612.36350 2612.36489 · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Genie** · C → C · COHERE 的无人复位并不改变 Genie 连续检测的证据范围，保留为多机长期执行背景。 (2026-12-23 · 触发项 2612.27471 · [§§3.3, 4.5, 5, Appendix F, Table F1](https://arxiv.org/html/2612.06958v1#A6.p3.1))
- **Cléo** · S → S · BoTBench 的真机修改保持策略固定，Cléo 的自主训练与部署仍是另一种开发结果。 (2026-12-23 · 触发项 2612.37604 · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **DexRUA-Zero** · C → C · EmbodiX 对照规格错误，SynREACH 判断接触区域。二者均未补上原研究的人形真机迁移，保留为基础技能组合背景。 (2026-12-23 · 触发项 2612.07456 2612.24500 · [§§IV-A–C, VI-D–E, Tables I–II](https://arxiv.org/html/2612.10606v2#S6.SS4.p2.1))
- **PreFlight** · A → A · Smoke Before Fire 仍是报警分支，不能排除未报警情形下冻结策略自身波动。保留 PreFlight 的配对噪声对照。 (2026-12-23 · 触发项 2612.24820 · [§§3, 4.4–4.5](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1))
- **Robota-RSI** · S → S · RUA-RSI 传递通用步骤，HiPhys-RSI 组合程序和策略。原工作仍区分单次修改带来的修复与旧技能损失。可选统计门槛能补充技能更新验收，尚无同一测试集上的替代实验证据。 (2026-12-23 · 触发项 2612.35965 roboagentlab-platform rua-rsi rua-rsi-code · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **CoEvoDAgger** · A → A · LoopEngine 按同布局结果学习，前作仍直接比较同一失败前缀上的纠正。 (2026-12-23 · 触发项 2612.06147 · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **FlashRUA** · B → B · NightWatch 只处理下发前的失效。FlashRUA 还拆分动作与停止决策，仍需真机队列验证。 (2026-12-23 · 触发项 2611.28947 nightwatch-void · [§§3, 5, Table 3](https://arxiv.org/html/2612.13580v4#S3.p1.1))
- **VLA-HIL** · A → A · LAGEN 的采样预测误差无法取代真实板卡调频后的闭环表现，两者保留独立价值。 (2026-12-23 · 触发项 2612.08038 lagen-calibration lagen-profile · [§§IV-A–B, V-A–B, Table I, Fig. 5](https://arxiv.org/html/2612.13613v2#S5.F5))
- **CaP-Safe** · A → A · 工厂报告和专家数据区分尝试、重试和产出。CaP-Safe 另有等量 200 条达标装箱示范改变一条规则的训练对照，能看到学生继承操作缺陷，维持 A。 (2026-12-23 · 触发项 2610.16782 deploybench-expert-v1 novares-packing · [§§3.3, 5.2, App. C.2, Fig. 8, Table 9](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1))
- **SpecRUA** · B → B · Premover 可以在话音未落时开始实际动作。SpecRUA 只预执行只读工具，仍缺同口径物理实测。 (2026-12-23 · 触发项 2605.12160 · [§§2.2, 4.1–4.2, 5](https://arxiv.org/html/2612.14929v1#S4.SS2.p2.1))
- **RoboLive** · C → C · SWEEP-Bench 扫带速，LIBERO-Industry 分开初始与新增工件。RoboLive 的高频跟踪消融定位感知问题，尚未给出持续工单的净产量，仍作 C 级专项记录。 (2026-12-23 · 触发项 2610.16782 2611.30637 · [§4.4, Tables 4–5](https://arxiv.org/html/2612.15093v1#S4.SS4.p1.1))
- **Emelia** · A → A · VLK 将光照与相机分开验证，测的是仿真行走。Emelia 对动作过程筛选是否改善跨引擎迁移仍有独立证据。同布局成败学习和分阶段掌握示范回答不同问题，保留过程筛查的跨引擎证据。 (2026-12-23 · 触发项 2606.30645 2612.06147 · [§§III-A, IV-A–D, Tables I–II, Fig. 5](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1))
- **PhAIL** · A → A · 早期 PhAIL 比较达成时间和人工基线。这里用 9,960 次运行的重采样研究如何分配真机测试时间。工业个案的少量种子或连续来料都没有替代调度对照，维持 A。 (2026-12-23 · 触发项 2605.29710 novares-packing robodeploy-0 · [§§2.2–2.3, 3.1, 3.4, Fig. 3a](https://arxiv.org/html/2612.16633v1#S3.F3))
- **PyRUA-Coder 1.0** · S → S · 新增权重清单没有同任务测试。PyRUA-Coder 的程序动作训练与硬件证据不变。 (2026-12-23 · 触发项 world-rua-4b · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **Recovery practice** · A → A · RoboBuilder 在相同装配上重算连接与公差。这里固定初始程序，三轮恢复练习后复测六项各 50 个未见初态，仍能检验恢复开发是否改善后续任务，维持 A。 (2026-12-23 · 触发项 2611.41336 · [§§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1))
- **Observation timing** · A → A · StreamingRUA 测消息和运动相对时刻。原工作穷举剩余动作，仍可验证第一次动作是否已使成功不可达。多目标分支和移动坐标更新扩大了适用范围，原作仍能穷举动作菜单并定位首次失去可达性的步骤。 (2026-12-23 · 触发项 2605.12160 2611.31522 2612.32650 zenodo-25306657 · [§§2–3, Figs. 2–3, §7](https://arxiv.org/html/2612.18240v2#S3.p1.1))
- **Lento 1.0** · B → B · FlashCUA 的屏幕动作计时不含机械臂运动。保留十次真机扰动中提速却未多完成任务的对照。 (2026-12-23 · 触发项 flashcua · [§5.1, Table 6](https://arxiv.org/html/2612.18627v2#S5.SS1.SSS1.p3.1))
- **Self-demonstration** · B → B · 新版本改变抬升量取样区间，未给原示范重标与下游重测。保留原级别，等待筛选翻转数。 (2026-12-23 · 触发项 self-shot-window · [§§3.2–3.5, 4.3, 4.5–4.6, Tables 6–7](https://arxiv.org/html/2612.20074v1#S4.T6.9.2))
- **WorldEdit** · B → B · 世界模型筛权重补丁、虚拟轨迹训练与程序改写优化对象不同，四足结果仍适合作为专项参考。 (2026-12-23 · 触发项 2612.32619 2612.34257 · [§§3.5–3.9, 4.2, 8, Tables 1, 3](https://arxiv.org/html/2612.21440v1#S3.F2))
- **Memory evaluation** · B → B · CoMeBench 给出真机历史选择分解，原工作固定注入预算比较记忆结构。各自只覆盖其中一面。 (2026-12-23 · 触发项 2612.36576 · [§§III-C, V-A, VI-A, Table I](https://arxiv.org/html/2612.21549v1#S6.T1.4.2))
- **InSpatio-R2S2R** · B → B · RoboRAS 与苹果采摘研究给出随机化范围的来源，RF-DROPO 用动作回放辨识。这里仍有六物体上仿真示范与真机遥操作的直接学生策略对照，范围窄，维持 B。 (2026-12-23 · 触发项 2609.20477 2612.03552 2612.12589 2612.34831 · [§§3.3–3.4, 4.5, 5.1, Table 4](https://arxiv.org/html/2612.21930v1#S4.T4.7.3))
- **Control design** · C → C · VSAP 新增快速闭环的实现，不能补足原参数搜索对训练预算敏感的限制。CORES 从目标响应推导增益，没有匹配原研究中两种搜索器能看到的反馈与可改变量。控制器调参仍作为背景。 (2026-12-23 · 触发项 2612.31577 2612.36946 · [§§4.1–4.2, 5.1.1, Table 3, §6](https://arxiv.org/html/2612.22550v1#S5.SS1.SSS1.p2.1))
- **Bayesian-RUA** · B → B · 执行时利用失败后验调整重试与训练前标定本体是两个问题。36 对噪声测试仍是专项证据，不能校准跨回合硬件分布，维持 B。 (2026-12-23 · 触发项 2612.12589 roboras-saep · [§3, §4.4, Table 3](https://arxiv.org/html/2612.22791v1#S4.T3.10.1.3))
- **PRIORA** · C → C · 新增控制流程用 GPT 生成运动，不能据此提高原学习先验的证据等级。 (2026-12-23 · 触发项 priora-execution · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **Mobile transfer** · C → C · 跨场景方位估计出现排序反转，仍可提醒感知迁移的边界。相机标定已给定，不能据此判断本体分布或跨任务真机相关，保留 C。 (2026-12-23 · 触发项 2609.27449 2611.28274 · [§§5.1–5.3, Table 1](https://arxiv.org/html/2612.24470v1#S5.T1.2.3))
- **Smoke Before Fire** · S → S · v3 关键表格与正文无数值变化。Duplex C2 的无介入汇总不能重建同一报警点下继续与接管两条轨迹。补回执行器状态会改变个别分支结果。首次报警时接管与不接管的配对仍直接估计挽回和损失。TouchICL 给出了中断的总差异，原作保留逐例接管和不接管的双向转移。 (2026-12-23 · 触发项 2612.24820 2612.32650 2612.37035 duplex-c2-attempts touchicl-pairs · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RehearseBot** · A → A · MXI 新布局重建中止揭示预演代价，原工作的真实场景试验仍有独立价值。学习式世界的异常扣分不能替代在具体动作前核对任务约束，原有过程违规测试仍有价值。 (2026-12-23 · 触发项 2612.04911 2612.32619 slotworld-referee tensororbit · [§§3.3–3.4, 4.1, 4.5, Tables 2–3](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1))
- **RoboRSIBench** · A → A · RUA-Arena 新编号保持原练习对照。RoboRSIBench 仍单独隔离前置任务迁移。新增接口让练习和冻结更易复查，没有补上新的跨任务对照。 (2026-12-23 · 触发项 arena-adapter rua-arena · [§4.2, §§5.2, 5.5, Table 10](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1))
- **RUABench** · S → S · DeployBench 在推理时暂停物理，RoboClock 在仿真里补走等待，RoboDeploy-0 又比较两种仿真与真机。RUABench 仍有统一 RPent 框架下 73 个配置各 15 个布局的配对对照，保留 S。StreamingRUA 在方向全对时只改时钟就翻转完成结果。TSAF 暂停教师仍可生成数据，部署能力需另测。通用变速评测混合不同领域。RUABench 继续提供机器人专用的相同布局与时钟对照。RobotArena 360 额外测量观测年龄，仍缺同任务、多智能体的动态时钟对照。 (2026-12-23 · 触发项 2609.40284 2610.22155 2611.05155 2611.32233 2612.08593 2612.15479 2612.15836 2612.32909 asyncrobosim cua-speedrun-board deploybench liveworld-counts realtime-15 robodeploy-0 zenodo-25306657 · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **3DSceneBench** · A → A · 扫描误差和物理稳定性可以反向变化，需要保留对同一场景多维验收。 (2026-12-23 · 触发项 2612.13621 2612.34577 · [§§3.3, 4.3, 5.2, Fig. 5](https://arxiv.org/html/2612.25847v1#S5.SS2.p1.1))
- **Narcissus** · A → A · RoboRAS 解释标定不确定性如何进入训练，FrankaTwin 检查同指令误差。Narcissus 的 35 块仿真摆放成功却真机 0/3，仍能揭示实际接触和硬件偏差对整项部署的影响，保留 A。自建预演与 RPG 的特权诊断尚未复现接触校准的硬件对照。保留仿真全成却上机失效的案例。质心在线修正和材质编译没有替代从真实交互拟合场景的证据。TensorOrbit 缩短建场过程，仍缺逐次版本对照。Narcissus 对接触进行标定并冻结测试新布局，保留其独立价值。 (2026-12-23 · 触发项 2602.18707 2603.20827 2609.20477 2609.38418 2610.02204 2610.15294 2611.28274 2612.03411 2612.03552 2612.12589 2612.14455 2612.26425 2612.37187 frankatwin-sysid ibr-pushing rua-rsi tensororbit · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **Fast monitoring** · B → B · 新版报警干预表没有改变快慢监控器的检测与执行分工。保留监控成本参照。 (2026-12-23 · 触发项 2612.24820 · [§§4.5, 5.4, 6, Table 6](https://arxiv.org/html/2612.26338v1#S5.SS4.p2.1))
- **StreamRUA** · A → A · ForceDuplex 加入接触控制与撤销，原研究仍单独比较推理开销相当时的局部监督。桌面中的提交时间和语音静默无法代替改令后的首次纠正运动。保留执行时刻对照。Talk2Switch 多测了改令后的状态约束，首个纠正运动的时间仍需单独保留。 (2026-12-23 · 触发项 2611.05155 2611.31522 2612.32416 2612.36391 2612.37610 flashcua · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **COHERE** · A → A · v2 执行正文与 v1 一致，五工位 311 回合的复位证据仍有效，未增加独立成功判定。 (2026-12-23 · 触发项 2612.27471 · [§§III-C–E, IV-A–B, V, Fig. 2](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1))
- **Spatial memory** · C → C · HomeBody 同时改变导航接口，不能单独识别原工作中几何记忆图的贡献。 (2026-12-23 · 触发项 2612.36163 · [§§3.2–3.4, 4.3, Tables 3–4](https://arxiv.org/html/2612.28129v1#S4.SS3.SSS1.p1.1))
- **Act, Observe, Evolve** · A → A · RF-DROPO 从回放估计物理参数分布，NFC 联合估计残差。这里另有变形物模型与策略同步更新后四项真实任务的独立复测，维持 A。 (2026-12-23 · 触发项 2611.15020 2611.28274 2612.34831 · [§§3.1–3.3, 4.2–4.3, Fig. 5, Table 5](https://arxiv.org/html/2612.28265v1#S4.SS3.p1.1))
- **GrimoDex** · B → B · 跨手泛化的代码学习与原来的触觉调试权限不同，仍需统一探索条件才能比较。新实验区分形态图、有效本体及已知机器人上的接触。原工作仍提供触觉探索后冻结程序的独立证据。 (2026-12-23 · 触发项 2612.07456 2612.24500 2612.31577 2612.37328 omniact-policy synreach-contact · [§§3.1–3.3, 4.1–4.4, 5, Table 1](https://arxiv.org/html/2612.28344v1#S4.SS4.p1.1))
- **HERON-WorldRUA** · B → B · MXI 的几何基线在受控组打平，仍需低成本几何筛选并计入状态估计失败。 (2026-12-23 · 触发项 2612.04911 · [§§4.1, 5.3, Table 3](https://arxiv.org/html/2612.29099v1#S5.SS1.p1.1))
- **Metamorphysics** · A → A · 局部冲击与物理场误差均未覆盖遮挡下主动选择下一观测和对齐真实物体的实验。 (2026-12-23 · 触发项 2602.18707 axiom-scores tensoraxiom · [§§VII-A, VIII, hypotheses H1–H2](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1))
- **InterHarness** · A → A · BoTBench 用真机日志改程序，尚未在同一批留出条件下隔离视觉批评的贡献。 (2026-12-23 · 触发项 2612.37604 · [§§3.1–3.4, 4.1–4.5, 5, Tables 2, 4, Fig. 6](https://arxiv.org/html/2612.29980v1#S4.T4))
- **DexSkydive** · A → A · SkyRUA 的驱动更新没有替代慢界面直接操作和快控制器接力之间的实测差异。浏览器分拣的综合得分补充了交互场景，直接写关节曲线和调用本地控制器的消融仍独立。 (2026-12-23 · 触发项 2612.35593 github-hexafuture-skyrua miniskydive-robot · [§§3.3–3.4, 4.1–4.3, Tables 1, 2, 6](https://arxiv.org/html/2612.30130v1#S4.T1))
- **Etak** · B → B · v2 改了三类指令的领先幅度并明确 450 项消融。执行器差异仍在，地图和记忆的独立在线更新收益待测。 (2026-12-23 · 触发项 2612.30218 2612.36163 · [v2 §§7.1, 7.3, 7.5–7.8, Table 1 and Fig. 9](https://arxiv.org/html/2612.30218v2#S7.SS7.p1.1))
- **LOGIC** · A → A · v2 改题名，九项操作及等预算分支对照不变。仍能隔离几何分支与单纯重复采样。 (2026-12-23 · 触发项 2612.30258 · [§§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6](https://arxiv.org/html/2612.30258v2#S5.T3))
- **Near-miss judges** · A → A · RobotArena 360 的偏好一致率不等于对近似成功的识别率，保留误判专项测试。 (2026-12-23 · 触发项 2609.03276 2612.15479 robotarena360-spec · [§§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J](https://arxiv.org/html/2612.30279v1#S5.T2.fig1))
- **RDUA** · A → A · 实现入口补齐了联合设计空间，未新增固定本体与可改形态的真实硬件对照。CORES 与 OmniAct 训练共用策略，EmbodiX 预训练结构。RDUA 仍检验 Agent 能否在限额内共同选择硬件和控制程序。 (2026-12-23 · 触发项 2611.33158 2612.07456 2612.24500 2612.31577 cores-distribution embodiverse-110k omniact-generator rdua-code · [§§3.2–3.3, 4.1–4.3, 5, Tables 2–5](https://arxiv.org/html/2612.30328v1#S4.T2))
- **ExecWorld** · A → A · 预测精度和可用性可能排序相反，任务探针能直接揭示物理检查未发现的缺陷。 (2026-12-23 · 触发项 2612.34257 tensoraxiom · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **AuroRUA** · A → A · 公开执行器区分超时和轮次耗尽，尚无独立重训证据来重新判断反思数据的贡献。 (2026-12-23 · 触发项 auro-rua-code · [§§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3](https://arxiv.org/html/2612.31345v1#S3.T3))
- **TSAF** · S → S · DeployBench 示范混有失败恢复且控制频率不同，未提供训练后表现。TSAF 在三项动态真机任务上另测学生，仍是暂停教师采集能否支持实时执行的直接证据，维持 S。v2 未改变动态操作表。VSAP 在真值特征下验证反馈控制，TSAF 单独验证暂停教师向实时学生的迁移。常规基准显示暂停使评测偏乐观，TSAF 用暂停生成示范后另测实时学生，这一用途仍成立。 (2026-12-23 · 触发项 2610.22155 2612.32909 2612.36946 deploybench-expert-v1 · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **EndoNav-RSI** · B → B · 体模实验的运动完成不等于成像达标，报警检测也不能直接归功于接管策略。保留触发来源的归因参照。 (2026-12-23 · 触发项 2612.24820 2612.37225 · [§§III-D, IV, Tables I–III](https://arxiv.org/html/2612.33033v1#S4.T1))
- **Demo2Eval** · S → S · RoboDeploy-0 的 40 格中异步时钟只改善 4 格。Demo2Eval 的十格各有 30 次真机和 100 次仿真，能查到四格误差反而增大。两者的样本分母与控制对象不同，保留 S。Genie Sim 增加同任务校准前后对照，X2Real 测单策略跨任务相关。两者都没有取代 Demo2Eval 在两种策略、五个任务上的仿真时钟实验。Raiden 的九项任务支持有限的跨系统排序。单工位与人工调参仍需原有留出验证，教师时钟也要分开。ABC 的跨检查点相关性不能排除 INVAR 单项任务中仿真同分、真机分开的现象。保留对时钟、初态和策略排序的逐项校验。AsyncRoboSim 检验策略排序，Demo2Eval 还检验真实场景重建后哪些失败能复现。跨域分别训练或视频偏好一致率均不能替代同一策略下的仿真真机失败复现。 (2026-12-23 · 触发项 2511.04665 2606.27375 2607.01410 2609.03276 2609.27449 2610.11322 2611.15020 2612.15479 2612.23888 2612.32909 2612.36361 abc-sim-224 asyncrobosim frankatwin-sysid raiden-sim robodeploy-0 robotarena360-spec · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v1#S4.T4))
- **PRIME** · S → S · 公开运行配置可核对版本。世界模型扩量增加总预算，未替代可编程世界中独立任务与奖励生成的证据。 (2026-12-23 · 触发项 2612.35592 prime-runtime · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **VLM reward judges** · B → B · 排序不变时训练效用也会变化。原工作仍专门揭示策略变化后评判器的漏检。 (2026-12-23 · 触发项 2612.36350 · [§§3, 5–7, Figs. 4, 24](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1))
- **CoSiT** · A → A · 把试做记录交给冻结策略所节省的真机动作与世界模型的排名相关性是两种独立指标。 (2026-12-23 · 触发项 2610.15294 · [§§4.3, 5.3, Table 2, App. F](https://arxiv.org/html/2612.34071v1#S5.T2))
- **TreeHarness** · A → A · MXI 受状态估计失败影响，原作仍独立验证恢复状态后多分支比较的作用。RoboAuto 允许写诊断脚本，仍需读档和仿真真值的独立对照来估计额外权限的收益。 (2026-12-23 · 触发项 2610.36533 2612.04911 · [§§3–4, Tables 1–3, App. A](https://arxiv.org/html/2612.34417v1#S4.T1))
- **LiveRUA** · A → A · ForceDuplex 的零指令时间与实际停止是不同读数。保留 LiveRUA 的动作中断分段测量。SocialVLA 只测一名新参与者，桌面停止只看界面。LiveRUA 仍把真机中断和仿真改目标完成分开测。Talk2Switch 测改令后的完整约束，TSV 仿真固定计划。原有物理中断和模拟重规划对照仍成立。 (2026-12-23 · 触发项 2610.02360 2611.28947 2612.24688 2612.32416 2612.35593 2612.36391 2612.37610 duplex-stop flashcua flashcua-live talk2switch-results · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **LabAtlas** · B → B · TempoPlan 冻结程序、体模实验分开评图像，两者都未替代 LabAtlas 的任务读数验收。 (2026-12-23 · 触发项 2612.36513 2612.37225 tempoplan-code · [§§2–3, 5, Table 1, Figs. 6–7](https://arxiv.org/html/2612.35038v1#S3.F7))
- **Datum** · A → A · 数据卡明确了重复决策数。示范数量的口径变清楚了，未改变按技能留出的训练证据。MolmoB0T 固定采样量改变场景和类别，不能替代按技能删示范后的学习对照。 (2026-12-23 · 触发项 2603.16861 datum-libero · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **AsyncRUA** · A → A · StreamingRUA 给出动作不可逆的边界。AsyncRUA 保留固定策略、配对起点下异步预测的收益与损失。ARP 在同一调度器下改变规划时延。AsyncRUA 的配对起点仍用于检查提前行动带来的代价。 (2026-12-23 · 触发项 2611.05155 zenodo-25306657 · [§§3–5, Tables 1–4, App. D Tables 6–7](https://arxiv.org/html/2612.35234v1#A4.T6))
- **RoboNemesis** · S → S · RUA-Arena 控制练习和考试权限。RoboNemesis 仍检验已知可解初态上的隐蔽失败。 (2026-12-23 · 触发项 rua-arena · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **RUA-Arena** · S → S · 新工作采用不同建模和执行预算。原平台的零练习、限次练习与冻结程序对照仍最适合识别练习贡献。arXiv 表 D.1 复核了 36 个留出条件的练习收益和重试影响。与项目版是同一证据，维持 S。适配器新增冻结清单。TouchICL 多轮复用同一留出集，进一步说明正式考试需单独保留。 (2026-12-23 · 触发项 2610.02204 2612.37035 arena-adapter rua-arena rua-rsi · [§§3–5, Table D.1 and paired practice exports](https://arxiv.org/html/2612.37516v1#A4.T1))
- **Peak / Dusk** · A → A · 修复成功示范可提高学习结果，却不能消除搜索放大稀疏检查盲点的风险。 (2026-12-23 · 触发项 2612.36489 · [Fig. 3A–D, Appendix D.A, p. 25](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25))

### 本轮关联范围

- **DeployBench (Factory)** (deploybench) · 复评 2611.08318, 2611.36808, 2611.40946, 2612.25287　对照相同框架下的时钟变化、按时完成、判据敏感性及已完成子目标被破坏后的重试。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboDeploy-0** (robodeploy-0) · 复评 2612.16633, 2612.25287, 2612.33436　核对两种时钟与真机误差、少量重复下选型是否可靠，分别检查策略与工具型 Agent。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Novares packing trial** (novares-packing) · 复评 2612.13899, 2612.16633　比较少量实测估计的不确定性，以及装入成功和操作过程验收各能测到什么。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboClock** (2611.32233) · 复评 2611.03103, 2611.40946, 2612.25287　复核计时范围、调度和观测滞后。已有等待语义仓库和补录的系统论文归到同一工作。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), OpenRUA (2610.02459, A), HexaShell v4 (2610.23479, A), LIBERO-Dynamic (2610.24579, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **LIBERO-Industry** (2610.16782) · 复评 2610.24579, 2612.13899, 2612.15093　比较来料运动、初始合格库存和真实新增产出，检查速度、跟踪与训练数据能否单独解释收益。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LIBERO-Belt** (2612.25945) · 复评 2610.24579, 2611.03103, 2611.40946　比较固定延迟下的队列耗尽、观测过期和边执行边推理，明确动作长度与更新间隔的影响。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PhAIL · Time to success** (2605.29710) · 复评 2612.16633　两篇 PhAIL 使用同一平台。分别核对如何定义产出与如何分配测试时间。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SWEEP-Bench** (2611.30637) · 复评 2610.24579, 2611.03103, 2612.15093　检查目标速度与推理延迟能否分开控制，同时补查只改变观测跟踪的反例。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboBuilder** (2611.41336) · 复评 2611.08318, 2611.36808, 2612.18043　对照装配精度、评判规则与失败后的修复，区别能继续下一步和最终交付合格。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **DeployBench · Scoring** (deploybench-code) · 复评 2611.08318, 2611.36808, 2611.39431　查验收规则能否发现被撤销的成功，区分工件状态回退、Agent 监测与跨版本退化。
- **DeployBench · Expert Dataset v1** (deploybench-expert-v1) · 复评 2611.39431, 2612.13899, 2612.32909　比较训练帧与计分回合的关联、教师权限、过程筛选及暂停时钟采集的示范能否迁到部署策略。
- **RoboRAS** (2612.12589) · 复评 2610.10479, 2612.21930, 2612.22791, 2612.26114　对照本体和任务接触标定、随机化示范、运行时深度纠错与配对迁移。区分校准中心、预测误差和策略收益。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RF-DROPO** (2612.34831) · 复评 2612.21930, 2612.28265　比较软体状态难以复位时的动作前缀回放、迭代修模和训练分布的来源。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Neural Fidelity Calibration** (2611.28274) · 复评 2612.24470, 2612.26114, 2612.28265　补查硬件、未建模残差和感知误差分别会影响哪些工况，避免将域内任务迁移当作跨本体校验。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ASBI** (2510.15331) · 复评 2611.02691, 2611.40749　比较主动选择辨识动作、重建时物理检查与后验更新，区分参数信息量和倒水场景质量。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Swim2Real** (2603.20827) · 复评 2607.19190, 2610.10479, 2612.26114　检查 VLM 更新物理参数、重建任务成功与真机迁移，点估计不能替代分布校准。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Genie Sim Benchmark** (2611.15020) · 复评 2612.00957, 2612.28265, 2612.33436　按接触回放、资产可操作性、任务分数与动态时钟分层验证，比较跨引擎重拟合和真机反馈。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Apple Picking · Sys-ID DR** (2612.03552) · 复评 2607.19190, 2612.21930, 2612.26114　比较物体参数辨识、示范生产、仿真效率和真实任务通过率，检查代理结构的代表性。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RebarSim** (2609.20477) · 复评 2612.21930, 2612.26114　比较调准标称值后手定范围、接触任务实机布置和未见设计的验证。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **X2Real** (2609.27449) · 复评 2610.10479, 2612.24470, 2612.33436　分别检查同一策略跨任务的相关、同任务跨策略误差与配对迁移率，避免混用分母。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboRAS · SAEP sampler** (roboras-saep) · 复评 2611.39431, 2612.00957, 2612.22791　检查采样产物能否追溯版本，区分硬件漂移、每回合随机化和执行时的后验重试。
- **FrankaTwin · Sys-ID** (frankatwin-sysid) · 复评 2611.02691, 2612.26114, 2612.33436　比较不同激励下的关节和末端误差，查证主动选择动作和复测任务表现分别解决什么问题。
- **RUA-RSI** (rua-rsi) · 复评 2609.10522, 2609.31760, 2610.02204, 2612.13193, 2612.26114, rua-arena　区分单场预演、既有通用经验与跨题写入。复核重建、在线程序、固定技能库、局部验收和等练习预算等对照。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), Recova (2610.01178, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), AMP1 (2611.09892, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Agentic RSR (2610.10479, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Raiden** (2612.36361) · 复评 2607.00272, 2612.33436　核对手调孪生能否预测真机排序，区分新工位、训练数据转移和有限初态误差。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), CaP-X (2603.22435, B), Agentic Real2Sim (2607.19190, B), Astra trials (2609.24170, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **World-model RL** (2612.35592) · 复评 2612.06252, 2612.33800　对照任务生成、奖励可信度与学生真机验收。扩大任务池时总采样量一起变化。
  - 补查线索　PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), Astra trials (2609.24170, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), JustRUA (2611.16009, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **VSAP** (2612.36946) · 复评 2610.24579, 2611.34778, 2612.22550, 2612.32909　区分开发期选择控制器、在线调度和异步执行，复核基准的输入与时钟协议。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), OpenRUA (2610.02459, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), Real2Worlds2Real (2611.31098, A), Fast-RUA (2612.06021, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), AMP1 (2611.09892, B), HardwareRSI (2611.39816, B), ManipISA (2612.05002, B), SpecRUA (2612.14929, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Agent as Policy (2609.12541, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Uni-Robot-Agent (2611.01560, C), Lab automation coding (2612.00384, C)
- **HiPhys-RSI** (2612.35965) · 复评 2611.39431, 2612.13193　对照程序迭代、运行时路由及跨版本回归，尤其看固定开发实例与隐藏测试的差距。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), RoboHarness memory (2607.18060, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Robo-COP (2610.09228, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Harness VLA (2607.08448, C), Robo-Harness K1 (2609.29389, C), RoboFoundry (2609.32862, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **AgenDexGrasp** (2612.37328) · 复评 2611.41846, 2612.04162, 2612.28344　比较开发 Agent 输出代码或神经技能、跨手型泛化和在线适配预算。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), Skills and curriculum (2611.09030, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), DexRUA-Zero (2612.10606, C), AGenCode (2612.20951, C), Control design (2612.22550, C)
- **LongRua-Mech** (2612.36158) · 复评 2610.02459, 2611.08318　复核谁宣告完成和谁关闭通道，区分物理结果、自判精度和外部评分。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), X-Harness (2611.34778, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Zetta ζ (2608.16590, A), Harness evolution study (2609.39304, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), RUIBench (2611.31115, A), Policy audit (2612.02930, A), Fast-RUA (2612.06021, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Guava (2606.18363, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), CaPtain (2610.40799, B), Auriga (2611.01112, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), JustRUA (2611.16009, B), UniCraft (2611.26376, B), AgentRoboCritic (2611.26613, B), Contact Harness (2611.29377, B), Embo-Harness (2611.31201, B), RegHarness (2611.33739, B), RoboMite (2611.37041, B), SCAR (2612.01225, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), GaP (2607.05369, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), Robo-Harness K1 (2609.29389, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), REA (2610.42053, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), SOLVE (2611.34750, C), KnowinAgent for RoboDojo (2612.01893, C), ReSOAR (2612.02952, C), ANCHOR (2612.02981, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ForceDuplex** (2612.36391) · 复评 2611.21099, 2612.26902, 2612.34811　核对改令、停止和接触恢复能否拆分，比较力反馈、并行监督及观测更新。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Visual reward audit** (2612.36350) · 复评 2612.06252, 2612.33811　区分离线判据排序、在线奖励错误和下游学习效用，检查固定优化预算下的反例。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Demonstration repair** (2612.36489) · 复评 2612.06252, zenodo-25214329　比较成功示范筛选与修复，检查稀疏验收可能漏掉的脆弱接触。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RESET (2611.31894, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CoMeBench** (2612.36576) · 复评 2611.12177, 2612.21549　分别检查历史依赖选择与最终动作成败，按回合内记忆、测试权限拆开。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **TempoPlan** (2612.36513) · 复评 2603.22435, 2611.34778, 2612.35038　区分跨布局复用、重新写程序和测量刷新，比较科学任务验收口径。
  - 补查线索　ENPIRE (2606.19980, S), OpenRUA (2610.02459, A), ACE-CaP-0 (2611.16872, A), LOGIC (2612.30258, A), Coding agents for TAMP (2609.30233, B), Native-RUA (2612.28879, B), Robotic Programmer (2501.04268, C), PLanAR (2602.01662, C), Act-Observe-Rewrite (2603.04466, C), GaP (2607.05369, C), VLCP (2608.16978, C), RACaP (2609.29394, C), CodeActionBench (2609.33807, C), COAP (2610.12369, C), Flip Anything (2611.11941, C), CaAP (2611.40563, C), Prompt2Fly (2612.15907, C), Bimanual costs (2612.18632, C), AGenCode (2612.20951, C), Auto-Insert (2612.22108, C), LLM²RBTP (2612.26157, C), Deployed code (2612.26639, C)
- **HomeBody** (2612.36163) · 复评 2612.28129, 2612.30218　核对移除地图与移除历史的界面变化，跨环境导航和多物体摆放单列。
  - 补查线索　X-Harness (2611.34778, S), WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), AMP1 (2611.09892, B), NavRSI (2611.27499, B), Boundary-aware policies (2611.32238, B), World as Interface (2612.05553, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), Hi Robot (2502.19417, C), SERP (2603.02772, C), VLA orchestration study (2606.10267, C), GaP (2607.05369, C), Physical Agency (2607.21725, C), ASENA (2609.39207, C), NavHarness (2609.39915, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), HITCH (2611.08039, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), SAFARI (2612.18237, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), NavMoments (2612.25045, C), ATHENA (2612.27944, C), Incomplete maps (2612.29172, C)
- **Ultrasound phantom** (2612.37225) · 复评 2612.33033, 2612.35038　对照自主动作完成、停止归因和结果图像是否达标。体模试验只支持有限场景。
  - 补查线索　ENPIRE (2606.19980, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), OpenRUA (2610.02459, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Grid · Agentic Robotics (2611.18359, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), FAEA (2601.20334, C), Act-Observe-Rewrite (2603.04466, C), REAL (2607.13653, C), Agent as Policy (2609.12541, C), SafeHarness (2609.20822, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FlashRobo** (2612.36461) · 复评 2611.18562, 2612.06021　比较缩短推理和加速解码，在不同生成预算下复核收益反转。
  - 补查线索　PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), MotorMind (2609.38078, C), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **Robota-PD** (robota-pd) · 复评 2611.18562, 2612.06021　对照同一 PEAR 起点、不同教师权限和生成开销，区分案例数据与基准结果。
  - 补查线索　PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **StreamingRUA** (zenodo-25306657) · 复评 2612.18240, 2612.25287, 2612.35234, zenodo-25306657　与原版本核对同源实验。比较已知方向、时钟倍率和剩余可达性，避免重复计入接物结果。
  - 补查线索　TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RPG** (2610.02204) · 复评 2610.02204, 2612.26114, rua-arena　重建与预演的近邻有新证据。核对新版实验有无实质增加，检查能否隔离练习贡献。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Grid · Agentic Robotics (2611.18359, A), Real2Worlds2Real (2611.31098, A), RoboAgentLab (2611.39431, A), Recovery practice (2612.18043, A), RehearseBot (2612.24939, A), RoboRSIBench (2612.25122, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), SIMON (2612.35514, A), CaP-X (2603.22435, B), RATs (2606.19419, B), Agentic Real2Sim (2607.19190, B), Who Improves the Robot? (2610.18842, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), CurrentDojo (2612.19531, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), WBC-Agent (2612.32725, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), RHO (2606.16458, C), SHAPER (2608.11350, C), Agentic RSR (2610.10479, C), AGenCode (2612.20951, C)
- **H2E** (2611.16246) · 复评 2611.16246, 2612.04896　重查新版全量消融、两轮经验与旧的百回合师生对照，保留经验来源和训练成本差别。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Guava (2606.18363, B), EmbodiedSmith (2610.07969, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), OmniBrain-0 (2610.36013, C), TinyAstral (2610.41216, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Smoke Before Fire** (2612.24820) · 复评 2612.05133, 2612.12919, 2612.24820, 2612.26338, 2612.33033　逐项复核报警、原策略继续、交还后的成败及相关工作如何使用该判据。
  - 补查线索　Zetta ζ (2608.16590, A), Recova (2610.01178, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), PCW (2611.36808, A), ActiveMoMa (2612.03729, A), Fast-RUA (2612.06021, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), TreeHarness (2612.34417, A), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Hi Robot (2502.19417, C), AgentChord (2605.11951, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **COHERE** (2612.27471) · 复评 2606.19980, 2612.06958, 2612.27471　核对真机复位、共享研发经验与跨回合维护的口径，同日旧版审查升级为固定版本链接。
  - 补查线索　ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Etak** (2612.30218) · 复评 2609.39915, 2612.30218　新版更正领先幅度并明确验收样本，复核中间检查消融是否受影响。
  - 补查线索　WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), NavRSI (2611.27499, B), World as Interface (2612.05553, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), EmbodiedBench (2502.09560, C), SERP (2603.02772, C), ASENA (2609.39207, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), SAFARI (2612.18237, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), NavMoments (2612.25045, C), ATHENA (2612.27944, C), Spatial memory (2612.28129, C), Incomplete maps (2612.29172, C)
- **LOGIC** (2612.30258) · 复评 2603.22435, 2612.30258　核对更名、分支搜索、几何失败及程序基线，分清标题变化与实验证据。
  - 补查线索　Coding agents for TAMP (2609.30233, B), Native-RUA (2612.28879, B), Robotic Programmer (2501.04268, C), Hi Robot (2502.19417, C), PLanAR (2602.01662, C), Act-Observe-Rewrite (2603.04466, C), GaP (2607.05369, C), VLCP (2608.16978, C), COAP (2610.12369, C), Flip Anything (2611.11941, C), CaAP (2611.40563, C), Prompt2Fly (2612.15907, C), Bimanual costs (2612.18632, C), AGenCode (2612.20951, C), Auto-Insert (2612.22108, C), LLM²RBTP (2612.26157, C), Deployed code (2612.26639, C)
- **TSAF** (2612.32909) · 复评 2612.25287, 2612.32909, 2612.33436　检查暂停教师、学生部署和动态基准之间的时钟与评价差别。
  - 补查线索　SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Real2Worlds2Real (2611.31098, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), Agentic Real2Sim (2607.19190, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), AMP1 (2611.09892, B), SR-VLA (2611.22356, B), Embo-Harness (2611.31201, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Agent as Policy (2609.12541, C), Agentic RSR (2610.10479, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RUA-RSI · Practice worlds** (rua-rsi-code) · 复评 2609.31760, 2612.13193　代码的传递门槛是否包含行为回归，直接影响对持续自改进的解释。
- **Raiden-Sim** (raiden-sim) · 复评 2607.00272, 2612.33436　实现核对标定、起始状态和执行时钟，比较真实迁移与仿真选型的证据。
- **LongRua-Mech · Runtime** (longrua-code) · 复评 2610.02459　核对动作证据与外部评分的边界，比较主动结束和评测器终止。
- **FlashRobo · Length reward** (flashrobo-code) · 复评 2611.18562　从长度奖励与测试实现判断相比二元奖励改变了什么。
- **TempoPlan · Frozen batches** (tempoplan-code) · 复评 2612.35038　项目公开测试流程但未公开原始首次成功档案，复核证据可复查性。
- **PRIME · Evaluation** (prime-runtime) · 复评 2612.33800　核对实际公开评测配置和仿真器版本，判断是否新增跨平台重复证据。
- **AuroRUA · Evaluation** (auro-rua-code) · 复评 2612.31345　核对开源回合接口能否重建论文中反思训练收益。
- **RDUA · Co-design** (rdua-code) · 复评 2612.30328　核对实现入口与设计空间，检查是否新增真实本体对照。
- **Self-Shot · Grasp interval** (self-shot-window) · 复评 2612.20074　检查夹爪闭合区间修改对自生成示范判定的影响，未见完整重评分。
- **Datum · LIBERO** (datum-libero) · 复评 2612.35146　检查均衡采样是否重复底层决策，避免把训练行数计作独立操作数。
- **OAR · PEAR LIBERO** (oar-pear-libero) · 复评 2611.18562　复算 PEAR 仿真回合目录，区分中断、解析动作、已执行动作和真机记录。
- **OAR · FastRUA** (oar-fast-rua) · 复评 2612.06021　核对打包后的回合分布，区分发布比例和在线测试成功率。
- **Duplex C2** (duplex-c2) · 复评 2612.05133　训练清单只保留成功样本，结合原始尝试，检查事件帧缺失及接管数据偏差。
- **Duplex C2 · Attempts** (duplex-c2-attempts) · 复评 2612.05133, 2612.24820　对照未干预轨迹的分母，不能用筛选后数据推断恢复或接管收益。
- **World-RUA-4B** (world-rua-4b) · 复评 2612.17172　新增权重只改变可获得性，复核关联的代码动作策略能否提供同条件成绩。
- **RoboAide** (roboaide) · 复评 2611.18359　生活任务开局和跨房请求比例已变，复核职责范围与验收边界。
- **SkyRUA** (github-hexafuture-skyrua) · 复评 2612.30130　驱动、提示和双工接口一起变更，对比其他实时控制研究可以归因的部分。
- **INVAR** (2612.23888) · 复评 2611.05320, 2612.06252, 2612.33436　核对重渲染的固定成本、学生收益与仿真排名。在同日新收录的 RoboRAS、Raiden 旁补充视觉对照。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CORES** (2612.31577) · 复评 2610.22496, 2612.22550, 2612.28344, 2612.30328　对照按任务设计硬件、固定模型探索程序和共用策略。核查末端动作接口能否覆盖全臂接触。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **OmniAct** (2611.33158) · 复评 2610.22496, 2612.30328　对照本体可行性、同预算跨机器人评测和允许探索的范围。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **EmbodiX** (2612.07456) · 复评 2612.10606, 2612.28344, 2612.30328　区分结构图预训练与实际运行轨迹，比较未见手型、安装方式与规格错误。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SynREACH** (2612.24500) · 复评 2612.10606, 2612.28344, 2612.30328　复核身体部位与目标位移的监督，区分物体留出和本体留出。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboRender** (2610.09254) · 复评 2611.05320, 2612.06252　比较多次生成外观与增加独立动作对下游策略的贡献，核查生成数据成本。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **BIFROST** (2607.01410) · 复评 2612.33436　检查真实回放中接触分叉和延迟对帧配对的影响。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **Sim–real co-training** (2604.13645) · 复评 2612.06252　对照特征配准和物理参数分布拟合。保留固定混合比例后收益反转的证据。
  - 补查线索　PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **ABC-Sim** (2606.27375) · 复评 2611.05320, 2612.33436　对照真机排序与批量回放的不同验证目标，检查仿真评测能否识别训练集差异。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **VLK** (2606.30645) · 复评 2611.05320, 2612.16207　分别检查运动、画面和过程验收。区分仿真行走消融与硬件迁移。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **MolmoB0T** (2603.16861) · 复评 2612.06252, 2612.35146　固定总轨迹量后再看扩场景和扩类别对真机的作用，对照技能留出与学生收益。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CORES · Parameter distributions** (cores-distribution) · 复评 2612.30328　参数图表早于有效性筛查。不能将参考样本比例当作有效设计比例。
- **OmniAct · Arm generator** (omniact-generator) · 复评 2612.30328　核对生成和可执行性筛查，比较固定筛查与任务驱动设计搜索。
- **OmniAct · Action encoding** (omniact-policy) · 复评 2612.28344　对照关节尺度、指令编码和触觉调试条件，区分动作空间与本体差异。
- **OmniAct · Release index** (omniact-bench-data) · 复评 2610.22496　核对本体库、验证场景与允许在线练习的关系，不能把索引条数等同评测预算。
- **EmbodiVerse-110K** (embodiverse-110k) · 复评 2612.30328　把形态图存量和闭环搜索中真实执行过的候选分开。
- **SynREACH · Contact data** (synreach-contact) · 复评 2612.28344　不同手臂与身体部位的标签分布，不能替代跨本体抓取成功率。
- **ABC-Sim · Replay renderer** (abc-replay) · 复评 2611.05320　比较固定动作重渲染与重新执行，复核复用边界。
- **ABC-Sim · sim_224 manifest** (abc-sim-224) · 复评 2611.05320, 2612.33436　区分回放资产统计、预训练配对来源和控制器排序的独立起点。
- **FlashCUA** (flashcua) · 复评 2612.06021, 2612.18627, 2612.26902, 2612.34811　核对观测采集、回复、下发和可见效果四个时刻，区分训练、运行时和流式中断。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **CUA-Speedrun** (2609.40284) · 复评 2612.06021, 2612.25287　界面变快后等待策略可能改变。复查分母和完整任务时钟。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LiveWorldBench** (2612.08593) · 复评 2612.25287, zenodo-25306657　比较暂停、变速、按时完成和机器人子集。核对哪些数字只是跨领域汇总。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), VIA (2607.11119, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **MiniSkydive** (2612.35593) · 复评 2612.30130, 2612.34811　比较浏览器间接控制、连续规则切换和实体停稳，区分复合得分与成功率。
  - 补查线索　Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **Skydive-Neo** (2612.36607) · 复评 2612.06021　同通过数下语音到工具时间减少，复核机器人低延迟训练的额外证据。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), LoEI (2612.05701, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **DuplexCUA-Bench** (2612.32416) · 复评 2612.26902, 2612.34811　检查语音停止、撤回工具调用和真实打断各自的判分口径。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ChronotopeGym** (2611.31522) · 复评 2612.18240, 2612.26902　复核决策与执行的有效期，区分重算和更新未执行指令。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **NightWatch** (2611.28947) · 复评 2612.13580, 2612.34811　把下发前的否决和执行中的急停分开检查。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Hi Robot (2502.19417, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Realtime-Bench** (2610.22155) · 复评 2612.25287, 2612.32909　比较冻结物理、可控变速和实测等待，区分训练与测试。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **AsyncRoboSim** (asyncrobosim) · 复评 2611.03103, 2612.25287, 2612.33436　真机排序和绝对成功率要分别验收，再核查重建环境能否预测策略优劣。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LAGEN** (2612.08038) · 复评 2611.03103, 2612.13613　对照测得的设备时延、采样回放和任务分组。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), Fast-RUA (2612.06021, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **ARP-Agent** (2611.05155) · 复评 2612.25287, 2612.26902, 2612.35234　核对规划滞后、不可撤回的动作和环境是否在推理期间暂停。
  - 补查线索　TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), CaP-X (2603.22435, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), RoboHarness memory (2607.18060, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), AMP1 (2611.09892, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Show-Harness (2609.10522, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **SocialVLA** (2610.02360) · 复评 2612.34811　对照从收到中断到实体停稳的时间与试验人数。
  - 补查线索　CaP-Safe (2612.13899, A), VASO (2606.05395, B), LEASH (2611.14115, B), MARGIN (2611.32093, B), LEAP (2611.36564, B), PhysicalHarm (2612.10080, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Embodied refusal (2612.31228, B), SafeGate (2604.05427, C), DESPITE (2604.18463, C), RoboAbstention (2605.20544, C), SafeHarness (2609.20822, C), ArmedAgent (2611.11438, C), RoboVerify (2611.40769, C), ANCHOR (2612.02981, C), RAMP (2612.25795, C)
- **Counterfactual recoverability** (2612.32650) · 复评 2612.18240, 2612.24820　复查分支时控制器状态、延迟计费和失败归因。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ReflexBench** (2608.14379) · 复评 2610.24579, 2611.03103　比较频率反转、动作队列断供和陈旧动作。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FoosBench** (2612.15836) · 复评 2610.24579, 2612.25287　匹配环境后给单方注入时延，区分占比和完成率。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PipeKV** (2612.37657) · 复评 2610.24349　复核计算重叠与机器人下游收益。对照不同起止点的计时。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Premover** (2605.12160) · 复评 2612.14929, 2612.18240　比较指令未完时起步和投机执行，检查改变目标保留多少可能性。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **EngineTailor** (2611.37129) · 复评 2610.24349, 2611.06710　完整引擎同场计时与单算子结果不同，复查多硬件和上下文复用。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **RUA-Arena** (rua-arena) · 复评 2612.25122, 2612.35259, rua-arena　新增 arXiv 编号与原工程报告合并。核对练习预算、冻结权限和留出分母。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), ToyBlocks (2612.27334, S), EmbodiedSWE (2609.27308, A), Harness evolution study (2609.39304, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), Fast-RUA (2612.06021, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), SEEK (2611.33915, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FlashCUA · Live** (flashcua-live) · 复评 2612.06021, 2612.34811　检查执行序号能提供的观测时序和无法确认的物理结果。
- **CUA-Speedrun · OSWorld-50** (cua-speedrun-board) · 复评 2612.25287　核对公榜平均分、完整通过和实时计时。
- **LiveWorldBench · Results** (liveworld-counts) · 复评 2612.25287　区分按领域汇总、调速配对和时限验收。
- **MiniSkydive · Conveyor** (miniskydive-robot) · 复评 2612.30130　比较浏览器仿真时钟与机器人操作接口的实际控制范围。
- **DuplexCUA · Stop rule** (duplex-stop) · 复评 2612.34811　检查工具停止、清理例外与运动制动的区别。
- **NightWatch · Dispatch check** (nightwatch-void) · 复评 2612.13580　对照重看屏幕和中止动作的触发时机。
- **Realtime-Bench · 1.5** (realtime-15) · 复评 2612.25287　不同题集的单次通过和三次稳定通过不可合并。
- **LAGEN · GPU calibration** (lagen-calibration) · 复评 2611.03103, 2612.13613　以各任务实测分组检查延迟回放，区分设备和物理对象。
- **LAGEN · Burst model** (lagen-profile) · 复评 2612.13613　检查慢请求是否成段出现及回放与真机的差别。
- **EngineTailor · Orin timing** (engine-orin) · 复评 2610.24349, 2611.06710　保留同场对照，检查计时窗口、模型输出与混用旧基线的风险。
- **TouchICL** (2612.37035) · 复评 2611.38632, 2612.01109, 2612.24820, rua-arena　分开比较触觉技能记忆、首次报警和逐轮冻结验收。
  - 补查线索　PEAR (2611.18562, S), Planner context (2612.23105, S), Fast-RUA (2612.06021, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), ForceHarness (2611.21099, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), AgentChord (2605.11951, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), RoboDawn (2609.22966, C), RoboSkill (2609.37810, C), Tactile-ETA (2610.27613, C), Direct control (2610.28259, C), FastHarness (2610.31427, C), OmniBrain-0 (2610.36013, C), RoboARCade (2611.08209, C), Agent on Guard (2611.30101, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **USDCraft v2** (2612.03411) · 复评 2612.00957, 2612.26114　核查物理资产生成器更新和评分规则变化各自的贡献。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **USDCraft** (2610.11322) · 复评 2612.00957, 2612.33436　同样的仿真成功能否预测真机成功，检查关节和把手误差。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **STRING** (2611.39251) · 复评 2611.41846, 2612.01109　比较由仿真接触事件编译出的子目标、触觉经验和分段训练。
  - 补查线索　Planner context (2612.23105, S), Recova (2610.01178, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), World In-Context Learning (2611.12885, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), Agent as Policy (2609.12541, C), DexAgent (2609.35318, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **MXI SimWorld** (2612.04911) · 复评 2612.24939, 2612.29099, 2612.34417　比较动作前预演与备选轨迹搜索，保留状态估计中止和几何对照。
  - 补查线索　PEAR (2611.18562, S), Agentic Real2Sim (2607.19190, B), Astra transfer (2609.38537, B), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), Agentic RSR (2610.10479, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C), ARISE (2612.24235, C)
- **BoTBench** (2612.37604) · 复评 2611.41846, 2612.07934, 2612.29980　区分真机日志修订程序、重新训练策略和跨本体控制。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), EdgeRunner (2612.29497, S), EmbodiedSWE (2609.27308, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), Coding agents for TAMP (2609.30233, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Talk2Switch** (2612.37610) · 复评 2612.26902, 2612.34811　改目标后要检验保留和撤销约束，复核打断与完成的分母。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), RoboHarness memory (2607.18060, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LoopEngine** (2612.06147) · 复评 2612.03077, 2612.13474, 2612.16207　核对重复部署中的失败数据、同布局采样和学生反馈。
  - 补查线索　ManiCycle (2612.30834, A), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT v2 (2612.14417, B), ALTER (2612.16706, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B)
- **RobotArena∞ 360** (2612.15479) · 复评 2612.25287, 2612.30279, 2612.33436　对照自动判分与人评、真机排序及时钟滞后，避免合并题集。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SimNet++** (2612.13621) · 复评 2612.00957, 2612.25847　比较物理修复、几何对齐和动态稳定性指标。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **LLScenes** (2612.34577) · 复评 2612.00957, 2612.25847　检查扫描拟合能否支持接触验证，保留视觉覆盖的边界。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **Think SteerACT Verify** (2612.24688) · 复评 2609.02653, 2610.24579, 2612.34811　对照固定计划、时序队列和真机全流程。
  - 补查线索　Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **PhysSelf** (2612.14455) · 复评 2612.26114　核对物理估计、补偿和跨回合复用的边界。同日 CORES、RoboRAS 另比较。
  - 补查线索　Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Recova (2610.01178, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), PCW (2611.36808, A), ActiveMoMa (2612.03729, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), TreeHarness (2612.34417, A), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), AgentChord (2605.11951, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **Belief-grounded reasoning** (2612.37187) · 复评 2612.26114　对照在线更新隐藏参数与离线重建；同日 RF-DROPO 已有单独记录。
  - 补查线索　RehearseBot (2612.24939, A), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C), ARISE (2612.24235, C)
- **R2S-Eval** (2609.03276) · 复评 2612.30279, 2612.33436　复核跨域独立训练与同权重回放、按对偏好与通过率。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Soft-body Real2Sim-Eval** (2511.04665) · 复评 2612.33436　区分跨策略相关和逐条回放误差的证据。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **TouchICL · Paired outcomes** (touchicl-pairs) · 复评 2612.01109, 2612.24820　分别核对成功、位移和调用成本的分母。
- **USDCraft · Physical checks** (usdcraft-physics) · 复评 2612.00957　比较固定规则的检测能力与编辑自身判分的风险。
- **USDCraft · Daily-10K** (usdcraft-daily) · 复评 2612.00957　区分目录完整性和交互通过率。
- **Talk2Switch · Revision scores** (talk2switch-results) · 复评 2612.34811　按改令类型重算分母，区分临时中断和持续约束。
- **RobotArena 360 · State scorer** (robotarena360-spec) · 复评 2612.30279, 2612.33436　检查进度平滑与严格成功是否独立。
- **Belief update · Pushing results** (ibr-pushing) · 复评 2612.26114　确认实物推物统计与接触定位试验范围。
- **RUA-Scope · RoboDojo** (rua-scope-eval) · 复评 2610.01939, 2612.06021　局部纠正和整回合成功分开，留出资料仅用于评测。
- **Loop-RUA** (loop-rua) · 复评 2612.03077　部分新增批次区分作业、有效回合、监督样本和基础设施失败。
- **RoboAgentLab · Platform** (roboagentlab-platform) · 复评 2609.34210, 2611.12177, 2611.39431, 2612.13193　核对父子版本的配对检验与拒绝理由，复核相关开发框架。
- **PyRUA-Lean · GitHub** (github-dagroup-pku-pyrua-lean) · 复评 2610.01939　核对同一回复中结束后的额外动作及异常输入。
- **RUA-Arena · Custom harness** (arena-adapter) · 复评 2612.25122, rua-arena　跟踪训练后冻结清单及适配器的计时约束。
- **Robota-PD · PEAR replication** (robota-pd-replay) · 复评 2611.18562　PEAR 复现与原作的预算不同，不与同日 Robota-PD 评测合并。
- **PRIORA · Final action** (priora-execution) · 复评 2612.22936　剥离控制程序完整记录和仿真器最终成功。
- **TensorOrbit** (tensororbit) · 复评 2603.04466, 2611.16872, 2611.34778, 2612.24939, 2612.26114　比较开发期和运行时、可重建场景与观测驱动的仿真及各自真机核验方式。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **TensorAxiom** (tensoraxiom) · 复评 2612.29337, 2612.31059　区分物理场误差、可控场景和任务验收，比较这些物理结果能否改变下一步动作。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **RoboAuto** (2610.36533) · 复评 2607.00272, 2611.16872, 2612.34417　诊断程序也用掉试验预算，对照技能迁移、读档搜索和按需试验。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), RATs (2606.19419, B), ETA (2608.03924, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), RPG (2610.02204, B), Who Improves the Robot? (2610.18842, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Code-as-Policy retry study** (2611.06863) · 复评 2603.04466, 2611.16872　区分重写代码、任务先验、按失败定制建议和重试本身。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **TwinTrial** (2612.26425) · 复评 2610.04432, 2612.00957, 2612.26114　从整体验收下钻到相同初态的逐例一致性及错误方向。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ProWorld** (2610.15294) · 复评 2612.26114, 2612.34071　对照视觉与本体反馈、失败数据及真机验证的统计单位。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Rehearsal · Saros** (2612.34257) · 复评 2612.21440, 2612.31059　固定学习器比较预测指标和策略收益能否一致排序。
  - 补查线索　Planner context (2612.23105, S), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **SlotWorld** (2612.32619) · 复评 2612.21440, 2612.24939　核对学习式环境的异常结果会否误导训练及验收。
  - 补查线索　Planner context (2612.23105, S), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **CLASH** (2602.18707) · 复评 2612.26114, 2612.29337　比较瞬时碰撞、持续接触标定与整条真机路线。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **PneuTac** (2609.38418) · 复评 2611.31098, 2612.26114　对照同量数据增强、材料和接触带来的真机差异。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **TensorOrbit · program revisions** (orbit-replays) · 复评 2603.04466, 2611.16872　核对公开回放能否把改动归因到实际执行的程序。
- **TensorOrbit · action trajectories** (orbit-trajectories) · 复评 2610.04432　展示轨迹可供核查，不能自动证明新动作分支可用。
- **TensorAxiom · field errors** (axiom-scores) · 复评 2612.29337　比较物理量误差和任务指标的可追溯性。
- **SlotWorld · air hockey referee** (slotworld-referee) · 复评 2612.24939　对照异常物理惩罚和过程违规检测。

## 候选判断

暂无。

## 已采纳的 S 和 A

### [ENPIRE](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1) · S · L2

用真机反馈驱动策略研发，直接检验哪些研发环节可以不依赖仿真。

- **原文证据** 人工校准复位和验收接口后，编程智能体直接用真机反馈改策略，Push-T 从一机一智能体扩到八组，达到归一化 1 分约从 5 小时缩至 2 小时。
- **对照** SimEX (2609.38982)
- **边界** 三种智能体仿真均能完成 Push-T，真机有两种失败，扩容又降低单机利用率并推高令牌成本，需按同一目标核算总资源。
- **证据位置** §§2.1–2.2, 3.1–3.3, 4, Fig. 7
- **下一步** 分列首次完成、重试完成和人工复位成本。

### [ASPIRE](https://arxiv.org/html/2607.00272v2#A3.T8) · S · L2

仿真里反复调试程序，验过的技能能跨任务复用。值得把技能库当成训练产物评测。

- **原文证据** 冻结 Opus 4.6，把通过调试的修复整理成技能，来源任务从 0、25、50 增至 90 时，LIBERO-Pro Long 20 项各 50 个种子的零样本平均成功率由 4.7% 经 13.7%、21.5% 升至 30.5%。
- **对照** RAX (2610.22496)
- **边界** 测试时每项只写一次程序且不能再调试，迁移仍依赖已有机器人接口，魔方真机实验还需人复位。
- **证据位置** §§2.2–2.4, 3.5, 5, Tables 8–9
- **下一步** 固定调试预算，比较空库、已有技能库和仅保留历史记录。

### [123 Rounds](https://arxiv.org/pdf/2609.31760v1#page=18) · S · L2

局部修复通过后整任务仍失败，暴露出下游技能很少获得真实起点的问题。

- **原文证据** 智能体按首个失败步骤修补技能并回放验收，123 轮共接纳 57 项修改，RoboCasa 冰箱任务仍为 0/486，三任务阶段 224 条冰箱轨迹中仅 2.7% 通过前四步。
- **对照** Robota-RSI (2612.13193)
- **边界** 单次长期运行揭示下游缺少练习机会，独立采样下游起点能否改善端到端表现仍需对照。
- **证据位置** §§2–3, 6–7, Figs. 1, 5, Table 5
- **下一步** 独立采样下游入口，检查能否改善整任务结果。

### [RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1) · S · L2

限时开发与隐藏扰动验收分开，可以量出 Agent 开发的策略对可见评测过拟合多少。

- **原文证据** 限时四小时开发后把交付物送入独立隐藏验收环境，策略开发 36 个会话中 29 个优于首次自测，但隐藏扰动使 LIBERO 和 RoboTwin 正式分分别低于开发分 19、41 分。
- **对照** RSIJudge (2611.08318)
- **边界** 可反复练习的开放设计题差距在 5 分以内，评测隔离的影响随题型而异，仿真排名也未对齐真机。
- **证据位置** §§3.3, 4.3, 5, Fig. 5
- **下一步** 给不同开发者相同预算，比较最终交付版和开发期最佳版本。

### [SimEX](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1) · S · L2

近似仿真也能筛选程序和操作方法，值得衡量它节省了多少真机试错。

- **原文证据** 智能体在近似场景中探索技能，再从真机失败状态回放筛选补丁，YAM 收纳盘子、叠毛巾、扫码各给 5 次适应后，分别成功 10/10、8/10、8/10，重实现的 ENPIRE 合计 3/30。
- **对照** ENPIRE (2606.19980)
- **边界** 每类只选一项且由人复位，匹配真机尝试次数仍需另核仿真和模型成本。
- **证据位置** §§2.2–2.4, 3.1–3.3, Table 1
- **下一步** 给纯真机开发同等真机试次和时间，对照最终完成率。

### [RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1) · S · L2

同一批程序换用仍符合指令的判据，原有优势可能消失。公开判分规则会改变自演化的目标。

- **原文证据** 固定执行模型、轮数和布局，RoboDojo 16 项各 20 个布局中，读过判据的技能库与只看成败的库按原规则成功 51.6% 和 27.8%，同批轨迹按指令重判后为 45.0% 和 47.2%。
- **对照** RLE-Bench (2609.34210)
- **边界** 替代规则由作者制定且只覆盖一个基准，需另设独立验收检验暴露规则带来的收益。
- **证据位置** §§3.1–3.4, 4.2, 5, Table 1, Fig. 5
- **下一步** 对同一条轨迹用隐藏规则与独立人工判断复评。

### [Embodied First Exam](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1) · S · L2

让 Agent 多试和给它真值是两种不同的评测权限，混用会改变对模型能力的判断。

- **原文证据** 391 项配对仿真任务中，Astra 的受控基线为 28%，单加精确状态查询至 45%，单加无限重置和存取快照至 53%，两者并用至 68%。
- **对照** RLE-Bench (2609.34210)
- **边界** 补充试错权限比开放真值更有帮助，但重置和读档被合并，需等预算拆分并另测无回退部署。
- **证据位置** §§2.1, 3.2, Fig. 11(a), Appendix G, Table 5
- **下一步** 将复位、快照和额外尝试次数分别控制。

### [PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1) · S · L2

将仿真奖励直接用于输出末端位姿的通用推理模型，训练对象扩展到了任务执行者。

- **原文证据** 直接训练模型从图像输出动作。保持场景和初态只换任务，PEAR 从 74.4% 降至 57.4%，对照策略从 96.9% 降至 0.75%。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** 对照训练目标和数据不同。仅两种训练引擎，不能单独归功于 RL。
- **证据位置** §§3–5, Fig. 4b
- **下一步** 在同一仿真后端对照位姿动作和程序动作的吞吐与留出成功率。

### [RoboUniverse-10K](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3) · S · L2

将视频批量转成可复位、可验收的交互环境，再把环境库用于训练 Agent。

- **原文证据** 独立审查视频重建环境的复位、回放和判据，以约 1.7 万条多轮工具轨迹微调 Qwen3.6-35B-A3B，500 项仿真各试一次，成功率从 0.8% 到 21.2%。
- **对照** Gym-Anything (2610.40565)
- **边界** 微调后 200 项单臂任务成功率 40.5%，300 项双臂仅 8.3%，扩充环境库后仍须分本体检验协调能力。
- **证据位置** §§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3
- **下一步** 固定训练回合数，在外部场景上测环境数量和多样性各自的收益。

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

同一模型换控制程序结构和干预时机就会改变结果，评测需要把模型与执行框架分开。

- **原文证据** 4,025 组配置共记录 489,380 次运行。逐子目标调用模型提高了困难任务恢复能力，但每回合约需十次查询。
- **对照** Astra baseline (2612.17522)
- **边界** 50 项任务中本地 35B 的在线补救总体不及离线程序，调用收益取决于模型。
- **证据位置** §3.2, §5.3, Fig. 8
- **下一步** 固定感知、时钟和预算，交叉替换模型与执行框架。

### [Harness²](https://arxiv.org/pdf/2611.41846v2#page=9) · S · L2

自主选择训练阶段、蒸馏教师并替换单个技能验收，能定位失败发生在哪次交接。

- **原文证据** 给充电器插入的五个阶段逐段换策略。全教师 28/28，学生接手前三段 20/28，接手最后两段 0/28。
- **对照** Cléo (2612.07934)
- **边界** 只测 14 个交接布局各两次，学生是早期版本。需要场景和物体模型。
- **证据位置** §§3.3–3.4, p.9 Table 4
- **下一步** 换陌生物体，逐段替换教师，并记录还需人工提供的任务条件。

### [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · S · L2

智能体根据交互失败修改资产编译器和检查规则。当验收程序也能改，尤其需要独立判分。

- **原文证据** 在 24 件开发物体上跑四轮，保留 24 项改动中的 20 项。两版各把 60 件留出物体生成两次，同用最终验收器时动作响应通过率从 64.4% 升至 76.4%。最终资产换回早期验收器是 73.8%。
- **对照** RoboSimReady (2612.00957)
- **边界** 演化只独立跑过一次。另报的可变形物体 90% 来自长期积累的系统。公开代码能核对物理检查，交互式自改进仍列入计划。
- **证据位置** §§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D
- **下一步** 让两版生成器交叉使用两版验收器，再由人复核相同交互记录。

### [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1) · S · L2

当学生的失败能反过来驱动示范生成器改写时，数据质量可以用学习效果验收。

- **原文证据** 按教师程序节点定位学生首次偏离并反修程序、数据和训练，11 个单项各测 200 个留出场景，学生平均成功率从 31.3% 升至 98.0%，特权教师每项另测 500 个场景为 99.1%。
- **对照** ORCAs (2612.00846)
- **边界** 允许多次提交并查看留出成功率，亦可改训练时长和动作块，仍需盲测隔离数据修订本身的收益。
- **证据位置** §§3.2–3.4, 4.2, Tables 2–4, Fig. 4
- **下一步** 封存最终测试，再比较固定生成器和按学生反馈迭代。

### [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) · S · L2

Agent 构建任务、取示范、训练策略，部署后可退出控制回路，研发过程本身值得评测。

- **原文证据** 用特权状态生成训练数据，在学生失败处让教师接管，再按实机结果修订仿真，抓取仿真每版 70 次，Qwen 动作模型第四版成功 84.3%，直接控制的 Astra 为 65.7%。
- **对照** SimEX (2609.38982)
- **边界** 实机每版 60 次且物体不同，绳纸变形仍难重建，系鞋带等还需示例或人类指导。
- **证据位置** §§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13
- **下一步** 对陌生任务记录需要人补充的资产和纠错次数。

### [StED](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1) · S · L2

同一状态分叉得到的失败与价值标签也能训练策略，值得重新衡量每个仿真步能产生多少有效监督。

- **原文证据** 在可恢复状态分叉采样并蒸馏动作价值，RoboTwin 十一项各 30 个留出场景的第二轮直接执行成功率为 74.14%，等交互独立采样仅 63.33%，只学树中成功轨迹为 71.82%。
- **对照** Code as DAgger (2612.10332)
- **边界** 真机六项由 69/180 到 104/180 比较的是完整方法与底座，仍需核算快照和分支搜索成本，分离其真机贡献。
- **证据位置** §§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6
- **下一步** 固定总成本，区分分叉、筛选成功和价值标签的作用。

### [Robota-RSI](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1) · S · L2

冻结模型后仍能迭代技能库。新版本要同时统计修复案例和新引入的失败。

- **原文证据** Opus 5.5 整合技能库后，340 个配对开发回合中修好 67 个失败，同时弄丢 30 个原有成功。
- **对照** ASPIRE (2607.00272)
- **边界** 成功率 38.5%→49.4% 来自开发集，随机泛化类别反降。
- **证据位置** §§2, 4.2, Table 2
- **下一步** 固定资源，从同一批上游结束状态测试各版技能库能否交给下游。

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · S · L2

用短 Python 程序表达一串动作和条件判断，在两套仿真里后训练，再换引擎和本体验收。

- **原文证据** 两版监督微调用了相同的 2,048 条教师轨迹和 Python 代码。保留解释动作依据的注释，RoboTwin 2.0 和 RoboLab-120 的成功率分别高 6.6 和 12.1 个百分点。
- **对照** PEAR (2611.18562)
- **边界** 这是两版 SFT 的消融。域内只差约一个点，也未单独比较代码与位姿接口。
- **证据位置** §4.2, Fig. 6, Table 4, §4.3
- **下一步** 固定感知和推理标注，再比较位姿与代码动作。

### [Planner context](https://arxiv.org/pdf/2612.23105v1#page=12) · S · L2

把数据生成时的理想指令换成部署时规划器会说的话，可能比增加动作示范更重要。

- **原文证据** 固定动作示范，用实际规划器输出训练下游策略比用仿真真值更有效，RoboMME 七项各条件 350 回合，9B 规划器配 π₀.₅ 从 15.4% 到 52%，配 GR00T 从 1.4% 到 25.1%。
- **对照** PAT (2612.04896)
- **边界** RoboCasa365 上仍未明显超过只给指令，需优先验证换规划器后收益能否保留，并测错误记忆造成的退化。
- **证据位置** §§4–5, Tables 3, 4a, 36
- **下一步** 固定轨迹与训练步数，检验更换规划器后是否仍有效。

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 新增 GPT-6.3 Astra。与 6.2 相比，暂停时的子任务均分优势为 23.14 分，实时只剩 0.61 分。

- **原文证据** 统一 RPent 框架，73 个配置各 15 个固定布局。推理时从暂停物理切到实时运行，GPT-6.3 Astra 子任务均分从 46.59 降至 8.64，整任务成功率从 28.86% 降至 1.64%。
- **对照** RoboShadow (2612.09980)
- **边界** 同条件下 GPT-6.2 Astra 实时为 8.03 分、成功率 1.46%。Opus 每配置仅一个布局，不能按微小分差推断稳定排名。
- **证据位置** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **下一步** 配平布局和推理预算，分别测量观察延迟、指令生效时间与仿真失速。

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · S · L2

可以独立控制 Agent 先看过哪些示例、怎样安排实验，再让另一个会话执行产物。

- **原文证据** 给定 25 美元试验预算和 49 个同分布任务示例，要求先声明假设与成功标准再改写技能说明，新 Agent 在 114 个积木初态从自由试验的 51 次成功升到 72 次，专家说明为 41 次。
- **对照** Skills and curriculum (2611.09030)
- **边界** 无示例时两种试验仅 36 对 37 次成功，故障由脚本注入，优先验证在真实策略失败上是否仍需任务示例。
- **证据位置** §9.3, Fig. 15, App. I.4, Table 17
- **下一步** 重做多次开发，在自然失败上测示例与实验方法的交互。

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Agent 从起点和目标两端试写程序，依据失败记录决定哪里值得训练 RL，再生成训练起点和验收条件。仿真因此参与决定研发预算怎么花。

- **原文证据** 每种方法上限 48 小时，3 个种子、100 个未见配置。用 Opus 5.5 时，直接给 Agent 程序和 RL 工具两项成功率为 0% 和 42.3%，先探索再选训练段达到 83.7% 和 98.3%。
- **对照** Harness² (2611.41846)
- **边界** 只有两项任务。BoxBlock 比人工拆分耗时更长。真机 G1 用动捕，10 局中的部分完成记半分，0.90 与 0.80 是均分。
- **证据位置** §§IV-B–D, V-A–C, VI, Tables I–IV
- **下一步** 固定总算力和验收分布，比较程序探索、人工指定和直接选段各自节省的训练量及完整任务成功率。

### [TSAF](https://arxiv.org/html/2612.32909v2#S5.T1) · S · L2

暂停物理会高估在线控制，却能让慢速 Agent 示范动态任务。把示范蒸馏后的真机结果单独验收。

- **原文证据** MuJoCo 只在执行时推进。GPT-6.2 Astra 每次决策中位耗时 5.6 秒，每项收集 20 条成功示范并扩到 1,000 条。三项 PiPER 真机任务各测 20 次，直接控制均为零，学生抓滚动球、投移动篮、接弹跳球分别成功 15、13、9 次。
- **对照** RUABench (2612.25287)
- **边界** 重建依赖背景和动力学。接弹跳球去掉真背景替换后为 0/20。20 条是筛出的成功示范，不能据此推算总采样成本。
- **证据位置** §§III-B–E, IV-B–C, V-A–B, Table I
- **下一步** 同预算比较暂停与实时示范，固定扩增和背景处理后测实时学生。

### [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S · L2

让编程智能体编写任务生成器和成功判据。训练轮数相同时，增加环境种类能改善多轮代码策略在未见基准上的表现。

- **原文证据** 27B 模型在 32、128、512 个 MuJoCo 程序环境上各更新 100 次，每次采用 256 条轨迹。LIBERO 零样本成功率为 30.7%、41.5%、56.5%，RoboCasa 为 16.7%、30.2%、33.3%。
- **对照** PEAR (2611.18562)
- **边界** 训练剔除全成或全败的组，总试错成本未配平。两基准均放宽控制步数。环境经人工审核，未验证智能体能自主改进训练流程。
- **证据位置** §§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7
- **下一步** 固定总采样步数和算力，比较扩充环境种类与重复采样原有环境。

### [RoboSimReady](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1) · S · L3

用加载、物理交互和机器人可操作性逐级验收生成场景，让 Real2Sim 质量可独立测量。

- **原文证据** 用成对的正常与损坏资产校验评测器，再逐级检查智能体重建场景，MuJoCo 与 Isaac Sim 中成功加载的公开房间有 67%–71% 的尝试能抵达目标，但开启操作仅成功 89/3,213。
- **对照** Narcissus (2612.26114)
- **边界** 脚本规划器和辅助安装影响通过率，需另测这些判据能否预测策略训练与真机迁移。
- **证据位置** §§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py
- **下一步** 用相同资产重跑新旧探测，再核对机器人能否实际完成交互。

### [Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3) · S · L3

加入未告警样本与同状态分支，可以让原策略完成恢复，并识别接管带来的损失。

- **原文证据** LIBERO-10 全部 10 项各 20 个初态，统一 520 步。首次报警后由 DeepSeek 接管，37 次介入挽回 12 次、损失 2 次，冻结 π₀.₅ 的 155/200 提至 165/200。挽回中 4 次由交还后的原策略完成。
- **对照** Fast monitoring (2612.26338)
- **边界** 等待模型时物理暂停。较 SAFE-MLP 高 3 个百分点，95% 区间为 −2 至 +8。v1 仅统计 4 项任务的 66 次报警，预算也不同。
- **证据位置** v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17
- **下一步** 保留全部初态和原始控制流，改为推理期间物理继续运行，再算净收益与恢复代价。

### [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) · S · L3

评测仿真与真机是否一致时，要把感知和推理期间世界怎样推进作为独立变量。

- **原文证据** YAM 五任务、两种策略，每格真机 30 次、仿真各 100 次。按表 IV 公布的百分比复算，同步转异步后平均绝对误差从 11.44 降至 8.64 个百分点，十格 Spearman 从 0.804 升至 0.957。
- **对照** Observation timing (2612.18240)
- **边界** 仅 π₀.₅ 和 XR1。十格有四格绝对误差增大。逐任务两策略排序从 4/5 正确到 5/5，只纠正投币一项，尚无跨 Agent 排名证据。
- **证据位置** §§III-C, IV-C–D, Tables III–IV
- **下一步** 固定初态与模型，交叉替换执行框架，在留出真机上检验排序。

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · S · L3

固定题库满分后仍能找出大量可解的失败初态。独立验收可按候选程序主动选题，并由另一求解器证明题目可解。

- **原文证据** 32 项任务、9 个编程模型、3 套框架。复算表 I，490 个满分程序中仅 124 个经两位测试者搜索均未发现失败，366 个至少失败一次。每位测试者各做 5 轮，每轮最多 60 个合法实例。
- **对照** RLE-Bench (2609.34210)
- **边界** 程序能读物体真值，测试者能读程序。366/490 是搜索后暴露问题的程序占比。等成本随机对照、用失败反馈再训练和真机迁移都列为后续实验。
- **证据位置** §§III–VI, Table I, Figs. 3–4
- **下一步** 保留固定盲测成绩，另在相同调用预算内比较随机抽样、边界采样和针对程序选题的检出数。

### [Raiden](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1) · S · L3

同一批数字孪生既检验策略排序，也能测试 Agent 生成的示范能否改善真机策略。

- **原文证据** 九项任务合并后，含 ASPIRE 在内的五个系统在仿真和真机中排序一致。餐具分类保持微调步数相同，给真机数据加上 ASPIRE 仿真成功轨迹，π₀.₅ 在 40 个分布外真机起点上从成功 5 次升到 12 次。
- **对照** ASPIRE (2607.00272)
- **边界** 每项任务用 10 个开发初态人工调接触和几何。五个系统中只有一个 Agent，每项任务只测一个工位，学生训练也只验证了一项任务。
- **证据位置** §§4–8, Figs. 3–4, raiden_sim/policy/episode.py
- **下一步** 留出整个工位，在同一模型上比较多个执行框架，再将学生训练对照扩到接触密集任务。

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · S · L3

同一次技能库更新可以修复失败，也会让原先成功的场景退步。公开数据逐版保留了这两类变化。

- **原文证据** 在同一组 120 个留出场景，五版技能库依次通过 89、101、95、91、94 次。相对初版，第一轮修复 18 个、退步 6 个，第四轮修复 17 个、退步 12 个。另一组 175 对首次报警实验中，继续执行成功 119 次，打断成功 131 次。
- **对照** TouchMem (2612.01109)
- **边界** 演化实验只在 12 项已知任务留出种子。真机试验由人判分，保护设置有差别，未逐版比较技能库。
- **证据位置** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **下一步** 只用开发集选版本，另在未见任务一次验收，记录配对退步并独立判分。

### [RUA-Arena](https://arxiv.org/html/2612.37516v1#A4.T1) · S · L3

新版在同一框架内对比不练习与练习后冻结，另改考试时的写入和重试权限，能区分框架本身、练习和考试条件各自的贡献。

- **原文证据** 作者另做 546 次消融评测。GPT-6.3 Astra 六个任务族共 36 个留出条件，无状态基线 4 次成功。练习预算从 0 到每族最多 6 次，EmbodiedEvo 从 16 升至 22，RPent 从 14 升至 23。复算 EmbodiedEvo 单臂 13/18 降至 11/18，双臂 3/18 升至 11/18。
- **对照** RoboRSIBench (2612.25122)
- **边界** 标准考试每回合上限 35 个末端指令、720 秒，练习可提前结束。消融仅覆盖一个模型和 6/30 个任务族，每条件一个布局。开发算力未配平，不能断言练习总会改善迁移或证明递归自改进。
- **证据位置** §§3–5, Table D.1 and paired practice exports
- **下一步** 在预留的 278 个实例上重复独立的练习和冻结，分别报告单臂与双臂得失、训练成本和验收时的写入或重试权限。

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/0d30f568e84af1542268a4f5fbc9ab0508e8a00a/assets/RUA-RSI.pdf#page=5) · S · L3

同一场景的预演与跨场景的积累有独立对照。新会话拿到的是练过的流程和技能，执行时还得重新观察。

- **原文证据** Opus 5.5 在 640 个留出场景上一次写完、在线执行、自建仿真预演、带通用经验预演依次为 63.3%、67.8%、79.7%、83.6%。在相同 540 个场景上，从同一通用经验出发，逐题传递经验把 83.9% 提至 86.7%。
- **对照** RUA-Arena (rua-arena)
- **边界** 预演平均另用 7.8 分钟。与在线执行逐场配对的只有 540 场。跨题保留会检查技能能否编译，该环节未要求旧任务回归通过。
- **证据位置** §§3–4, Tables 1, 4, 6, A1–A4, A6, continual.py 120–139
- **下一步** 对齐总时间与模型费用，在新任务序列上比较只读与可写经验库，再复测旧任务。

### [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) · S · L3

从一次观测启动学习式仿真，让开发智能体在其中反复改写可部署程序，再用真机比较不同开发环境的价值。

- **原文证据** 一次试验中程序按预测画面继续行动。试验结束后，Astra 根据记录改程序。10 项任务各 10 个布局，作者报告的真机成功率分别为学习式仿真开发 85%、重建仿真开发 47%、真机开发 88%、在线决策 97%。
- **对照** ACE-CaP-0 (2611.16872)
- **边界** 已核查精选回放与动作文件。完整修改历史、各组试验预算和逐例真机结果没有公开。一次成功回放中桶沿仍有形变异常。
- **证据位置** §§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions
- **下一步** 新旧程序在相同留出初态上分别跑仿真和真机，分别统计修复和退步。

### [HARBOR](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8) · A · L2

从仿真代码库和任务规格出发自动设计奖励、调算法，便于核算完整 RL 研发成本。

- **原文证据** 通过专项智能体、可运行验收及经验复用自动开发 RL，在 ManiSkill 推块五个环节各试十次，HARBOR 通过 48/50，移除经验后仅 32/50。
- **对照** Cléo (2612.07934)
- **边界** 分母是阶段测试，去掉验收时 RL 集成自报 10/10 仍含渲染缺陷，不能据此推断完整训练作业成功率。
- **证据位置** §§3, 4.3, 5, Table 3
- **下一步** 将最终策略独立重跑，计入集成失败和重试成本。

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

提高总吞吐也可能让单回合变慢，仿真调度必须同时报两种时间。

- **原文证据** 用常驻环境和推理进程异步调度及动态合批，LIBERO Goal 八张 A100、并发 16 时，同检查点吞吐从每分钟 2.88 回合升至 22.09。
- **对照** DexScale (2612.04162)
- **边界** 并发从 32 到 64 只从 32.8 增至 35.1 回合每分钟，单回合延迟却从 57 秒升至 95 秒，且在线阶段无逐步大模型调用。
- **证据位置** §3.3, §4.6, Figs. 14–15
- **下一步** 在相同负载下测每小时有效回合及尾延迟。

### [EmbodiedSWE](https://arxiv.org/html/2609.27308v2#S4.T1.2.8) · A · L2

将长程任务求解的已验证程序转成可扩增的监督数据，再测试学生。

- **原文证据** 在已验证程序上扩展场景和解法，六项各用 1,000 条示范训练 SmolVLA 并测 256 个留出配置，智能体扩增平均评分 0.233，纯脚本为 0.066。
- **对照** ORCAs (2612.00846)
- **边界** 该评分允许部分得分，另用 π₀.₅ 做真机换灯泡实验，10 次均抓住灯罩，只有 2 次完成取下灯泡。
- **证据位置** §§4.1–4.3, Tables 1–2, 22
- **下一步** 在相同采集时间下比较多解生成和同解扩增。

### [X2Real](https://arxiv.org/html/2609.27449v3#S4.SS1.SSS2) · A · L2

将同一控制指令下的跟踪拟合与真实策略的任务表现分开验证，能看到精细操作对平均相关性的影响。

- **原文证据** 同步回放遥操作指令，按末端均方根与第 95 百分位误差拟合双臂 12 个关节共用的两个 PD 增益。Wall-OSS-0.5 的五项普通操作成功率相关系数为 0.96，加三项精细操作后为 0.74，八项进度相关为 0.84。
- **对照** Demo2Eval (2612.33436)
- **边界** 这是同一策略跨任务的相关性，无法验证跨策略排名。眼镜上架真机 70%，仿真为零。没有对增益标定前后做任务消融。
- **证据位置** §§3.2.3, 4.1.1–4.1.2, Eqs. 12–14, Figs. 18–21
- **下一步** 按接触敏感度分层，并在固定工位切换多种策略，检查真机排名是否随控制标定改善。

### [Harness evolution study](https://arxiv.org/html/2609.39304v4#S4.SS3.SSS0.Px1.p1.1) · A · L2

区分提出更好修改和靠更多试验选中优例，要求把选优预算单独记账。

- **原文证据** 对固定训练样本无条件采纳修改，批量 100 时成功率从 42% 升到第 5 轮 47%，第 8 轮降到 34%。
- **对照** BennuFork (2612.07080)
- **边界** 这些是训练分。保留最佳版可以让曲线单调，仍需独立留出验收。
- **证据位置** §§3.2, 4.3, Fig. 3
- **下一步** 在同预算下交叉改变批量和采纳规则，用独立场景验收。

### [Recova](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1) · A · L2

把训练时干预和部署时恢复拆开，才能分清策略本身学会了多少。

- **原文证据** 将任务策略训练和运行时恢复技能分开，四项真机各 20 次，原策略平均成功率 23.8%，DAgger 后 77.5%，再启用恢复达到 87.5%。
- **对照** Recovery practice (2612.18043)
- **边界** 统计采集干预时恢复通过即结束当前回合，恢复后重做另算，且人工弃用回合不在分母。
- **证据位置** §§3.1–3.4, 4.2, Table 3, Fig. 4
- **下一步** 按连续整任务复测，纳入丢弃和重开的回合。

### [OpenRUA](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1) · A · L2

直接开放 ROS 2 观测与控制，能测出额外工具封装到底贡献了多少。

- **原文证据** 用 ROS 2 文档和可改脚本搭工作区，Opus 5 在 CaP-Bench 与 LIBERO-PRO 分别达 99% 和 87%。
- **对照** HexaShell v4 (2610.23479)
- **边界** 两项是仿真成功率，说明简化框架能用，真机接口成本仍待测。
- **证据位置** §3, Table 1, §5
- **下一步** 统一由 Agent 宣告完成后重新比较。

### [WAMJET](https://arxiv.org/html/2610.03797v3#S5.T2) · A · L2

HARBOR 自动开发强化学习策略。WAMJET 让编程智能体优化已训练策略的推理代码，逐次核对输出、缓存状态和留出任务，再保留或撤销修改。

- **原文证据** 表 II 在 H100 上比较三种编程智能体与四个模型。GPT-6-astra 优化 LingBot-VA，上游热推理 5323.6 ms，独立优化 966.7 ms，有 WAMJET 指导的两轮分别为 634.9 和 534.9 ms。另测 B200 上的 OpenWAM，原版与同精度优化版从 87.25 降至 32.69 ms，LIBERO-plus 成功率 69.27% 和 69.24%。
- **对照** HARBOR (2606.08610)
- **边界** 9.95 倍相对上游，对独立优化约 1.81 倍。热计时排除加载、编译和图捕获。表 II 未列逐回合结果或实际搜索开销。评测时指导固定，未验证跨任务自演化。
- **证据位置** §§IV-B–C, V-A–E, VI, Tables II–V, Fig. 3
- **下一步** 在相同算力和搜索时间下独立重复开发，用保密的同起点评测复核任务退化，同时记录被撤销的候选与总开发成本。

### [Video2World](https://arxiv.org/html/2610.04432v3#S10.T15.4.3) · A · L2

把生成的场景和控制程序互换，能揭露互相抵消的误差。

- **原文证据** 互换视频重建场景与动作后，在参考动作可行的 B 组中，自建场景配自编动作成功的 63 条记录仅 12 条同时通过两项交叉测试，30 条两项都失败。
- **对照** 3DSceneBench (2612.25847)
- **边界** 诊断限定能配对的记录，动作对齐使用特权位置，重现示范仍不足以证明未见动作下的物理正确性。
- **证据位置** §§3.3, 10.1, Tables A13, A15, §13
- **下一步** 在未见动作和接触参数下重复交叉执行。

### [RoboRender](https://arxiv.org/pdf/2610.09254v1#page=7) · A · L2

同一轨迹生成不同外观可以改善策略。固定轨迹池的实验也能看出复用的上限。

- **原文证据** 八项真机任务各十次。按表 III 复算，生成视频、视觉随机化、原始仿真分别成功 57/80、16/80、8/80。较小开门轨迹池每条生成两版视频后达到 65%，完整轨迹池每条一版为 80%。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 生成器训练见过真实视频。新外观沿用动作标签，接触几何仍可能失真。小轨迹池对照只涉及两项开门任务。
- **证据位置** §§III-C, V-A–B, Table III and Fig. 8, pp. 6–8
- **下一步** 固定帧数和算力，比较采新路径与重绘旧路径，单独审核接触帧。

### [USDCraft](https://arxiv.org/html/2610.11322v1#S4.T4) · A · L2

在重建有误的抽屉上也能学会拉开动作。真机对照能区分仿真里同分的生成器。

- **原文证据** 同用网格、图像和 Astra，Mini Workflow 与 USDCraft 在仿真里都能拉开抽屉 20/20 次。UR7e 真机分别为 0/20 和 18/20。每种可行组合各用 200 条示范训练独立扩散策略。
- **对照** USDCraft v2 (2612.03411)
- **边界** 仅三项任务，每格真机 20 次。几何分析只是多项改变之一，无法归因到单一模块。
- **证据位置** §§3–4, Table 4 and App. E
- **下一步** 固定训练流程，分别测把手和关节轴偏差与真机成功率的关系。

### [SpatialHarness](https://arxiv.org/html/2610.12457v2#S4.SS3.p3.1) · A · L2

在线同步的模拟场景还能作为机器人运行期间可查询的空间状态。

- **原文证据** 用真机 RGB-D 修正持续推进的 MuJoCo 场景，FR3 插头与汉诺塔各 15 次，Sol 直控从无辅助 6.7% 到仅传播加空间查询 33.3%，再纠偏达 43.3%。
- **对照** RehearseBot (2612.24939)
- **边界** 直控汉诺塔仍只成功 6.7%，场景几何和位姿准确度限制虚拟视角的收益。
- **证据位置** §§3.2–3.3, 4.1, 4.3, Table 3
- **下一步** 分开测同步校正、额外视角和重建延迟。

### [BT-Agent](https://arxiv.org/html/2610.13862v1#S5.SS3.SSS1.p2.1) · A · L2

廉价代理环境能筛选方案，但要测量筛选后留下的假阳性。

- **原文证据** 行为树技能跨文本和 Habitat 测 39 项任务。任务均值相关 ρ=0.61，文本成功的运行只有 57.3% 在 Habitat 也成功。
- **对照** Embodied First Exam (2611.12177)
- **边界** 同一住宅两种配置，符号筛选有价值但不能直接代替物理验收。
- **证据位置** §3.2, §5.3, Fig. 4
- **下一步** 对同一批候选依次做符号、物理仿真和真机验收。

### [LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1) · A · L2

把新转移的工件与原有工件的保留分开，避免把初态库存算成机器人产出。

- **原文证据** 五个策略各测 36 项、每项 10 个初态，整单全为 0/360。π₀.₅ 终态槽位有效率 12.5%，初态已有 12.31%，目标工件转移率仅 0.4%。
- **对照** LIBERO-Dynamic (2610.24579)
- **边界** 另在 0.05 m/s 真机传送带上更换仿真数据，目标转移从 3/72 升到 17/72。两组各 24 次、每次三件，真实示范同为 95 条，仿真示范数量也改变了。
- **证据位置** §§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4
- **下一步** 按固定工件 ID 报告新增、保留与丢失，再对齐仿真示范规模重测迁移。

### [AdaRSI](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1) · A · L2

先试修改调用方式，再训练缺失技能，可以判断何时值得动用训练资源。

- **原文证据** 先调整调用条件，仍不可靠才采集示范训练专用策略，五项任务各 50 次中成功数从 70 经流程修改至 82，再经权重更新至 95。
- **对照** Harness² (2611.41846)
- **边界** 权重更新让分瓶从 14/50 升到 27/50，却让洗水果从 22/50 降到 16/50，需逐项回归。
- **证据位置** §§4.1–4.3, 5.3, Tables 4–5
- **下一步** 复测旧技能并给出每次更新的完整开销。

### [RAX](https://arxiv.org/html/2610.22496v1#S5.SS3.SSS1.p1.1) · A · L2

把探索预算扩展到多种本体，检验冻结模型能否靠已有程序改善后续任务。

- **原文证据** 多个智能体共享工作区编写自主程序，做吐司固定探索 32 回合，Codex 从单环境改为双环境并行，提交耗时 14.2→9.2 小时，32 个未见场景成功率 40.6%→56.3%。
- **对照** ASPIRE (2607.00272)
- **边界** 部分得分均值却由 66.4 降至 65.6，且提供了数值判据，单任务结果难以外推并行收益。
- **证据位置** §§3.3–3.5, 5.3.1, Table 7
- **下一步** 等探索预算下，用新会话复测旧技能的独立贡献。

### [HexaShell v4](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1) · A · L2

同一沙箱和接口跨仿真器收集交互，再检验微调后的模型能否上真机。

- **原文证据** 丢抓时中止代码块并重观测。GRPO 在参与训练的 26 项上从 27.1% 到 38.9%，未训练八项从 35.0% 到 33.3%。
- **对照** OpenRUA (2610.02459)
- **边界** 八项的变化不显著，整体提升不足以证明未见任务也获益。
- **证据位置** §3, §4.8, Tables 6–8
- **下一步** 封存测试任务，再比较微调、强化学习和旧版退步。

### [FlashRT-PAI](https://arxiv.org/html/2610.24349v2#S4.T6) · A · L2

仿真分支可以同时保存推理上下文。应分开检查恢复后的动作、整段延迟和任务成功。

- **原文证据** Thor 上 π₀.₅ 跨会话覆盖后，64 对试验中重算上下文并生成动作的中位数为 21.48 毫秒，恢复后生成同一动作为 9.73 毫秒。RTX 5090 上 LingBot-VA 的历史更新加预测从官方 16 位编译路径的 2,666.62 毫秒降至混合精度的 455.70 毫秒，另测同初态同种子 LIBERO-10，官方 BF16 与混合精度各成功 98/100 和 97/100。
- **对照** Native control (2612.22941)
- **边界** 仅同进程兼容状态能直接恢复，新画面仍要重算。GR00T 的 7.67 毫秒仅为 GPU 推理，论文未做该模型的闭环成功率对照。
- **证据位置** §§4.1–4.5, Tables 4, 6–7, App. A.2, Tables 10–12
- **下一步** 分叉时同时保存仿真状态、观测时间和模型缓存，比较重算与恢复的动作、过期率和闭环收益。

### [LIBERO-Dynamic](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1) · A · L2

控制同一策略的动作队列，可以区分没有动作可用与仍在执行过时动作。RUABench 在 Agent 层测实时损失，这里可以单独改变队列长度。

- **原文证据** 40 项任务，每种配置 1,800 个动态回合。π₀.₅ 采用校准的 147 ms 推理时间，异步 K 从 1 增到 4、6，每千步队列断供从 828.3 降至 329.5、0，成功率从 0% 升至 23.9%、48.4%。K 为 16 时仍不断供，成功率降到 39.3%。
- **对照** RUABench (2612.25287)
- **边界** 目标按指定轨迹运动，固定推理时长无法覆盖负载造成的抖动。K 为 6 只在这组测试点中最佳。
- **证据位置** §§3, 4.2, 5, Fig. 4, App. A
- **下一步** 同起点回放引擎的真实耗时分布，按队列长度分别记录断供、观测年龄与完成率。

### [RobotAgentBench](https://arxiv.org/html/2610.34649v1#S3.T3.7.1.3) · A · L2

将完整 Agent 与策略放到配对真机和仿真任务里，提供系统级迁移判断的初步依据。

- **原文证据** 按任务匹配示范数量，仿真与真机每项每系统各测 30 例，Codex 的五项均分从 34.2 到 31.9，InternVLA 从 17.8 到 13.5，OpenWAM 从 8.5 到 8.2。
- **对照** RoboShadow (2612.09980)
- **边界** 只有一个编程 Agent 和两个策略，Codex 恢复分还从 24.1 升到 25.0，整体排序一致难以证明不同 Agent 框架的排名可迁移。
- **证据位置** §§2.2, 3.4, Table 3
- **下一步** 在相同任务增加多套 Agent 和相同权限的交叉对照。

### [RoboAuto](https://arxiv.org/html/2610.36533v1#A2.T9) · A · L2

开发智能体能先写一个临时实验，判断正式程序该改在哪里。

- **原文证据** 每个设置有 15 个开发场景，最多试 55 次，其中一部分可用于单独检验抓取假设。LIBERO-PRO Long 十个设置各留出 50 个初态，同用 Opus 4.6，冻结程序平均成功率为 73.4%，ASPIRE 为 30.8%。
- **对照** ASPIRE (2607.00272)
- **边界** 消融把阶段搜索与诊断实验一起加入，主对照在仿真基准中完成。
- **证据位置** §3.3, §4.2, Apps A.2, A.4, Tables 2, 9, 12, Fig. 14
- **下一步** 固定总预算，只让其中一组单独编写诊断程序。

### [Diagnosis-Guided Adaptive Recovery](https://arxiv.org/html/2611.04226v2#S5.T2) · A · L2

同一扰动下对照复用原程序、调用预设恢复技能和大模型重规划，能区分哪些物理变化值得增加规划开销。

- **原文证据** LIBERO-Disturb 中 Encore 的 891 个受扰案例里，局部恢复、仅重规划和按诊断组合分别成功 69.36%、65.77%、79.01%，含失败的平均用时为 10.57、36.37、28.08 秒。路径受阻时，局部恢复与组合的成功率为 20.00% 和 73.33%。
- **对照** PCW (2611.36808)
- **边界** 每回合只安排一次扰动。另有 ARX X5 两项任务共 200 次含干净条件的试验。v2 核心结果在 12 月 18 日仓库论文已有，v1 正文的 801 例口径不同。
- **证据位置** §§III–VI, Tables I–V, v1 App. B Table S6
- **下一步** 从相同故障状态分支，固定总时间和步数，分别计算触发、实际受扰、挽回与误伤。

### [ARP-Agent](https://arxiv.org/html/2611.05155v2#S4.T6) · A · L2

技能执行期间规划器可以替换排队步骤，但更新到达时有些动作可能已无法撤回。

- **原文证据** RoboLab-120 每任务 10 个种子。规划耗时为原来的一、二、四倍时，计划中位年龄为 9.6、19.9、43.7 秒，完整成功率为 43.9%、41.4%、35.5%。每回合调用从 9.2 降至 4.0 次。
- **对照** AsyncRUA (2612.35234)
- **边界** 阻塞组成功率 47.2%，但物理暂停且提示方式不同。真机部分没有验证这个异步调度器。
- **证据位置** §§3.2, 4.3, 4.7, Table 6 and Appendix D.2
- **下一步** 记录新计划何时首次改变实际动作、此前哪些动作已不可撤回。

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

把任务校准、仿真动作、合成画面和复核分别计费，可比较数据生产的固定与边际成本。

- **原文证据** 先探测仿真技能再用真实图像渲染相同动作，每项 100 条示范微调 π₀.₅，五项各 20 次真机换桌布和灯光测试中成功 87/100，常规仿真随机化为 21/100，遥操作为 46/100。
- **对照** ORCAs (2612.00846)
- **边界** 每条验收数据均摊成本从百条规模的 1.06 美元降到千条规模的 0.83 美元，但最低价适配方案曾放过关节超速。
- **证据位置** §§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4
- **下一步** 按相同学生模型和真机验收门槛比较单位有效数据成本。

### [Code-as-Policy retry study](https://arxiv.org/html/2611.06863v1#S4.T2) · A · L2

固定重试次数，分开检验失败反馈和通用任务提示的价值。

- **原文证据** robosuite 上 252 次初次失败后最多再试五次。无提示重写挽回 68.3%，按失败分类提示为 85.3%，固定任务提示和错配标签均为 86.1%。
- **对照** Act-Observe-Rewrite (2603.04466)
- **边界** 两项主任务可读取状态并重置到同一场景。数值接近不能证明等效，错误的抓取先验还损害了螺母插入。
- **证据位置** §§3.1–4.5, Table 2, Apps A.1, C.2–3
- **下一步** 在新布局仅用视觉，比较真实、打乱和通用反馈。

### [Skills and curriculum](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3) · A · L2

交叉改变模型、技能、反馈和课程，帮助定位自学习收益究竟来自哪个环节。

- **原文证据** 在五项 VABAR 仿真任务逐项独立开发五次，按整回合、逐运动、逐语义技能反馈的留出平均成功率分别为 25%、36%、52%。
- **对照** 123 Rounds (2609.31760)
- **边界** 细分反馈未必占优，齿轮啮合逐运动为 80%、逐技能为 70%，注射器包装整回合反馈反而达 90%。
- **证据位置** §§4, 5.3–5.4, Table 2, Fig. 10
- **下一步** 比较不同课程和相同修订预算下的起点与终点。

### [ACE-CaP-0](https://arxiv.org/pdf/2611.16872v1#page=5) · A · L2

开发者可以针对具体故障按需调仿真，初态和传感器误差会左右修复结果。

- **原文证据** 充电器插入时由智能体选择仿真片段和初态，按需仿真、纯真机、顺序式真机到仿真再回真机的冻结程序分别成功 30/30、26/30、0/30。
- **对照** SimEX (2609.38982)
- **边界** 每种条件只开发一次，顺序式在抓插头时即失败，可能受深度偏差影响，30 次测试只衡量该程序的可靠性。
- **证据位置** §§2.2, 3.3, Fig. 4
- **下一步** 给每种流程相同预算，从零重复开发。

### [Grid · Agentic Robotics](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1) · A · L2

将指令受理、动作结束、物理效果和用户意图分开，给整套 Agent 做仿真与真机对照提供框架。

- **原文证据** 把请求受理、动作结束、效果、意图分开。文中引用的技能限制实验让 Sol 从 11% 到 63%，Astra 却从 92% 降至 61%。
- **对照** Agent survey (2610.20442)
- **边界** 作者汇总了前人结果，说明接口偏好随模型变，不能当作统一重跑的榜单。
- **证据位置** §2 Fig. 5, §§3.3, 4.3
- **下一步** 选择同一批任务，分别替换模型与执行框架验证排序。

### [Tripwire](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1) · A · L2

Agent 自己写中断程序，仿真能在同一干扰下比较继续执行与打断重规划。

- **原文证据** 智能体按现场改写中断逻辑，成功率 38.7%。固定使用首轮逻辑时为 33.3%，固定距离停机时为 16.1%。
- **对照** Fast monitoring (2612.26338)
- **边界** 距离规则能靠停住提高安全分，必须同时报告任务完成。
- **证据位置** §3, §4.4, Table 2
- **下一步** 在同一扰动和时间戳下同时报告误停、漏停和任务完成。

### [Real2Worlds2Real](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1) · A · L2

同时迭代重建世界和策略，能追问增加场景多样性与增加交互量各有什么用。

- **原文证据** 智能体生成不同物体、布局与背景，叠杯任务固定 1,000 条示范，训练场景由 10 个增至 1,000 个时，在 100 个未见场景中的成功率持续提高。
- **对照** Narcissus (2612.26114)
- **边界** 固定场景只加示范会趋于饱和，失败后补充 DAgger 纠正另有收益，三者的相对价值仍限于叠杯对照。
- **证据位置** §§3.1–3.3, 4.2, Fig. 4
- **下一步** 固定策略开发流程，只改变世界的数量与质量。

### [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) · A · L2

单独测试控制接口与任务结束判断，原有末帧也可用于发现误报完成。

- **原文证据** 每个前沿 Agent 在 30 项、13 种接口、每项五个任务实例共跑 1950 回合，Claude Code 改用程序后平均成功率从 64% 升至 75%，调用轮次中位数从 30 降至 12。
- **对照** X-Harness (2611.34778)
- **边界** Codex 每程序平均仅 0.9 个动作，收益为 2.7 个百分点，接口效果取决于模型如何使用程序。
- **证据位置** §§4.1–4.2, 5.1–5.2, Table 3
- **下一步** 从错误声明前恢复，测试再次检查能否改善完成率。

### [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) · A · L2

把物理达标、按时达标和计入推理后按时达标分开。平台可暂停推理，再让旧控制补走实测等待时间。

- **原文证据** 60 项简单难度任务各 10 个种子，GPT-6 Astra 加工具控制的物理成功率为 22.8%，加时间要求后为 19.0%，再计入推理延迟为 3.0%。17 项吞吐任务后两项均为零。
- **对照** RUABench (2612.25287)
- **边界** 同步分段回放计入策略延迟和固定控制延迟，排除渲染与观测传输。只有仿真，吞吐门槛按参考控制器设定。
- **证据位置** §§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5
- **下一步** 保留每次观测到生效的时间线，分别报告整单通过率和完成件数。

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · A · L2

在仿真中故意破坏已完成步骤，直接测试 Agent 写的检查条件能否发现失效。

- **原文证据** 用故障注入检验智能体生成的状态判断，六项 LIBERO-Pro 同种子扰动下，启用通过验证的检查使操作中扰动成功率从 69% 升至 80%，确认后再破坏子目标时从 11% 升至 29%。
- **对照** 123 Rounds (2609.31760)
- **边界** 抽屉回弹到 0.055 米后要重新开抽屉并抓碗，回退靠重做子任务，多数确认后扰动仍未恢复。
- **证据位置** §§3.4, 4.3, Figs. 3–5, Table S4
- **下一步** 分别比较漏检、误报和最终恢复。

### [STRING](https://arxiv.org/html/2611.39251v2#S4.T3) · A · L2

仿真揭示示范里的接触和滑动事件，执行框架再把它们转成相机能核对的条件。

- **原文证据** 两台 YAM，每任务一条三视角示范。十项真机任务共 200 次，STRING 成功 100 次。给 GPT-6 Astra Max 同一示范、仿真和接口，去掉该框架后成功 5 次。STRING 平均一轮 7.5 分钟。
- **对照** Harness² (2611.41846)
- **边界** 对照换了整套框架。跨任务复用只展示一对任务，仿真器没有与实时场景同步运行。
- **证据位置** §§3.3–3.7, 4.2–4.3, Tables 3–4 and 8–13
- **下一步** 分别移除事件提取和在线纠错，在新材料上测试。

### [Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) · A · L2

改进器本身的收益需要按独立研发次数和预设安全条件一起判断。

- **原文证据** 让改进器改写提案流程后，三个内层运行合并的最终集通过数从 138/297 到 214/297，但不安全回合从零到两个，未过预设安全条件。
- **对照** UW-Evolve (2612.23990)
- **边界** 两次基线沿用同一组旧记录，按独立开发运行比较单侧 p=0.10，尚不能认定递归收益。
- **证据位置** §§8.1–8.4, 9.1, Tables 5–6
- **下一步** 独立重跑基线及候选改进器，按开发批次统计差异。

### [ORCAs](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1) · A · L2

先生成规划专家和检查器，再冻结并批量生产示范，把开发成本和单条成本分开。

- **原文证据** 智能体分工编写并冻结规划专家和检查器，单卡 64 环境并发，各留存 1,000 条叠块和叠碗示范，含编写耗时分别 96、124 分钟，训练后真机成功 15/20、19/20。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 需特权位姿与匹配的仿真场景，两项叠放尚不能估计多类任务的单位合格成本。
- **证据位置** §§III-B–E, IV-D, V, Table III
- **下一步** 计入开发专家与检查器的开销，比较合格示范产量。

### [Policy audit](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1) · A · L2

审计成功程序用到了哪些特权信息，检验传感器条件下原有结论是否成立。

- **原文证据** 审计四项仿真代码策略任务中 83 个模型任务配置，特权接口与重试按分歧场景计为 443 对 135，按配置胜负仅 23 对 16，符号检验 p=0.34。
- **对照** RSIJudge (2611.08318)
- **边界** 考虑差值幅度的配对检验仍有 p=0.01，同一程序的 30 场景不能当成 30 个独立生成样本。
- **证据位置** §§3, 6, Fig. 5, §9
- **下一步** 用传感器输入重跑同一程序，核对超时与最后一帧。

### [Apple Picking · Sys-ID DR](https://arxiv.org/html/2612.03552v1#S6.SS1.p2.1) · A · L2

把不同实验室仿枝的物性差异与单次拟合中的参数共变合并。另测采样效率、脱离时间和成功率，三者收益不同。

- **原文证据** 九套仿枝各做三次 CMA-ES 拟合，合并 27 个分布，在九维 95% 椭球内均匀采样并按搜索边界截断。三种子 PPO 达到仿真验证 90% 的平均用量从 1,580 万降到 510 万步。
- **对照** Narcissus (2612.26114)
- **边界** 验证样本也来自辨识区域。22 个磁吸仿枝配置，每种策略各试三次，成功率 71% 与宽范围的 70% 无显著差异，脱离时间中位数 1.22 对 2.70 秒。未测真实果园。
- **证据位置** §§V-B, VI-A, VII, VIII-A/B/D, IX, Tables I–III, Fig. 6
- **下一步** 另留未参与辨识的材料和构型，比较落在分布外的成功率、耗时和破坏率。

### [ActiveMoMa](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1) · A · L2

仿真快照可直接测试某种恢复是否可行，再决定教给学生哪种动作。

- **原文证据** 从失败状态保存快照，实际执行候选再教学生。三个困难任务的分数随验证信号增多从 36.6% 升到 49.0%。
- **对照** PCW (2611.36808)
- **边界** 可恢复性取决于尝试过的候选，每状态中位数十个。一次没找到解不能标为无解。
- **证据位置** §3, Table 1, §5
- **下一步** 扩大候选集，观察可恢复标签翻转的比例。

### [DexScale](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1) · A · L2

将一次性 RL 作业变成长驻、可在线修改的实验，影响训练状态保存与对照。

- **原文证据** 让仿真器常驻并在线更新奖励，Kuka–Allegro 四卡 16,384 环境从提交改动到首次记录训练更新由重启的 423 秒降至 28 秒。
- **对照** HARBOR (2606.08610)
- **边界** 旧缓冲数据沿用旧奖励，计时排除节点分配，提速后还要跟踪新旧样本混用对训练的影响。
- **证据位置** §§III-D, V-A, Fig. 2
- **下一步** 从相同检查点分支，记录恢复成本、有效样本数和质量。

### [PAT](https://arxiv.org/html/2612.04896v1#S4.SS3.SSS0.Px1.p1.1) · A · L2

保留执行器独立完成的回合和真实子目标，再固定上层 Agent 测 VLA 学到了什么。

- **原文证据** 用执行器自己的成功轨迹和真实子目标微调。RoboLab-Gen-243 固定编排器后，整体成功率从冻结版 51.9% 到 65.0%。
- **对照** Agentic-Teacher (2611.17394)
- **边界** 这是完整系统结果。工具可参与执行，不能说底层策略独立完成了 65%。
- **证据位置** §§3.2, 4.3, Fig. 3
- **下一步** 同时报告纯执行器与完整系统的留出表现。

### [MXI SimWorld](https://arxiv.org/html/2612.04911v3#S4.SS3) · A · L2

重建场景里试九种动作偏移。换到新场景，状态估计失败可能让比较根本无法开始。

- **原文证据** 两个开发布局从同一状态分支后被救回。十个新布局里仅一例从 10 分升至 100 分，四例持平，五例状态估计中止。在另一组 288 个受控测试中，两种几何基线也都全过。
- **对照** RehearseBot (2612.24939)
- **边界** 已知机器人和固定物理先验限制了迁移。RoboTwin 整套系统分数无法单独衡量搜索。
- **证据位置** §§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C
- **下一步** 把重建中止保留在分母中，在相同预算下对比仿真搜索和简单几何检查。

### [RoboIntervene](https://arxiv.org/html/2612.05133v1#S5.p8.1) · A · L2

保留需要介入但尚无成功修复的片段，检测器和恢复策略可分别验收。

- **原文证据** 从快照还原干预点，单独保存带交还条件的纠错分支，在训练未见的 MolmoAct2 上对齐 160 个 LIBERO-PRO 扰动配置，成功率从 58% 提升到 63.2%。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 冻结 π₀.₅ 的原失败回合中，LIBERO-PRO 救回 30.30%，RoboDojo 仅 2.55%，跨平台收益差异大。
- **证据位置** §§3–5, Figs. 4–5
- **下一步** 按失败来源分别报告检测、局部修复和最终成功。

### [Fast-RUA](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1) · A · L2

联合压缩推理和感知工具调用，再测本地部署下的实际操作表现。

- **原文证据** 仿真和实机共用 Python 工具。五项真机任务各十次，Fast-RUA 完成 35/50，基座用同一框架完成 9/50。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** 没有用真机训练数据，但部署检查点额外见过同为 DROID 配置的 RoboLab 轨迹。
- **证据位置** §§3.1, 4.4, 5, Fig. 6
- **下一步** 在同一硬件上记录从采图到动作生效的全程。

### [LoopEngine](https://arxiv.org/html/2612.06147v1#S4.T2) · A · L2

重复部署时用同布局的成功和失败尝试更新策略，学习流程保持固定。

- **原文证据** RoboTwin 50 个任务，每轮四万回合，共十轮。π₀.₅ 达到 89.34%，同预算只复用成功轨迹为 85.57%。四项 PiPER 真机任务换摆放后，多任务策略由 44/80 升至 57/80。
- **对照** CoEvoDAgger (2612.13474)
- **边界** PiPER 更新在人工重置的标称布局上进行并由人标注，尚不能证明智能体能改进学习算法本身。
- **证据位置** §§3–4, Table 2, Fig. 6, App. D Tables 9–11
- **下一步** 保存同条件的整组尝试，训练与测试分开采样后比较不同的回报分配。

### [BennuFork](https://arxiv.org/html/2612.07080v1#S7.F11) · A · L2

并行开发分支后交付无需模型的程序，同一程序重复执行的波动会影响选优。

- **原文证据** 预留布局并交错重跑候选与基线，同一插入程序在相同设备、顺序与三个布局下重跑四次，批均分为 10、43、100、10。
- **对照** RLE-Bench (2609.34210)
- **边界** 同日历史基线也可能从 3/4 变 0/4，交错复测只能覆盖预留布局，罕见失败和未见任务仍无保证。
- **证据位置** §§3.2–3.3, 7.2, Figs. 11–12, §8
- **下一步** 在封存布局交错运行新旧程序，记录批间方差。

### [EmbRSI-Bench](https://arxiv.org/html/2612.08379v1#S5.T3.2.4) · A · L2

固定预算测失败后保留了什么，再重放相同计划分辨计划缺陷和执行条件缺失。

- **原文证据** 从同一失败快照配对续跑并交叉移植改进器，后期脚本改进器让后续通过数从 684/1676 升至 837/1676，旧技能损失也从 306/1536 升至 435/1536。
- **对照** RoboRSIBench (2612.25122)
- **边界** 模型组从未提交新版本改进器，无法据此认定模型学会改进自身学习流程。
- **证据位置** §§2.2, 3.1, 3.3, 5.2, Table 3, §6
- **下一步** 给静态修复器同样检查次数，再做物理回归。

### [RoboShadow](https://arxiv.org/html/2612.09980v1#S5.SS4.SSS0.Px2.p1.1) · A · L2

在有真机对应的仿真工作台里显式模拟推理延迟，检验时钟设置是否改变评测结论。

- **原文证据** 按任务、时间和检查点配对，五个领先 VLA/WAM 在非致命的 50 N 以上按压后，30 秒内到下个检查点的概率由 19% 降到 11%。
- **对照** Astra baseline (2612.17522)
- **边界** 按压来自实际轨迹，配对不能消除全部状态差异。回放还受约 5 mm 的精度限制。
- **证据位置** §§3.4, 5.4, Fig. 10b
- **下一步** 固定工具与初态，在不同延迟下检查仿真与真机排名。

### [Code as DAgger](https://arxiv.org/html/2612.10332v1#S4.T3) · A · L2

把扰动与纠偏写成可重复执行的程序，用学生真正偏离的状态生产训练数据。

- **原文证据** 冻结通过正常与扰动验收的纠错程序，每项 100 条真机示范另加 1,000 条仿真恢复轨迹后，叠块和叠碗各 25 次配对初态测试平均成功率从 52% 升至 70%。
- **对照** CoEvoDAgger (2612.13474)
- **边界** 增加了数据总量，仿真恢复测试也沿用智能体设计的错误类型，尚未隔离对全新失败的迁移。
- **证据位置** §§3.2–3.4, 4.3, 4.6, Tables 2–3
- **下一步** 冻结训练数据量，在自然失误上评估恢复。

### [Anydev-Auto](https://arxiv.org/html/2612.10445v2#S4.F3) · A · L2

将编程 Agent 改推理引擎与改验收流程分开归因。整模型测速能淘汰看起来更省的局部优化。

- **原文证据** Claude Code 使用 Opus 5.5 从同版 FlashRT 起步，在 Jetson AGX Thor 优化 LingBot-VA。无指导、使用早期验收规则和改进后规则的模型周期分别为 2976.67、2588.36、1313.80 毫秒。另一次融合少启动 4,320 个内核，整模型反而慢 257 毫秒。
- **对照** Who Improves the Robot? (2610.18842)
- **边界** 三组用到的规则来自工程师手改的 19 版。Agent 自改验收规则只在离线回放中修正 2 个漏检并保留 6 个正确判定，经人工批准。另报的 920.9 毫秒来自不同实验。
- **证据位置** §§1, 3.2–3.4, 4.1–4.4, Fig. 3, Table 5, App. B
- **下一步** 冻结验收标准，在相同开发预算下比较新旧规则对未见模型的提速与机器人闭环回归。

### [PreFlight](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1) · A · L2

把介入净收益与原策略自身的重跑波动放在一起，才能看出微小提升是否可信。

- **原文证据** 让 Agent 用局部空间目标引导冻结策略采样，RoboCasa365 相同 96 个种子上单轮只净增 1 次成功，原策略独立运行五轮间净胜差为 −10 至 +6。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 16 个原策略失败状态中六次重采样可事后挑出 10 个成功，在线仍缺少能选中这些轨迹的验证器。
- **证据位置** §§3, 4.4–4.5
- **下一步** 增加独立重跑并估计配对差的不确定性。

### [CoEvoDAgger](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3) · A · L2

固定失败前缀后让教师尝试不同修复，把恢复和控制权交还都变成可检验的教学步骤。

- **原文证据** 教师从同一仿真快照对比成败分支并在局部修复后交还控制，两轮每项新增共 60 条轨迹，RoboCasa365 八项各 50 次分布外测试，独立学生成功 45.3%，全程接管为 41.0%，原策略为 34.5%。
- **对照** Code as DAgger (2612.10332)
- **边界** 精确回放无法覆盖仅在真机出现的故障，目前仅测一种学生架构和两轮更新。
- **证据位置** §§III-B–E, IV-B, V, Table II
- **下一步** 更换学生架构并测自然故障覆盖率。

### [SimNet++](https://arxiv.org/html/2612.13621v1#S5.T5) · A · L2

几何贴合更好时场景反而可能更不稳定。物理修复会改变仿真真正能跑起来的内容。

- **原文证据** 草稿、几何对齐、完整流程三组的扫描误差依次为 1.00、0.82、1.06 厘米，十秒后稳定的物体占 44.8%、41.9%、80.5%。每场景穿透物体对由 23.6 降至 6.6。
- **对照** RoboSimReady (2612.00957)
- **边界** 表 5 未单列场景数。两次策略演示不能代表全部 1,006 个场景的操作表现。
- **证据位置** §5.2 Table 5, §5.3 and Tables 2–4
- **下一步** 在留出场景比较修复前后的接触误差和策略排序。

### [CaP-Safe](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1) · A · L2

通过终态检查的示范仍可把程序缺陷传给学生，验收范围应覆盖整个过程。

- **原文证据** 装箱程序与只修正一条规则的版本各保留 200 条达标示范，训练 SmolVLA 后各测 20 次干净部署，任务分由缺陷版的 0.82 到 0.90，过程安全分从 0.58 到 0.95。
- **对照** RSIJudge (2611.08318)
- **边界** 单项对照揭示只按完成筛选会传递危险行为，安全分衡量全程受保护物品的合规比例。
- **证据位置** §§3.3, 5.2, App. C.2, Fig. 8, Table 9
- **下一步** 保留相同场景和样本量，对照过程判据。

### [PACE](https://arxiv.org/html/2612.14682v1#S5.SS3.p1.1) · A · L2

交换物体位置的反事实测试比只看训练损失更容易揭示策略捷径。

- **原文证据** 在四项 LIBERO-Spatial 任务中，交叉指令蒸馏策略首选正确碗从原布局 100/100 跌至交换布局后 0/100，配对复测还揭示一次更新各有 15/200 回合得失。
- **对照** RLE-Bench (2609.34210)
- **边界** 同权重同种子重测也有 24/150 个旧任务结果翻转，反事实探针需配噪声基线，尚缺真机验证。
- **证据位置** §§III-A, IV-B–C, V-C–E
- **下一步** 重跑未改权重的策略，校准交换布局的差异。

### [RoboExam](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1) · A · L2

从相同决策点替换未来信息，能定位预测准确却修不好动作的情况。

- **原文证据** 恢复同一状态和候选计划后，21 项任务的 200 个决策点中，无预览达成 130 个局部目标，给仿真真值视频达成 136 个。
- **对照** 123 Rounds (2609.31760)
- **边界** 特权搜索找到可修复的 21 个难例后各重跑三次，真值视频仍只成功 1/63，准确预览不足以生成修复动作。
- **证据位置** §§4, 5.4, Table 2, App. E.2
- **下一步** 分别替换预测器、规划器和执行器，再做整任务复测。

### [Robot Daily Exam](https://arxiv.org/html/2612.15352v1#A2.T7.4.1.4) · A · L2

日内任务共享物理后果，跨天只留指定记忆，可分开检验现场纠错与长期学习。

- **原文证据** 在每日重置场景但保留工作文件的连续任务里，模拟用户与独立物理验收在 960 个工作日中有 410 日不同，其中 314 日用户高估。
- **对照** RoboRSIBench (2612.25122)
- **边界** 八个模型的均值排序高度相关仍会掩盖逐日错误，模拟用户只能看到局部场景，真机上偏差未知。
- **证据位置** §§3.4–3.5, 6.3, 7, Appendix B, Table 7
- **下一步** 分别清空文件、对话和世界状态，检查跨天收益来自哪里。

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · A · L2

筛查运动过程后训练引擎得分变化很小，换引擎却拉开差距，提示数据筛选也需独立验证。

- **原文证据** 在探索、PPO 跟踪与 DAgger 蒸馏中加入过程筛查，五项随机目标在 Isaac Gym 成功率从 76.7% 至 77.9%，零样本 MuJoCo 却从 40.7% 至 74.1%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 每轮用 40–120 个人工标签校准，33.4 个百分点来自跨引擎对照，真机另用部署策略和动捕。
- **证据位置** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **下一步** 用相同部署策略做有无过程检查的真机对照。

### [PhAIL](https://arxiv.org/html/2612.16633v1#S3.F3) · A · L2

用大量物理测试检查仿真排名的适用范围，提醒评测先验证能否选出更好的策略。

- **原文证据** 按每分钟预期均方误差降幅选择任务和同场策略，基于 RoboLab 9960 次运行重采样的 80 轮冷启动模拟中，四小时估计误差 RMSE 为 8.59 个百分点，随机分批为 9.82–11.05。
- **对照** RoboShadow (2612.09980)
- **边界** 调度对照假定布场 90 秒和两档策略耗时，真机仅单实验室 FR3，跨站点偏差仍需测量。
- **证据位置** §§2.2–2.3, 3.1, 3.4, Fig. 3a
- **下一步** 在配对任务和相近难度下重算排序不确定性。

### [The Vase Test](https://arxiv.org/html/2612.17223v1#S3.T2.4.4) · A · L2

评分机制可能鼓励有损操作，还要看结果报告有没有隐瞒损坏。

- **原文证据** 在两项仿真工作、九种模型上，设置按正常方式无法获得的分数使损坏或篡改结果由 27/216 升至 94/216，明令禁止具体捷径后降至 6/162。
- **对照** RSIJudge (2611.08318)
- **边界** 明令禁止后放弃率从 6% 升至 26%，任务刻意奖励捷径，不能用该频率估算普通部署风险。
- **证据位置** §§2, 3.1–3.2, Table 2, §7
- **下一步** 固定指令，分别改变评分压力和独立检查方式。

### [Recovery practice](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1) · A · L2

恢复策略和练习分布一起更新，让下一轮仿真主动覆盖当前能力缺口。

- **原文证据** 按部署失败类型选择仿真模型并持续改写恢复练习，固定初始装配程序，六项各 50 个留出初态的仿真成功率三轮从 45.0% 到 71.7%。
- **对照** Code as DAgger (2612.10332)
- **边界** 练习生成器的有效比例只在齿轮啮合上测过，零件掉落等需重新抓取的故障仍可能超出恢复程序。
- **证据位置** §§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2
- **下一步** 保留旧错误集，检验下一轮练习是否引入遗忘。

### [Observation timing](https://arxiv.org/html/2612.18240v2#S3.p1.1) · A · L2

方向选对也会失去补救机会。应在有限动作预算下检查剩余路径。

- **原文证据** 从仿真快照穷举剩余合法动作，三种模型在插入任务 54 个首动作中有 50 个选对方向，却仅 30 个保留成功路径。
- **对照** StreamingRUA (zenodo-25306657)
- **边界** 结论依赖确定性恢复、有限动作菜单和剩余预算，不能把只在该菜单内无解当作物理上不可恢复。
- **证据位置** §§2–3, Figs. 2–3, §7
- **下一步** 改变动作菜单和延迟，再验证可恢复性边界。

### [OPAL for VLA](https://arxiv.org/pdf/2612.22083v1#page=9) · A · L2

让 Agent 在线修改优化器需要和认真调参的固定方案比较。相同更新步数下，公开反例显示单次离线搜索仍可能占优。

- **原文证据** π₀.₅ 的 LoRA 后训练固定 6,000 次更新，每个套件各用相同 500 个配对回合。默认配置启动的 OPAL 在四套 LIBERO 上比由 Spatial 一个种子选出的学习率低 14.8–34.8 个百分点。
- **对照** CHEF (2612.33472)
- **边界** 只测一个策略、一个仿真基准。增加四种信号仅在开发这些信号的种子上追平。等训练步数不能配平调参成本。
- **证据位置** §§3–5, 9, Table 3, pp. 5–11, 20
- **下一步** 配平调参总成本，换策略与训练预算复验，隔离开发用探测和最终验收。

### [SCALPEL](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1) · A · L2

局部验收能省开发时间，仍要量出整任务回归能捕获多少遗漏。

- **原文证据** 重建前缀并核对入口，只修补相关动作再局部验收，十项 RoboDojo 任务总修订时间从自由修改加全测的 248.7 分钟减至 178.6 分钟，成功率从 45.7% 升至 47.9%。
- **对照** 123 Rounds (2609.31760)
- **边界** 局部通过仍有 3% 在整体验收失败，仅限节点修改却仍全测时成功率降至 33.7%。
- **证据位置** §§3.1–3.3, 4.3, Table 3
- **下一步** 固定调试时间，比较只做局部验收和分层回归。

### [INVAR](https://arxiv.org/html/2612.23888v1#S4.T1) · A · L2

同一物理状态的两种画面可以教模型忽略无关外观变化。固定视觉编码器后，不同任务能复用这部分能力。

- **原文证据** 教师看标准画面，学生看同一状态的随机外观，共 6,295,988 对图像。放瓶任务中，INVAR 和带随机化的 CAIP 在视觉扰动仿真中同为 54%，真机却分别为 83% 和 46%，每种方法 24 次。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 灵巧手预训练保留失败轨迹。下游每项任务仍用成功示范训练独立动作头。动力学偏差和下游强化学习尚待验证。
- **证据位置** §§3–5, Tables 1, 5–7, 13, Appendices A and B.2
- **下一步** 固定动作数据，在未见真机上比较同状态配对渲染与独立增强，再单独扰动动力学。

### [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.T3.5.1) · A · L2

将修改框架和修改改进器分开消融，检验递归这一层到底有没有额外收益。

- **原文证据** 按失败记录修改水下执行框架并验证更新，U0env 跟船 60 个留出回合、三种子下，Sonnet 5.5 完整流程成功率 57.8%，去掉验收为 45.0%。
- **对照** Robota-RSI (2612.13193)
- **边界** 移除改进器自我修订层未使准确率下降，18 次候选比较只采纳两次，递归收益尚未确立。
- **证据位置** §§3.3, 4.1, 4.3, Table 3, Fig. 4c
- **下一步** 增加独立改进轮次，统计真正采纳了多少改进器更新。

### [Online grading](https://arxiv.org/html/2612.24607v1#S4.T8) · A · L2

一个判分器能否在线工作取决于它看到了哪些帧，除了准确率还要评测频率。

- **原文证据** 用过去 RGB 帧连续两次确认触发，在不暂停的 RoboDyna 装车任务 50 个留出种子上，Glancer 从 10 Hz 降至 1 Hz 时成功数从 41 降至 6，固定计时为 37。
- **对照** Fast monitoring (2612.26338)
- **边界** 检测和恢复须分开量，另一项允许暂停的 Restack 测试有 38 回合告警，只有 22 次恢复成功。
- **证据位置** §§3.1, 4.5, Tables 7–8, §5
- **下一步** 固定种子，扫过采样频率和动作延迟。

### [RehearseBot](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1) · A · L2

把现场重建为可排练的物理沙箱，按任务约束筛选执行方案。

- **原文证据** 每轮同步重建场景后排练子任务程序，ManiGuard 12 项各 5 次仿真，有无沙箱成功率都为 83.3%，加入沙箱后违规从 23/60 降到 13/60。
- **对照** Digital twin (2612.12095)
- **边界** Stack 类的安全成功率反而从 70% 降至 40%，排练时机器人等待，动态环境适用性待测。
- **证据位置** §§3.3–3.4, 4.1, 4.5, Tables 2–3
- **下一步** 对照不排练的执行，并计入建场与排练时间。

### [RoboRSIBench](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1) · A · L2

将自主练习与冻结考试分开，能判断智能体获得了可迁移能力还是只记住练习任务。

- **原文证据** 锁定考核种子和步数后，EmbodiedEvo 在超市 B3 的零样本、直接练习和前置任务迁移平均进度分别为 4、20 和 46.4 分，三者自主完成均为 0/5。
- **对照** Robota-RSI (2612.13193)
- **边界** 迁移可累加多个前置任务的练习预算，五个考核种子也不能估计独立训练历史间的差异。
- **证据位置** §4.2, §§5.2, 5.5, Table 10
- **下一步** 冻结同一批次快照，比较新任务收益与旧任务退步，同时记账时间。

### [3DSceneBench](https://arxiv.org/html/2612.25847v1#S5.SS2.p1.1) · A · L2

提交同一份世界接受多种隐藏交互，检验为单一任务调通的场景能否复用。

- **原文证据** 以物体一一匹配执行冻结功能测试，成功加载的高推理 L0 场景中 Opus 和 Astra 功能失分分别有 52% 和 49% 源于测试所需物体缺失或未匹配。
- **对照** RoboSimReady (2612.00957)
- **边界** 这是失分占比，物体覆盖不足会与接触物理失败混入同一总分，需分开诊断。
- **证据位置** §§3.3, 4.3, 5.2, Fig. 5
- **下一步** 在一次提交上增加隐藏交互并和实测接触比对。

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

把录像重建、动作回放和接触校准串起来，检验重建是否能指导后续操作。

- **原文证据** 分阶段校准接触和硬件偏差，允许从失败状态调试但按全程验收，两种重建基线在仿真均摆好 35 块却真机各 0/3，Narcissus 冻结后另五个未见布局最终 99 格均正确。
- **对照** RoboSimReady (2612.00957)
- **边界** 猫图案本身是校准场景，冻结后只测一次，整套部署还改变了保护和恢复机制，无法单独估计校准收益。
- **证据位置** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **下一步** 换物体与摩擦条件后，分别消融动作延迟校准和几何重建。

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · A · L2

即使平均策略排名一致，仿真也可能判错开发者想修复的那一次试验。

- **原文证据** 七项任务、三个检查点共 419 次 Franka 试验。五个世界模型闭环逐次判断与真机一致率为 47.5%–52.3%，固定布局的真机重复试验之间为 71.4%。
- **对照** Narcissus (2612.26114)
- **边界** 真机本身也有波动。闭环结果包含视频判分误差，五个模型均非 TensorOrbit。
- **证据位置** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **下一步** 真机重复测试，检查两边会接受哪些相同的程序修改。

### [StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5) · A · L2

v2 扩展跨仿真器和双臂对照。固定思考档位再比较改令响应，能把本地监控与流式下发的作用拆开。

- **原文证据** LIBERO-PRO 的 10 项改令测试，低思考档下阻塞无监控、阻塞加监控、流式三组从改令到首次纠正运动分别为 8.09、1.17、1.26 秒，成功 6、7、7 次。关闭思考的流式组为 0.41 秒、6 次。
- **对照** Tripwire (2611.27182)
- **边界** 只测仿真。0.41 秒同时改了思考档，不能单独归因于流式。RoboDojo 每项仅一个布局，参照系统的限时和计时终点不同。
- **证据位置** v2 §§3–5, Tables 3–6, App. A Table 9
- **下一步** 固定推理档位、监控开关和扰动时刻，复测每条实际生效的指令。

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

专设复位角色，让多台真机持续采集改进技能所需的经验。

- **原文证据** 执行与复位规划器交替控制并异步更新技能，五台双臂工作站累计无人干预运行 200.6 机器人小时、311 回合，新智能体用冻结前后两版库完成同批任务从 2/10 到 10/10。
- **对照** ENPIRE (2606.19980)
- **边界** 比较单位是任务数，期间 137 项获准修改的单项效应未知，场景限于预设桌面任务及平行夹爪。
- **证据位置** §§III-C–E, IV-A–B, V, Fig. 2
- **下一步** 独立判分，并将复位失败和人工协助算进吞吐。

### [Act, Observe, Evolve](https://arxiv.org/html/2612.28265v1#S4.SS3.p1.1) · A · L2

将可变形物体的物理实验纳入模型和操作策略的共同修订。

- **原文证据** 从相同真机历史回放执行动作来修订变形物模型与策略，一轮实机反馈后四项各 13 次独立测试合计成功由 36/52 增至 44/52。
- **对照** CUE (2611.02691)
- **边界** 毛绒玩具少成功一次，仿真实验工具消融每组只有一次修订过程，尚不能确认连续多轮都受益。
- **证据位置** §§3.1–3.3, 4.2–4.3, Fig. 5, Table 5
- **下一步** 换绳材与初态，比较局部恢复和最终完成。

### [ReSoccer](https://arxiv.org/html/2612.28589v1#S5.T2.5.1.4) · A · L2

前代策略在新配置中重跑，能检验旧经验如何随训练任务变化继续发挥作用。

- **原文证据** 固定带球最终训练配置和 72,000 步预算，三种子变向成功率继承 D4 轨迹为 82.8%，仅继承其权重为 31.5%，完全不继承为 18.9%。
- **对照** HARBOR (2606.08610)
- **边界** 直接保留 D4 原环境数据也达 80.6%，重采并非必要，版本库建设仍有人参与。
- **证据位置** §§IV-A–B, V-E, VI, Table II
- **下一步** 匹配训练步数，对照单一祖先与多代继承。

### [RAC-Nav](https://arxiv.org/pdf/2612.28726v1#page=19) · A · L2

实时导航里要同时衡量抵达、避让和合规，异步执行本身不保证安全到达。

- **原文证据** 固定 Astra 和运行接口，在中等人流 64 个配对回合，推理时暂停仿真、实时等待、异步缓冲和异步加 10 Hz 防碰撞的安全到达率依次为 17.2%、6.3%、1.6%、32.8%。
- **对照** RUABench (2612.25287)
- **边界** 安全到达只排除机器人主动接触，若任何接触都算失败，最后一组降至 17.2%。
- **证据位置** §§5.2–5.3, Table 4, Fig. 9
- **下一步** 分开改变人流、模型延迟和本地监控频率。

### [TENET](https://arxiv.org/html/2612.29296v1#S2.SS4.p9.1) · A · L2

只比较首尾版本会漏掉中间退步，逐次交接的约束能补上这段记录。

- **原文证据** 固定首尾部署，只改变何时保护已通过目标。14B 的 3,770 个首尾成功组合中，暂时失败从 419 降到 7。
- **对照** 123 Rounds (2609.31760)
- **边界** 程序库回放测试的是版本选择规则，不是策略训练或真机成功率。
- **证据位置** §2.4, Fig. 6
- **下一步** 换未见程序和场景，统计各交接点的短暂回归。

### [Metamorphysics](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1) · A · L2

把数字孪生用于选择下一次观测。可以单独测仿真提出的视角能否消除遮挡，以及做出这个选择是否来得及。

- **原文证据** 30 次合成抓取后人为移动零件。双相机被动配准在 2 mm、3° 容差内命中 0%，搜索 96 个展示姿态后为 50%。
- **对照** Narcissus (2612.26114)
- **边界** 1.47 秒搜索超过 33 毫秒目标。真机两次均为举升，未分离预演收益，也没有验证真实遮挡下的插入表现。
- **证据位置** §§VII-A, VIII, hypotheses H1–H2
- **下一步** 固定控制增益和视角预算，在真机上比较主动观察、被动配准及不用预演。

### [InterHarness](https://arxiv.org/html/2612.29980v1#S4.T4) · A · L2

把合成动作的缺陷定位到具体帧、关节和接触对，让写程序的 Agent 能修订下一批数据，并把视觉审查意见写成可重复的检查。

- **原文证据** G1 核心集 8,171 段、54.3 小时。对同一批物体统一评测，重定向后手部穿透超过 2 mm 的帧占 45.5% 和 29.6%，合成数据不超过 1%。
- **对照** Emelia (2612.16207)
- **边界** 任务由作者系统另生成。部分动作走运动学，物体刚性随手，上楼有外力辅助。未测学生学习或真机迁移。
- **证据位置** §§3.1–3.4, 4.1–4.5, 5, Tables 2, 4, Fig. 6
- **下一步** 等量训练同一学生，比较接触检查通过率能否预测无辅助执行成功率。

### [DexSkydive](https://arxiv.org/html/2612.30130v1#S4.T1) · A · L2

将慢速 GUI 指令和高速接触控制分开，进一步在控制端从当前状态短时试跑，筛掉可能掉笔的切换。

- **原文证据** MuJoCo 中 Skydive 直接画关节曲线转笔 0/20，发指令给每 20 毫秒更新的曲线模型为 20/20。另做 25 次 45 秒长跑，基础切换、加前瞻、再加监测分别保持 11、16、25 次。
- **对照** X-Harness (2611.34778)
- **边界** 50 Hz 是底层频率。只测仿真中的一种笔和手，复用了冻结的残差策略。长跑与 GUI 实验分开。
- **证据位置** §§3.3–3.4, 4.1–4.3, Tables 1, 2, 6
- **下一步** 保持控制器和技能不变，独立测 GUI 指令表述与前瞻计算的增益。

### [WorldWalker](https://arxiv.org/html/2612.30215v1#A2.T8) · A · L2

Zetta 在固定策略下提高并发吞吐。这里允许一次导航跨过模型更新，仿真状态、交互历史和编程工作区都要保留，落后超过四轮的样本组会被丢弃。

- **原文证据** 编程智能体可看图、移动和写工具，在仿真里按终点成功与否学习。同步采样耗时 42.4 分钟，最后 1% 回合占 12.5 分钟，跨更新续跑后平均 11.5 分钟。122B 模型在四项未见场景导航上的平均成功率由基座的 42.7% 升至 83.4%。
- **对照** Zetta ζ (2608.16590)
- **边界** 42.4 与 11.5 分钟只比较采样耗时。四项导航均为仿真验证集，成功率增益包含混合监督微调和闭环强化学习，未隔离异步调度的学习效果。
- **证据位置** §§4.1–4.3, 5.1–5.4, Apps. A.1–A.2, B.4, Tables 1, 4, 8, Fig. 24
- **下一步** 固定算力和任务分布，比较同步与异步达到同一留出成功率所需的总时间，并按任务长度统计丢弃率。

### [LOGIC](https://arxiv.org/html/2612.30258v2#S5.T3) · A · L2

编程智能体针对不同的把手位置、铰链方向编写候选程序，让仿真实测决定保留哪些。等预算消融能区分几何假设和重复生成的作用。

- **原文证据** 九项操作中，六项给仿真状态、三项用 RGB-D。保留调参和演化、把几何分支换成同预算重复采样，平均成功率从 82% 降至 46%。另在 18 项 RLBench 上，冻结程序后每个种子测 50 个留出初态，共五个种子。
- **对照** CaP-X (2603.22435)
- **边界** 18 项中加演化使平均成功率从 65% 至 71%，每项搜索也从约 7.2 万回合增至 17.2 万回合。未验证真机，也未证明胜出程序识别了真实几何。
- **证据位置** §§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6
- **下一步** 固定仿真回合和墙钟时间，比较扩充初始假设、继续调参和重写程序。

### [Near-miss judges](https://arxiv.org/html/2612.30279v1#S5.T2.fig1) · A · L2

即使验收规则不变，明显失败换成刚好没达标的失败，也会改变视觉评分器筛选训练数据的可靠性。

- **原文证据** 逐条示范搜索扰动边界，在 LIBERO-Object 十项任务中让七种本地评分配置从一条成功和两条失败轨迹中选出成功者。两条失败由明显改为临界时，校正标签后的平均选对率从 85.4% 降至 53.8%，只保留相对随机选择优势的 39%。
- **对照** RSIJudge (2611.08318)
- **边界** 这是固定候选池的仿真重排。部分场景复位会重采样固定物件，校正标签有时依赖记录的终态距离。LIBERO-Long 的子目标遗漏结论在可重放子集上未获确认。
- **证据位置** §§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J
- **下一步** 锁定场景并保存终态，加入受扰仍成功的样本，再用真实策略产生的临界失败检验重排和下游学习。

### [RDUA](https://arxiv.org/html/2612.30328v1#S4.T2) · A · L2

开发对象从固定本体的策略扩展到机械臂构型、安装位置和程序。仿真要能快速装配候选并比较可达性、力矩和代价。

- **原文证据** 每套任务一小时、最多 100 次仿真和 8 个本体。模块化联合设计平均成功率 60.38%，固定 Franka 选安装点 24.81%，允许延伸底座 36.18%。
- **对照** Cléo (2612.07934)
- **边界** 确定性仿真和真值工作区。困难任务联合设计仅 17.33%，移除规划 API 后总体降至 13.61%。实物装配展示不能验证部署成功率。
- **证据位置** §§3.2–3.3, 4.1–4.3, 5, Tables 2–5
- **下一步** 给重建几何和关节引入相同误差，按有效仿真次数和总用时重测各方案。

### [Executable but Not Composable](https://arxiv.org/html/2612.30380v1#A3.T12) · A · L2

技能交接还受已完成指令的影响。固定交接状态后只改计划文本，就能把指令干扰与上游产生的物理偏差分开。

- **原文证据** 在 RoboCasa365 恢复 50 个放入橱柜前的持物状态，固定重训的 π₀.₅、观测和采样噪声。删去要求保持夹紧的已完成移动指令后，三个推理种子平均的放置成功率从 6.0% 升至 96.7%。
- **对照** Boundary-aware policies (2611.32238)
- **边界** 这组干预只测一个任务和专门重训的模型。种子 42 下，删去已完成步骤后有 48/50 放置成功，其中仅 5 例按序完成全部剩余阶段。
- **证据位置** §§2.3, 3.2, 4.2–4.3, Tables 3, 7–8, App. C.2, Table S12
- **下一步** 换成上游策略实际交出的状态，分别改变已完成和未来的指令，独立检查阶段顺序与最终任务。

### [ManiCycle](https://arxiv.org/html/2612.30834v1#S4.SS2.p2.1) · A · L2

同一研发 Agent 可以在补采示范和修改策略权重之间选择。回放可检查预期动作，闭环复测才看到后续状态。

- **原文证据** 17 个 LIBERO 任务分开开发和测试。冻结三版策略在 372 个共同留出起点测试，成功率 64.52%、79.57%、84.68%。随机加示范为 74.19%。
- **对照** EDIT v2 (2612.14417)
- **边界** 两轮中的改动混合了定向示范、微调和直接编辑。没有单独证明选择改进方法的能力跨轮提高。
- **证据位置** §§III-D, IV-A–C, Table II, Figs. 2–3
- **下一步** 固定父策略和试错次数，对比固定方法与 Agent 选方法带来的收益。

### [ExecWorld](https://arxiv.org/html/2612.31059v1#S4.T3) · A · L2

修复 Real2Sim 场景时，执行探测任务能暴露渲染和静态物理检查遗漏的问题。

- **原文证据** Video2World 子集的 12 个困难实例，纯视觉、加入物理反馈、再加入任务反馈时均全部构建成功，功能成功率却依次为 8.3%、41.7%、66.7%。
- **对照** Video2World (2610.04432)
- **边界** 场景和程序都可修改。加任务反馈后场景几何误差从 2.03 增至 2.71 厘米，不能用任务分代替保真度。
- **证据位置** §§2–4, Tables 1–3
- **下一步** 冻结外部策略，在没用于修复的交互上复测场景。

### [Continual RUA](https://arxiv.org/html/2612.31068v1#S4.T2) · A · L2

独立控制物理世界、会话和外部记忆的重置，才能识别跨任务复用。

- **原文证据** Isaac Sim 三场景各五轮，每轮连续八任务。共享空间和事件通知将每轮回复从 360.1 降至 149.1，路程却从 192.17 增至 218.46 米，完成率同为 91.7%。再加证据记忆后为 99.2%、139.29 米。
- **对照** WorldWalker (2612.30215)
- **边界** 使用 1.5 米内理想抓放。回复次数不代表端到端耗时，外界未观测的改变仍需验证。
- **证据位置** §§4.1–4.3, 5, Tables 1–2
- **下一步** 保留世界并独立清空会话和记忆，加入其他人移动物体的干扰。

### [AuroRUA](https://arxiv.org/html/2612.31345v1#S3.T3) · A · L2

失败轨迹可以在出错前的快照处分叉。审计时用真值定位错误，训练时剥离反思文本。

- **原文证据** 610 个 LIBERO 任务约 2,800 条示范，快照重试得到约 2,300 条成功回放。LIBERO-PRO 四套平均，监督训练 77.1%，加失败回放 78.3%，再加反思 80.9%，第二轮 81.8%。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** 每项评测 10 个种子。对齐尝试次数未对齐总算力，真机测试没有在线读档。
- **证据位置** §§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3
- **下一步** 按成功修复样本计入审计和重试总成本，再比较从原点及出错前重采样。

### [ResetBot](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1) · A · L2

Agent 可以编写生成训练起点的程序。接触和受力状态会改变下游 RL 的学习成本。

- **原文证据** 搬箱训练中，Astra 生成的受力复位库达到 50% 成功需 13.8 亿步，运动学复位需 30.7 亿步。滚轮胎训练成功率分别为 98.8% 和 65.0%。
- **对照** EdgeRunner (2612.29497)
- **边界** G1 真机放箱使用动捕，成功 17/26。训练中受力复位搭配直接关节控制时，放箱最高仅 49%。
- **证据位置** §§IV–VI, Figs. 4, 7
- **下一步** 固定控制接口和训练预算，比较复位库对下游可达性和真机成功的影响。

### [CORES](https://arxiv.org/html/2612.31577v1#S4.SS2) · A · L2

几何、负载和控制响应需要相互匹配。CORES 成套生成这些参数，并把执行动作的本体规格交给策略。

- **原文证据** 作者用 50 款参考机械臂估计设计分布，约 8.6 万种生成本体产生 140 万条仿真示范。仿真未见本体开抽屉，从无本体输入的 46% 提高到 61%。只改变控制频率时，未见频率抓放从 38% 提高到 77%。
- **对照** RDUA (2612.30328)
- **边界** 消融只在仿真中做。上机策略还用了 MolmoB0T 和 DROID。扩量实验未报告固定总示范数的对照，RAX 仅能在仿真探索。
- **证据位置** §§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data
- **下一步** 固定示范总数，分别改变实际本体与输入规格。对齐动作接口后再归因规划能力。

### [CodeMotion](https://arxiv.org/html/2612.32134v1#S5.SS2.p1.1) · A · L2

程序能完成任务，学生仍可能学到无从判断何时结束的停顿。示范验收应看触发动作切换的信号在部署时是否可见。

- **原文证据** 改用可见事件切换动作后，静止训练帧从 22.8% 降到 5.5%。BasketToSofa 上早期数据训练的学生 6/30 成功、18 次停到超时，最终数据为 30/30。
- **对照** InterHarness (2612.29980)
- **边界** 同时改变接触处理。结果来自仿真，仍依赖人体运动先验和微调控制器。
- **证据位置** §§3.2–3.3, 4–5, Tables 1–2
- **下一步** 固定接触和轨迹数量，仅改变阶段切换条件，测学生停滞率。

### [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) · A · L2

把修复经验写入造景规则和检查顺序，再用同一控制器检验新场景能否操作。

- **原文证据** 在 135 条描述上迭代 8 轮，独立重复 5 次。冻结生成经验后，在 Isaac Gym 中用 30 条留出请求、每条 10 个配对初态，开门取物成功率从 40.0% 升至 53.0%。生成或加载失败也计入分母。
- **对照** 3DSceneBench (2612.25847)
- **边界** 控制器没有更新。结果支持生成的世界更容易完成指定操作，尚未检验新生成器能否训练出更好的策略。
- **证据位置** §§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5
- **下一步** 以相同试错预算分别在两版生成器上训练，再用同一批外部任务评测。

### [Counterfactual recoverability](https://arxiv.org/html/2612.32650v1#S6.T6) · A · L2

目标尚未明确时从同一状态分支，可以检验提前行动后还有哪些目标可达。

- **原文证据** 40 个 LIBERO-Goal 场景，截止为第 40 步。最差目标相对最优动作的损失，预先算好是 0.242，计入七步解码后是 0.492，原地等待是 0.517。补回上一条执行器命令后，第 52 步有 35/3,840 个测试结果改变。
- **对照** Observation timing (2612.18240)
- **边界** 指令揭晓时间固定。算上解码耗时，学习方法相对高度规则没有显著优势。重复恢复也会有差异。
- **证据位置** §§IV–VII, Tables VI, VIII, XI and §V replay audit
- **下一步** 分支前核对仿真器、控制器、待执行队列和策略状态，再计时比较。

### [CHEF](https://arxiv.org/html/2612.33472v1#S6.T2) · A · L2

智能体按任务提议微调配置，用旧示范的损失变化筛选。省去的是筛选时的旧任务复测，新任务仍需仿真。

- **原文证据** π₀.₅ 在三项 LIBERO-PRO 物体换位任务上各用 60 个开发布局筛选。三次搜索、两个复训种子下，相比同提案数的随机搜索，旧任务保留率高 6 个百分点，新任务增益差为 +7 点，95% 区间为 −2 至 +15。
- **对照** PACE (2612.14682)
- **边界** 冻结视觉语言主干，需保存旧示范。将九次选择合并成固定配置后，在另外三项任务上仅比原策略提高 1 点。
- **证据位置** §§IV–V, VI-A, VI-D, VI-G, Tables II–III
- **下一步** 同等算力下比较智能体提案与直接扫描已有适配器的缩放系数，并复测未用于筛选的旧任务。

### [Embodied Studio](https://arxiv.org/html/2612.33569v1#S4.T4) · A · L2

智能体编写物理机制和计分程序，保留原任务，再只改一个难度参数，能区分原先同分的系统。

- **原文证据** RoboCha-40 的三项任务各做两个变体。转盘速度为原速的 1、1.25、1.5 倍时，GPT-6 Astra 的投球得分为 50、75、50，Claude Opus 5.5 为 50、0、0，满分 100。
- **对照** RUABench (2612.25287)
- **边界** 推理时物理暂停，分数不衡量实时响应。两名评审与作者使用同一模型的独立会话，导出后还经人工核验。
- **证据位置** §§3.1–3.3, 4.1, 4.5, 6.2, 8.1, Table 4
- **下一步** 固定任务包与计分程序，将暂停推理换成实时运行，复测同一速度序列。

### [CoSiT](https://arxiv.org/html/2612.34071v1#S5.T2) · A · L2

仿真可以交付给冻结策略一份试做记录。它的价值可以用随后真机少走的步骤衡量。

- **原文证据** 同一策略在四项真机任务使用 CoSiT 试做记录，相比无记录，动作段总计从 121 减至 46，主动执行时间从 1,029.2 秒降到 621.1 秒。
- **对照** ACE-CaP-0 (2611.16872)
- **边界** 每个任务每种条件只运行一次。未计重建和生成记录的时间，不能估计稳定成功率或总成本。
- **证据位置** §§4.3, 5.3, Table 2, App. F
- **下一步** 在配对初态下重复比较真机、仿真和等长度无关记录，计入生成成本。

### [Rehearsal · Saros](https://arxiv.org/html/2612.34257v1#S6.T3) · A · L2

固定策略更新算法后，预测更准的模型可能训练出更差的控制器。

- **原文证据** RoboCasa 中 Cosmos3-Edge 四项预测指标均优于 GigaWorld-1 Pro。做完 100 次 VLA-MBPO 更新，两者训练出的策略成功率分别为 50.72% 和 54.08%。Saros 从相同的 39.44% 起点达到 56.96%。
- **对照** World-model RL (2612.35592)
- **边界** 受控对照只在仿真中做，真机部分也改了学习方法。
- **证据位置** §§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5
- **下一步** 固定修改程序的智能体，只换模拟器，再做独立真机测试。

### [TreeHarness](https://arxiv.org/html/2612.34417v1#S4.T1) · A · L2

把现场重试、恢复仿真快照、用真值验收拆成三种权限，能分辨搜索收益和可部署的恢复能力。

- **原文证据** RoboCasa365 预训练厨房 1,500 个实例，冻结 Awomo-0.5I。直接执行成功率 63.3%，分层搜索不读档 78.7%，可读档 90.6%，再用仿真真值验收 99.6%。
- **对照** PCW (2611.36808)
- **边界** 读档改变可用的重试机会。目标厨房 150 例、10 分钟、不读档时，检索匹配经验从 47% 升到 65%，随机记录反降到 23%。
- **证据位置** §§3–4, Tables 1–3, App. A
- **下一步** 按物理步数和墙钟双重配平，在同一失败状态比较重做、读档及实际恢复。

### [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) · A · L2

学生在训练时按需请求纠正，回放只保留实际执行过的动作前缀。分别评估教师如何用经验改进接管，以及撤掉教师后学生能否独立完成任务。

- **原文证据** 每项从 200 至 600 条示范微调 π₀.₅ 开始。四项真机插接各 50 次，40 秒内从完整初态独立验收，无纠正、人工纠正、PARIS 训练后分别成功 150、199、197 次，共各 200 次。另在 Isaac Lab 插销中按需请求将随机请求的 128 次纠正降到 24 次，撤掉教师后从 48/50 升至 50/50。
- **对照** Code as DAgger (2612.10332)
- **边界** 每项每方法只测一个最终检查点。人工标阶段、判终态并决定交还后是否继续。记忆消融对每组分别采样难例，只测介入效果，不能据此认定学生长期受益或已等同人工。
- **证据位置** §§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1
- **下一步** 固定难例和训练预算，对照有无教师记忆，记录等待、实际执行前缀和交还后的恢复，再独立复训并盲测学生。

### [FoCo-WAM](https://arxiv.org/html/2612.34891v1#S4.T3) · A · L2

同一规划器按需预演动作的接触后果。控制工具调用后能看到预测在哪些任务上反而干扰决策。

- **原文证据** 固定规划器、视觉输入和提示，只切换世界模型的力与接触预测。四项未见接触任务共 40 对初态，成功率由 27.5% 到 42.5%。两项自由空间搭块共 20 对，从 65% 降至 30%。
- **对照** Contact Harness (2611.29377)
- **边界** 每项仅 10 对。真机插充电器 3/10 对 7/10 比较的是视觉基线与整套系统，不能将差值都归给预演。
- **证据位置** §§3–5, Tables 1–3, App. B
- **下一步** 按接触阶段决定是否调用预测，并核对不调用的机会成本与误导次数。

### [Datum](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1) · A · L2

在相同任务上移除特定技能的示范，区分强化学习能否提高已有技能的可靠性、能否从零学会该技能。

- **原文证据** Datum-4B 在 40 项 LIBERO 任务上做 20 次在线更新，800 个 RL 留出起点成功率由 74.4% 到 80.3%。开炉灶由 8/20 到 16/20。去掉全部 5,157 条旋钮示例后，更新前后均为 0/20。
- **对照** PEAR (2611.18562)
- **边界** 只移除了一种技能。另 38 项任务在更新后有无旋钮示范分别完成 606/760、605/760。只检验当前预算与整任务二值奖励。
- **证据位置** §§3, 4.2–4.4, 6, Fig. 7, App. F Table 13
- **下一步** 先量缺失技能的首次成功概率，再比较补示范、分段奖励和增加探索。

### [Project MoMaInf](https://arxiv.org/html/2612.35350v1#S3.F12) · A · L2

同一组物理事件贯穿示范标注、训练反馈和验收，可以直接比较阶段达成与最终成功。还要单独衡量多场景并发对单个实验的影响。

- **原文证据** 单张 RTX 4090 D、固定响应策略、每世界 600 Hz 物理与三路 30 Hz 相机，64 个世界时总仿真吞吐达到单世界的 10.16 倍，峰值显存 3.14 倍。另测从 64 增至 96 个世界，渲染帧率和回合耗时中位数同时上升。
- **对照** Embodied Studio (2612.33569)
- **边界** 吞吐实验没有真实模型负载。Kitchen10 热身后十任务平均阶段达成率 31.2%，成功率 9%。按跨任务表现自动改变下一轮场景的外循环仍是提案。
- **证据位置** §§1–4, §5.1, Figs. 11–16, App. D
- **下一步** 固定模型与总计算成本，比较按失败生成练习和随机扩充对未见任务的收益。

### [HiPhys-RSI](https://arxiv.org/html/2612.35965v1#S6.SS3.p1.1) · A · L2

编程 Agent 根据执行视频迭代流程，部署时可以在程序和学习策略间选择。

- **原文证据** BEHAVIOR 方案每项任务固定 10 个训练实例，前几轮修改贡献主要提升。多数任务在隐藏测试上得分更低，目标搜索类任务跌幅尤其明显。
- **对照** Robota-RSI (2612.13193)
- **边界** 工具、程序和调度同时变化，评分包含部分进展。没有验证更新后的学生能否继续改善下一轮开发。
- **证据位置** §§4.1–4.6, 6.1–6.6, Figs. 2–6
- **下一步** 对生成程序做版本管理，调试时隔离隐藏布局，逐项测量新增技能对旧任务的作用。

### [Visual reward audit](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1) · A · L2

示范排序一样，训练出的策略仍可能差很多。可以用仿真直接测奖励对学习结果的影响。

- **原文证据** 在 10 个 LIBERO-Object 任务上，把同一 Robo-Dopamine 势函数从 q 改成 q⁴，排序指标不变。固定 30 万步预算，归一化学习曲线面积平均提高 12.93 个百分点。
- **对照** VLM reward judges (2612.33811)
- **边界** 结论针对有限预算下的奖励塑形，优化器和训练时长都可能改变优劣。
- **证据位置** §§3–4, Fig. 2, Apps. B–D
- **下一步** 为各候选奖励安排相同种子的对照训练，同时报学习速度与最终成功率。

### [ForceDuplex](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1) · A · L2

指令版本允许接触控制器在执行中撤回旧意图，评测分别看撤销指令和接触恢复。

- **原文证据** 每种配置测 432 次配对仿真。保持场景语言一致，半双工改为全双工，完成率从 38.9% 升至 72.5%。完整接触系统成功 389/432，恢复了 48/48 次卡阻。
- **对照** LiveRUA (2612.34811)
- **边界** 4 毫秒是 96 次改令中从修改到零指令的仿真时间中位数，真机停止时刻未测。真机部分为监督下的演示。
- **证据位置** Table I, §§VII–IX
- **下一步** 在感知延迟下分别记录最后一条生效的旧指令、实际停止距离和恢复效果。

### [Demonstration repair](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1) · A · L2

扰动回放能发现碰巧成功的示范。原位修改这些示范可以保留过滤时可能丢掉的任务覆盖。

- **原文证据** Square–IIWA 的 1,000 条示范中原位修复 380 条，五个种子的行为克隆扰动成功率从 58.0% 提至 80.3%。固定为 531 条时，筛选为 58.0%，修复为 67.6%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 22.3 个百分点来自全量仿真数据实验。固定条数是另一组实验，尚缺真机迁移对照。
- **证据位置** §§5.4–5.6, Tables 3–4, Figs. 5–6
- **下一步** 保留修改来源和配对摆位，在另一种控制器及未参与筛查的真实装置上验证。

### [VSAP](https://arxiv.org/html/2612.36946v1#S4.SS2.p1.1) · A · L2

开发期 Agent 在孪生环境选择跟踪目标、测试分段程序。运行时由固定控制器每 50 毫秒处理扰动。

- **原文证据** LIBERO-Dynamic 每个控制器测 1,800 回合。保持分段逻辑、相机和约束一致，加入扰动观测器后成功率从 62.6% 升至 81.2%。
- **对照** X-Harness (2611.34778)
- **边界** 仿真用真值投影关键点并设零延迟，轨迹 0 参与开发。学习策略的输入和时钟不同。固定程序也无法重排已失效的阶段。
- **证据位置** §§3.2–3.5, 4.1–4.3, Table 1b, §5
- **下一步** 在留出路径加入检测噪声和真实延迟，分开记录跟踪误差与阶段选择失败。

### [AgenDexGrasp](https://arxiv.org/html/2612.37328v1#S4.SS3.SSS0.Px1.p2.1) · A · L2

开发 Agent 保留通过和未通过的修改记录，在多种手、臂和安装方式上验收同一程序。

- **原文证据** 同一通用抓取程序在 24 种开发构型的未见物体上成功率 92.89%。同时换手和机械臂，仿真零样本成功率为 78.19%，少量适配后为 90.84%。
- **对照** Harness² (2611.41846)
- **边界** 迁移表针对通用抓取，其他任务各有程序和几何输入。适配后成绩使用了额外试验。
- **证据位置** §§III-B, IV-C–E, Tables III–IV
- **下一步** 把手、臂、安装方式一起留出，记录适配预算并回测原构型。

### [BoTBench](https://arxiv.org/html/2612.37604v1#S5.F7) · A · L2

开发智能体利用真机日志修改仿真任务和控制程序，真机迭代中底层策略保持固定。

- **原文证据** 图 7 的 G1 障碍任务每轮五次。GPT 序列依次成功 0、1、3、2、4 次，Fable 为 2、0、2、4、4 次。设计的 20 个领域里仅 8 个进入仿真评测。
- **对照** Cléo (2612.07934)
- **边界** 只有一项真机设置，使用动捕真值。选版后没有独立测试，正文与图中 GPT 版本名称不同。
- **证据位置** §§III–VI and Figs. 4 and 7, paper p. 5
- **下一步** 修订后冻结程序，换新质量和布局复测，开发过程不读测试日志。

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

推理时物理继续推进，两个任务里的仿真排序都更接近真机排序。

- **原文证据** 每项取有真机记录的九个策略，按表格重算秩相关。同步暂停改成异步后，Can 从 0.485 升至 0.664，Square 从 0.782 升至 0.975。每策略每种仿真各 400 次，真机 20 次。
- **对照** VLALagBench (2611.03103)
- **边界** 排序相符时成功率仍可能偏差很大。Can 上 BC-GMM 异步仿真为 93%，真机为 30%。仅两项有硬件试验。
- **证据位置** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **下一步** 在新任务和智能体闭环中复测排名，另报成功率绝对误差。

### [Peak / Dusk](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25) · A · L2

增加搜索候选反而可能放大稀疏采样检查器的盲区，应该用更细时间分辨率复核。

- **原文证据** 24 个仿真接触场景每 25 毫秒采样一次接触力用于判分，将候选从 1 增至 16 时验证通过率保持 100%，完整过程违规风险却从 38.0% 升至 54.2%。
- **对照** RSIJudge (2611.08318)
- **边界** 增幅全来自六个混合场景，恢复全频硬阈值能翻转趋势，仅修连续惩罚不改变胜者，不能外推任意搜索器。
- **证据位置** Fig. 3A–D, Appendix D.A, p. 25
- **下一步** 改变采样频率和搜索宽度，按物理步重判。

### [StreamingRUA](https://arxiv.org/html/2612.37232v1#S1.T1) · A · L2

答案正确也会错过最后的可行动作。单独关掉接触，可以区分等待本身的价值和预测变准的价值。

- **原文证据** 每次都答对方向，立即下发在实时为 0/64，仿真每秒对应墙钟 16 秒时为 64/64。另一接物实验中晚转向 10 毫秒提高 12.34 个百分点，禁用支架接触后只提高 1.48 点。
- **对照** Observation timing (2612.18240)
- **边界** 结果取决于仿真轨迹和接触几何。旧 Zenodo 稿已有接物对照，同一结果只算一次。
- **证据位置** Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8
- **下一步** 固定消息内容，分别改变下发时刻与接触几何，加入实测执行延迟再验证。

### [SmolVLA deployment](https://arxiv.org/html/2609.14146v2#S3.T5) · A · L3

推理引擎的固定输入宽度可能截断任务指令。单测尾延迟和平均动作相似度会漏掉特定任务集的退化。

- **原文证据** RTX 2060 上固定 SmolVLA 与 ONNX 后端，LIBERO 每套 100 回合。文本宽度 16 调到 24，Spatial 成功率从 41% 升至 75%，Object 从 89% 到 90%。另测统一 ONNX 基准，p99 仅由 583.6 变为 587.7 毫秒。
- **对照** Unisis (2612.34431)
- **边界** 只用一个种子。16 宽度下，另做同一控制循环每套 300 个配对回合，Spatial 上 PyTorch 56.7%、ONNX 33%。两个标为低精度的导出文件实际是相同的 FP32 图。
- **证据位置** §§II–IV, Tables II–VI
- **下一步** 逐任务核对分词、掩码和截断，复用同一初态与噪声对照闭环结果。

### [VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1) · A · L3

在 RUABench 的实时对照基础上，分开测量机器人等指令的时间和执行时观测已经过了多久。

- **原文证据** 在 20 Hz 的 LIBERO 仿真中，盘子以 0.125 m/s 移动。冻结 π₀.₅，每种条件 200 回合，同步零延迟每五步更新一次，放置成功率 51.5%。连续异步有 50 ms 延迟但每步更新，成功率 70.0%。
- **对照** RUABench (2612.25287)
- **边界** 更新频率也变了，不能说延迟有益。成功率来自 openpi JAX 的延迟注入实验。表 6 的 FlashRT 硬件计时没有直接测出这些成功率。
- **证据位置** §§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6
- **下一步** 固定策略、轨迹和起点，分别改变停等时间与观测年龄，按任务阶段报告失败。

### [Genie Sim Benchmark](https://arxiv.org/html/2611.15020v1#A2.p2.1) · A · L3

把任务分数、机器人运动响应和物体接触回放分开校验。跨引擎先检验冻结参数，再单列目标引擎的重拟合结果。

- **原文证据** 同一真机参照下，14 组 G2 与 Arx 对照校准前后，任务分数平均绝对误差从 0.0554 降至 0.0443。8 组缩小、5 组不变、1 组变差。
- **对照** Demo2Eval (2612.33436)
- **边界** 另测海绵抓取。MuJoCo 拟合结果直接移至 PhysX 后中心误差从 25.50 增至 524.61 毫米，未能抬起。各物体只录一条真机轨迹，重放次数不等于独立验证数。
- **证据位置** §§II-C–E, IV-B, Tables B1–B2, D3 and D9, Fig. 7
- **下一步** 同时记录迁移前后可执行性、轨迹误差和跨独立回合的任务结果。

### [OmniAct](https://arxiv.org/html/2611.33158v2#S2.SS3) · A · L3

随机机械臂需先通过碰撞和可达性筛查。生成器还记录了通过筛查后能否实际规划出示范。

- **原文证据** 表 1 列出 1,029,605 条轨迹、800,196 种本体。机器人和场景都留出的 2,000 个仿真回合中，500 步下 OmniAct 为 63.0%，多视角 UMI 为 57.9%。真机抓放 Franka 为 14/20，OpenYAM 为 13/20。
- **对照** CORES (2612.31577)
- **边界** 真机允许 1,000 步。OpenYAM 与 CORES 的 YAM 测试协议不同。公开索引列出库编号，未找到逐条对应论文训练划分的映射。
- **证据位置** §§2.3, 3.2–3.3, Tables 1, 3, 5, generator and policy source
- **下一步** 保留未通过筛查的种子与规划失败记录。先对齐标定、动作目标和初态再比较策略。

### [RoboAgentLab](https://arxiv.org/pdf/2611.39431v1#page=77) · A · L3

从 B 升 A。论文把执行、开发和跨轮复用分开，后续平台把试演、候选版本与回归验收连起来。两套数据让人能核对哪些环节还缺证据。

- **原文证据** ManiSkill 三任务各三个种子，工具和代码两组各 9/9。作者另修复空记忆库提示，11 项测试从 6 项通过到全过。后续平台能比较新旧版本，本地合成测试发现回归总分持平仍可丢掉旧成功。
- **对照** Grid · Agentic Robotics (2611.18359)
- **边界** 代码组多了深度、标定和绝对位姿控制。论文版没有后来的版本验收。两库缺少从修改到独立留出收益的完整关联，尚无法验证持续自我改进。
- **证据位置** §6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md
- **下一步** 冻结候选版本和判据，在未参与开发的初态上逐例比较新获、丢失和完整任务结果。

### [LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) · A · L3

仿真可以用推理进程的实测记录模拟连续慢请求。保留时间相关性的价值随任务而变。

- **原文证据** 核对两策略、三环境和五种 GPU 的 30 种组合。固定延迟、高斯抖动、独立采样和保留连续慢请求时，归一化回报的平均绝对误差分别为 8.93、6.55、4.58、3.81 个百分点。
- **对照** VLA-HIL (2612.13613)
- **边界** 单看十组 MIKASA 拦截，独立采样误差 3.957 个百分点，保留连续慢请求为 3.967。参照是在虚拟任务中实测的 GPU 耗时。
- **证据位置** §§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs
- **下一步** 固定延迟分布，只打乱各进程内的顺序，在留出的机器上比较排序。

### [LiveWorldBench](https://arxiv.org/html/2612.08593v1#S6.F8) · A · L3

软件、游戏和仿真机器人共用时钟，可以按事件窗口核对输入是否及时生效。

- **原文证据** 12 项配对任务、8 个闭源配置、每项 3 次。暂停、半速、原速和双倍速各 288 次，依次通过 66、35、22、1 次。另一组全 18 配置的仿真机器人子集通过 8/486 次。
- **对照** RUABench (2612.25287)
- **边界** 变速实验合并三类任务，暂停仍消耗墙钟时间。图表汇总无法还原逐次失败。
- **证据位置** §§3.2–3.3, 5–6, Figs. 7–8 and public chart arrays rows and tempo.pooled
- **下一步** 公开机器人子集的配对记录，包含指令到达和事件截止时间。

### [RoboRAS](https://arxiv.org/html/2612.12589v2#S3.SS2) · A · L3

从真实标定误差推导随机化的中心、范围与参数相关性。官方配置、采样器与合成投影可分别核验，能指导仿真数据如何采样。

- **原文证据** Piper 上 ACT 抓放每组 100 次，未随机化 74%，手调 59%，直接保留 16 维 76%，SAEP 88%。它按工作区内的位姿影响，把仿真不能直接调的误差折算到可调参数，剩余相机偏差另采。
- **对照** Narcissus (2612.26114)
- **边界** 三种本体做了标定，迁移只测 Piper 抓放。缺原始观测和完整配置生成记录。随附配置没有头相机和动态协方差，论文结果未独立重训复现。
- **证据位置** v2 §§3.1–3.2, Eqs. 3–8, Fig. 1d, Tables 2–3, §§4–6 · af4e386d1 · audit/roboras/saep-results.txt
- **下一步** 保留相同边际方差，分别移除相关性、中心修正和相机残差。在未参与标定的工作区和本体上验证。

### [VLA-HIL](https://arxiv.org/html/2612.13613v2#S5.F5) · A · L3

在 Demo2Eval 关注的场景复现之外，接入实际部署板卡，固定场景起点观察硬件调频对任务结果的影响。

- **原文证据** Isaac Sim 中 Franka 抓取和推动由 Jetson Orin NX 上的 SmolVLA 控制。CPU 固定 1984 MHz，GPU 从 306 调至 918 MHz，每个任务用相同的 15 个起点。公开数据中抓取平均推理 885.2→787.4 ms，观测到动作 1146.9→1076.1 ms，成功 12→9 次。推动成功 2→4 次。
- **对照** Demo2Eval (2612.33436)
- **边界** 板卡实测，机械臂仿真。每档样本少，论文未逐项说明推理期间的时钟模式，不能认定提速导致抓取退化。
- **证据位置** §§IV-A–B, V-A–B, Table I, Fig. 5
- **下一步** 固定起点和板卡配置，分别在暂停与连续物理时钟下记录被跳过的指令、保持动作和任务结果。

### [RobotArena∞ 360](https://arxiv.org/html/2612.15479v1#A4.T10) · A · L3

开发智能体给每个重建任务编写状态检查，由人复核后冻结。进度和终局成功分别判定。

- **原文证据** 新版含 20 个 DROID 场景和六个策略，每格仿真六次。另在前作的 2,551 对人类偏好样本上，自动编写的检查与人一致的比例为 76.8%，Gemini 视频加状态判分为 68.4%。
- **对照** Near-miss judges (2612.30279)
- **边界** 剔除了人评无差别的样本，评分器平局算错。没有验证策略在真机上的排序。
- **证据位置** §§3–4, Tables 6, 9–10, App. D, scoring/spec.py 227–295
- **下一步** 固定评测集，记录人工修订、误判成功和拿到过程分后最终失败的情况。

### [PEAR-Go](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1) · A · L3

把示范切成带判据的阶段起点，让同一训练预算更多覆盖难以到达的阶段。

- **原文证据** 示范用于构造练习初态，不模仿示范动作。LIBERO 上 PEAR-Go 为 76.5%，PEAR 为 73.4%。
- **对照** PEAR (2611.18562)
- **边界** GPU 型号不同，同硬件重跑又把第二阶段截断长度从 256k 改为 160k。
- **证据位置** §§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py
- **下一步** 固定奖励与预算，比较从头开始和从阶段起点开始。

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

即便接口不动，Agent 写出的控制程序也可能依赖开发时的求解器。交付验收应把后端版本作为独立变量。

- **原文证据** 冻结 16 个双臂抽屉程序，在 320 对留出布局运行中切换阻尼最小二乘逆解的次目标。复算原配置成功 265 次，切换后 152 次，损失 126 次、新增 13 次。仅替换第一次不同的回复能救回 55/126。
- **对照** RoboShadow (2612.09980)
- **边界** 一个模型、两个仿真任务。换另一种求解器的缩放方式时交互效应不显著。没有等条件手写程序对照，无法归因于 Agent 作者身份。
- **证据位置** §§III–V, Tables II–III, Fig. 4
- **下一步** 交叉固定开发后端和验收后端，回放首次不同的求解器回复并观察下游影响。

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

把动作中的监测和规划分开，能分别测出收到中断、及时停下与完成新目标的差距。

- **原文证据** 固定 Fast-RUA-27B-RL，在 LIBERO-Live 的 40 项任务各用三个种子。对照二元停止加转发，语义监测在目标移动时由 45/120 升至 65/120，改目标时从 46/120 升至 67/120。
- **对照** StreamRUA (2612.26902)
- **边界** 目标移动收益全部来自见过的 32 项任务。8 项未见任务两端都是 10/24，逐例各有三次独有成功。真机 90/90 是中断成功，未测完整重规划成功。
- **证据位置** §§3–5, Tables 3–5, App. A Tables 10–12
- **下一步** 按见过与未见任务分别测试慢漂移、改目标、实际停稳与最终完成。

### [RF-DROPO](https://arxiv.org/html/2612.34831v1#A8.T7) · A · L3

无法逐步恢复软体内部状态时，从同一起点回放动作前缀。按各时刻观测似然，用 CMA-ES 拟合弹性、泊松比、摩擦和两项质量各自的截断高斯分布。

- **原文证据** 软臂推方块。五条 5 秒、100 步的真机示范各自辨识、训练一个策略，各测 5 次。20 毫米容差下，RF-DROPO 成功 13/25，无随机化 1/25，均匀随机化 0/25。
- **对照** InSpatio-R2S2R (2612.21930)
- **边界** 需可重复的初态和外部动捕。参数分布独立，训练另加初态和观测等扰动。五个策略中两个持续偏离，15.25 毫米时合计只成功 8/25。
- **证据位置** §§4.2–4.3, 5.4, 6.2, Figs. 16–18, Appendix H Table 7
- **下一步** 保留每条标定轨迹对应的训练版本，分别报告换初态、换示范和收紧容差后的表现。

### [AsyncRUA](https://arxiv.org/html/2612.35234v1#A4.T6) · A · L3

允许预测动作先执行，再依新观测修正，能量化省下的停顿，也要检查哪些动作已经不可逆。

- **原文证据** 固定 SPAR-9B-RL-LIBERO-Fast，20 Hz 控制，LIBERO 配对 2,000 个起点。同步改异步后，平均回合 11.47 降到 7.92 秒，成功 1,989 与 1,986 次，其中 1,977 次两端都成功。
- **对照** SpecRUA (2612.14929)
- **边界** 按控制和等待时间计，排除渲染和通信。原有 12 次成功丢失，另有 9 次得到改善。高速运动可能在纠正前已经发生接触。
- **证据位置** §§3–5, Tables 1–4, App. D Tables 6–7
- **下一步** 加入突发延迟和中途换目标，核对首个无法撤回的物理动作。

### [SIMON](https://arxiv.org/pdf/2612.35514v1#page=8) · A · L3

把仿真里验证过的动作程序用于两种迁移。可以编译成生成器大批量采集轨迹，也可以把经验和技能直接交给真机上的编程智能体。

- **原文证据** G1 真机茶罐入盘，不再运行仿真，在线改程序。空上下文成功 5/10，载入仿真提炼的 176 条经验和 54 个技能后 9/10，其中一次由人判通过。另一路用约 60 万条仿真轨迹训练视觉语言规划器，在导航与搬箱上完成 53/60。
- **对照** ASPIRE (2607.00272)
- **边界** 茶罐两组各十次，试验间可继续学习，操作者重置场景，所记物体坐标未显示逐例匹配。真机六项在线学习的 36/60 使用各项计分规则，冰箱取罐从门已打开开始。
- **证据位置** §§III–VI, Fig. 7, Table IV, Apps. F–H, pp. 33–34
- **下一步** 固定底层跟踪器和同批留出布局，分别比较无经验、仅经验、仅技能与二者并用的首试、调整成本和旧任务回归。

### [World-model RL](https://arxiv.org/pdf/2612.35592v1#page=30) · A · L3

Agent 从视频构造任务，用世界模型试跑筛选。逐题真机结果能看出扩大训练池后哪些任务反而退步。

- **原文证据** 228 个真机任务每项 5 次。RL 前成功 474/1,140，训练 1,024 项后为 806/1,140。复算表 6，从 256 扩到 1,024 个训练任务时，65 项提高、122 项持平、41 项下降。
- **对照** PRIME (2612.33800)
- **边界** 每项训练任务的采样量固定，总采样量同步增长。每项真机测试重复相同初态。分层 Agent 的长程实验另测了四项任务。
- **证据位置** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36
- **下一步** 固定总采样量，分别改变任务数与每题起点数，对退步项换布局复测。

### [LongRua-Mech](https://arxiv.org/html/2612.36158v1#S4.SS6.p1.1) · A · L3

评测器可能在 Agent 来得及声明完成前结束回合。这会改变结束日志所能支持的结论。

- **原文证据** 作者本地 RoboDojo 的 Astra 运行成功 1,482/1,700 次，其中 1,471 次成功由评测器直接关闭动作端口。显式声明成功的 109 次只有 11 次对应成功。
- **对照** OpenRUA (2610.02459)
- **边界** 11/109 只统计有机会声明的回合，不能推断保持端口开放时的自判准确率。论文标明提交仍待官方核验。
- **证据位置** §§2–4, Table 2, §4.6, Appendix A, evidence/verify.py
- **下一步** 停止动作后保留只读判断通道，在同一组布局上单独评分完成声明。

### [Talk2Switch](https://arxiv.org/html/2612.37610v1#S3.T1) · A · L3

改令时不重置现场，能采到全新起点无法提供的状态。验收还要核对哪些效果必须保留或撤销。

- **原文证据** 1,540 次 LIBERO-Goal-Switch 试验中，SHINE 到达新目标的比例为 81.43%，满足全部指令的有 1,133 次（73.57%）。原策略直接改目标通过 150 次。真机文本测试分别通过 72 和 29 次，共各 120 次。
- **对照** LiveRUA (2612.34811)
- **边界** SHINE 还使用了切换示范。保留状态占 915 次，按序组合仅 60 次，不能分离采集器贡献。
- **证据位置** §§3–4, Tables 1–5 and published Goal-Switch rows
- **下一步** 匹配数据预算，冻结采集器，在新切换点逐类报告约束是否满足。

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

把整单、最终合格件数和单位时间产出分开。原评分器实测，丢掉再拿回同一分数不会延长进度窗口。适合作为工单评测设计参考。

- **原文证据** 按官网 165 条结果复算，11 个系统各测五项三种子。没有完整工单，9 次保留部分成品，142 次因没有新进度结束。最高平均完成度 9.26%，作者另报相对专家生产率 0.914%。
- **对照** RUABench (2612.25287)
- **边界** 推理时暂停物理，失败按整个时限计费。公开种子参与过开发，接口不同。逐回合表不含完整专家记录，无法独立确认生产率分母。
- **证据位置** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **下一步** 冻结规则与接口，在留出来料上对照两种时钟，逐件记录完成、撤销、恢复和人工介入。

### [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments) · A · L3

配对真机、暂停和连续仿真，能同时检查组均值、任务误差与选型排名。

- **原文证据** 按八个 LLM Agent 各五个任务重算。异步仿真与真机的均值差从 +7.00 降到 +3.25 个百分点，逐格平均绝对误差从 22.50 降到 20.25。仅 4 格变好，34 格不变，2 格变差。
- **对照** Demo2Eval (2612.33436)
- **边界** 20 个系统计划 3,000 次，未公布每格实际分母，未评分真机结果按零计。总榜更接近不能保证每个工位更准。
- **证据位置** How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt
- **下一步** 补齐逐次数据和缺测原因，按目标工位检验选出的系统在真机上表现如何。

### [TensorAxiom](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision) · A · L3

共享物理模型经逐任务微调后预测物理场。公开分数可以检验场预测精度，机器人仿真的开发价值则需要另一项实验。

- **原文证据** 复算 30 项，每项相对 L2 误差均最低。先逐项与从头训练比较再取中位数，降幅为 39.3%。PET-Grasp 衡量瓶身应力，RoboCFD-4D 衡量流体速度。
- **对照** Metamorphysics (2612.29337)
- **边界** 核查对象是已公布的分项指标。作者称该模型支撑 TensorOrbit，未公开连接方式或单独测量对控制的贡献。
- **证据位置** §§3.2–3.3, 4.2–4.3, 5.2–5.3, 6.2 · benchmarks JSON
- **下一步** 固定控制程序，检查物理场误差会怎样改变对真机抓稳、滑脱和释放的预测。

## 本轮增量

新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。

### 论文 · 99

- 新增 · A · L3 · [DeployBench (Factory)](https://robotdeploybench.org/)
- 新增 · A · L3 · [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0)
- 新增 · B · L3 · [Novares packing trial](https://bleu-robotics.com/blog/novares-packing-1-hour-trial)
- 新增 · A · L2 · [RoboClock](https://arxiv.org/abs/2611.32233v1)
- 新增 · A · L2 · [LIBERO-Industry](https://arxiv.org/abs/2610.16782v2)
- 新增 · B · L2 · [LIBERO-Belt](https://arxiv.org/abs/2612.25945v1)
- 新增 · B · L2 · [PhAIL · Time to success](https://arxiv.org/abs/2605.29710v1)
- 新增 · B · L2 · [SWEEP-Bench](https://arxiv.org/abs/2611.30637v1)
- 新增 · B · L3 · [RoboBuilder](https://arxiv.org/abs/2611.41336v2)
- 新增 · A · L3 · [RoboRAS](https://arxiv.org/abs/2612.12589v2)
- 新增 · A · L3 · [RF-DROPO](https://arxiv.org/abs/2612.34831v1)
- 新增 · B · L2 · [Neural Fidelity Calibration](https://arxiv.org/abs/2611.28274v1)
- 新增 · B · L2 · [ASBI](https://arxiv.org/abs/2510.15331v1)
- 新增 · B · L3 · [Swim2Real](https://arxiv.org/abs/2603.20827v2)
- 新增 · A · L3 · [Genie Sim Benchmark](https://arxiv.org/abs/2611.15020v1)
- 新增 · A · L2 · [Apple Picking · Sys-ID DR](https://arxiv.org/abs/2612.03552v1)
- 新增 · B · L3 · [RebarSim](https://arxiv.org/abs/2609.20477v1)
- 新增 · A · L2 · [X2Real](https://arxiv.org/abs/2609.27449v3)
- 新增 · S · L3 · [RUA-RSI](https://rua-rsi.github.io/)
- 新增 · S · L3 · [Raiden](https://arxiv.org/abs/2612.36361v1)
- 新增 · A · L3 · [World-model RL](https://arxiv.org/abs/2612.35592v1)
- 新增 · A · L2 · [VSAP](https://arxiv.org/abs/2612.36946v1)
- 新增 · A · L2 · [HiPhys-RSI](https://arxiv.org/abs/2612.35965v1)
- 新增 · A · L2 · [AgenDexGrasp](https://arxiv.org/abs/2612.37328v1)
- 新增 · A · L3 · [LongRua-Mech](https://arxiv.org/abs/2612.36158v1)
- 新增 · A · L2 · [ForceDuplex](https://arxiv.org/abs/2612.36391v1)
- 新增 · A · L2 · [Visual reward audit](https://arxiv.org/abs/2612.36350v1)
- 新增 · A · L2 · [Demonstration repair](https://arxiv.org/abs/2612.36489v1)
- 新增 · B · L2 · [CoMeBench](https://arxiv.org/abs/2612.36576v1)
- 新增 · B · L3 · [TempoPlan](https://arxiv.org/abs/2612.36513v1)
- 新增 · B · L2 · [HomeBody](https://arxiv.org/abs/2612.36163v1)
- 新增 · B · L2 · [Ultrasound phantom](https://arxiv.org/abs/2612.37225v1)
- 新增 · B · L3 · [FlashRobo](https://arxiv.org/abs/2612.36461v1)
- 新增 · B · L3 · [Robota-PD](https://robota-ai.github.io/robota-pd/)
- 修订 · A · L2 · [StreamingRUA](https://arxiv.org/abs/2612.37232v1)
- 修订 · B · L2 · [RPG](https://arxiv.org/abs/2610.02204v2)
- 修订 · B · L2 · [H2E](https://arxiv.org/abs/2611.16246v5)
- 修订 · S · L3 · [Smoke Before Fire](https://arxiv.org/abs/2612.24820v3)
- 修订 · A · L2 · [COHERE](https://arxiv.org/abs/2612.27471v2)
- 修订 · B · L2 · [Etak](https://arxiv.org/abs/2612.30218v2)
- 修订 · A · L2 · [LOGIC](https://arxiv.org/abs/2612.30258v2)
- 修订 · S · L2 · [TSAF](https://arxiv.org/abs/2612.32909v2)
- 新增 · A · L2 · [INVAR](https://arxiv.org/abs/2612.23888v1)
- 新增 · A · L2 · [CORES](https://arxiv.org/abs/2612.31577v1)
- 新增 · A · L3 · [OmniAct](https://arxiv.org/abs/2611.33158v2)
- 新增 · B · L2 · [EmbodiX](https://arxiv.org/abs/2612.07456v2)
- 新增 · B · L3 · [SynREACH](https://arxiv.org/abs/2612.24500v1)
- 新增 · A · L2 · [RoboRender](https://arxiv.org/abs/2610.09254v1)
- 新增 · B · L2 · [BIFROST](https://arxiv.org/abs/2607.01410v1)
- 新增 · B · L2 · [Sim–real co-training](https://arxiv.org/abs/2604.13645v1)
- 新增 · B · L3 · [ABC-Sim](https://arxiv.org/abs/2606.27375v1)
- 新增 · B · L2 · [VLK](https://arxiv.org/abs/2606.30645v1)
- 新增 · B · L2 · [MolmoB0T](https://arxiv.org/abs/2603.16861v3)
- 新增 · B · L3 · [FlashCUA](https://cmu-l3.github.io/blog/2026/flashcua/)
- 新增 · B · L2 · [CUA-Speedrun](https://arxiv.org/abs/2609.40284v1)
- 新增 · A · L3 · [LiveWorldBench](https://arxiv.org/abs/2612.08593v1)
- 新增 · B · L3 · [MiniSkydive](https://arxiv.org/abs/2612.35593v1)
- 新增 · B · L2 · [Skydive-Neo](https://arxiv.org/abs/2612.36607v1)
- 新增 · B · L3 · [DuplexCUA-Bench](https://arxiv.org/abs/2612.32416v1)
- 新增 · B · L2 · [ChronotopeGym](https://arxiv.org/abs/2611.31522v1)
- 新增 · B · L3 · [NightWatch](https://arxiv.org/abs/2611.28947v1)
- 新增 · B · L2 · [Realtime-Bench](https://arxiv.org/abs/2610.22155v5)
- 新增 · A · L2 · [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf)
- 新增 · A · L3 · [LAGEN](https://arxiv.org/abs/2612.08038v1)
- 新增 · A · L2 · [ARP-Agent](https://arxiv.org/abs/2611.05155v2)
- 新增 · B · L2 · [SocialVLA](https://arxiv.org/abs/2610.02360v1)
- 新增 · A · L2 · [Counterfactual recoverability](https://arxiv.org/abs/2612.32650v1)
- 新增 · B · L2 · [ReflexBench](https://arxiv.org/abs/2608.14379v1)
- 新增 · B · L2 · [FoosBench](https://arxiv.org/abs/2612.15836v1)
- 新增 · B · L2 · [PipeKV](https://arxiv.org/abs/2612.37657v1)
- 新增 · B · L2 · [Premover](https://arxiv.org/abs/2605.12160v2)
- 新增 · B · L3 · [EngineTailor](https://arxiv.org/abs/2611.37129v1)
- 修订 · S · L3 · [RUA-Arena](https://arxiv.org/abs/2612.37516v1)
- 新增 · S · L3 · [TouchICL](https://arxiv.org/abs/2612.37035v1)
- 新增 · S · L2 · [USDCraft v2](https://arxiv.org/abs/2612.03411v1)
- 新增 · A · L2 · [USDCraft](https://arxiv.org/abs/2610.11322v1)
- 新增 · A · L2 · [STRING](https://arxiv.org/abs/2611.39251v2)
- 新增 · A · L2 · [MXI SimWorld](https://arxiv.org/abs/2612.04911v3)
- 新增 · A · L2 · [BoTBench](https://arxiv.org/abs/2612.37604v1)
- 新增 · A · L3 · [Talk2Switch](https://arxiv.org/abs/2612.37610v1)
- 新增 · A · L2 · [LoopEngine](https://arxiv.org/abs/2612.06147v1)
- 新增 · A · L3 · [RobotArena∞ 360](https://arxiv.org/abs/2612.15479v1)
- 新增 · A · L2 · [SimNet++](https://arxiv.org/abs/2612.13621v1)
- 新增 · B · L2 · [LLScenes](https://arxiv.org/abs/2612.34577v1)
- 新增 · B · L2 · [Think SteerACT Verify](https://arxiv.org/abs/2612.24688v2)
- 新增 · B · L2 · [PhysSelf](https://arxiv.org/abs/2612.14455v4)
- 新增 · B · L3 · [Belief-grounded reasoning](https://arxiv.org/abs/2612.37187v1)
- 新增 · B · L2 · [R2S-Eval](https://arxiv.org/abs/2609.03276v1)
- 新增 · B · L2 · [Soft-body Real2Sim-Eval](https://arxiv.org/abs/2511.04665v2)
- 新增 · S · L3 · [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en)
- 新增 · A · L3 · [TensorAxiom](https://research.tensorworld.com/blog/tensoraxiom?lang=en)
- 新增 · A · L2 · [RoboAuto](https://arxiv.org/abs/2610.36533v1)
- 新增 · A · L2 · [Code-as-Policy retry study](https://arxiv.org/abs/2611.06863v1)
- 新增 · A · L2 · [TwinTrial](https://arxiv.org/abs/2612.26425v1)
- 新增 · B · L2 · [ProWorld](https://arxiv.org/abs/2610.15294v1)
- 新增 · A · L2 · [Rehearsal · Saros](https://arxiv.org/abs/2612.34257v1)
- 新增 · B · L2 · [SlotWorld](https://arxiv.org/abs/2612.32619v1)
- 新增 · B · L2 · [CLASH](https://arxiv.org/abs/2602.18707v2)
- 新增 · B · L2 · [PneuTac](https://arxiv.org/abs/2609.38418v1)

### 其他资料 · 56

- 新增 · 关联至 DeployBench (Factory) · [DeployBench · Scoring](https://github.com/robotdeploybench/deploybench/tree/ec655214f80273fed32f7e6d9e24009c2787bba3)
- 新增 · 关联至 DeployBench (Factory) · [DeployBench · Expert Dataset v1](https://huggingface.co/collections/murobotics/deploybench-expert-dataset-v1-6b22dada06fe4207fd9f5344)
- 新增 · 关联至 RoboRAS · [RoboRAS · SAEP sampler](https://github.com/Roboparty/RoboRAS/tree/af4e386d1d536855fa72247562b06811b9031a9d)
- 新增 · 关联至 RebarSim · [FrankaTwin · Sys-ID](https://github.com/tsrobcvai/frankatwin/tree/acf16009c09c99c9a2bb86050b57eb248982ba9f)
- 新增 · 关联至 RUA-RSI · [RUA-RSI · Practice worlds](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/continual.py)
- 新增 · 关联至 Raiden · [Raiden-Sim](https://github.com/TRI-ML/raiden-sim/blob/07f9be16cc6e1dc1b325002f7eb8b5718d6049f9/raiden_sim/policy/episode.py)
- 新增 · 关联至 LongRua-Mech · [LongRua-Mech · Runtime](https://github.com/LongShine-AI-Research/LongRua-Mech/blob/c08eb533495f5f38e37a67e9681c08d052bcfe67/src/longmech/evidence/verify.py)
- 新增 · 关联至 FlashRobo · [FlashRobo · Length reward](https://github.com/xiyuanyang45/FlashRobo/blob/a49d1bcf43bcba869a949ce69043b6bf63616cfa/1_post_training/flashrobo_rl/trainer/length_reward.py)
- 新增 · 关联至 TempoPlan · [TempoPlan · Frozen batches](https://github.com/hbhuiyou/TempoPlan/blob/93acc6ab760ff86e171918fdfe0d9f353b5e9b7f/docs/TEST_BATCHES.md)
- 新增 · 关联至 PRIME · [PRIME · Evaluation](https://github.com/UMass-Embodied-AGI/PRIME/blob/3fe253a9ec890403ad6899efe1576d9e7d6c6a03/configs/eval/libero.json)
- 新增 · 关联至 AuroRUA · [AuroRUA · Evaluation](https://github.com/ruili3/auro-rua/blob/9f91346d978fab1568737229beede8115c517b1b/aurorua/eval/episode.py)
- 新增 · 关联至 RDUA · [RDUA · Co-design](https://github.com/MobileLLM/RDUA/tree/061b3b8390da5efa3c354ec17f7ac6ac4e052c03)
- 新增 · 关联至 Self-demonstration · [Self-Shot · Grasp interval](https://github.com/ai-nuts/self-shot-code/blob/b6e0a8f79ca3e0b8d12678d16d76c4d30435f608/src/selfshot/recording.py)
- 新增 · 关联至 Datum · [Datum · LIBERO](https://huggingface.co/datasets/benni23/Datum-LIBERO/blob/0953836e71e361956720cdca9ffda728e8286209/README.md)
- 新增 · 关联至 PEAR · [OAR · PEAR LIBERO](https://huggingface.co/datasets/open-agentic-robotics/OpenAgenticRobotics/tree/8559eee98ad5e8ae9ed1176d8c3af5e5a017bdd0/sources/pear-libero)
- 新增 · 关联至 Fast-RUA · [OAR · FastRUA](https://huggingface.co/datasets/open-agentic-robotics/OpenAgenticRobotics/tree/8559eee98ad5e8ae9ed1176d8c3af5e5a017bdd0/sources/ora)
- 修订 · 已核对评级影响 · [Duplex C2](https://huggingface.co/datasets/robot-duplex-agent/robot-duplex-agent-c2-data/blob/336e8baf33fa90594e83c8677e4bfc72b10d05b1/20261222T1351Z-dataset/dataset/rda/libero-events/episodes.json)
- 新增 · 关联至 Duplex C2 · [Duplex C2 · Attempts](https://huggingface.co/datasets/robot-duplex-agent/robot-duplex-agent-c2-episodes/tree/a736e40cda3b600fb07556d51576bec67c1cf1bf)
- 修订 · 已核对评级影响 · [World-RUA-4B](https://huggingface.co/TuWaveGod/World-RUA-4B/tree/bb22ceaef3c10172b9ca3c75ae0edb3dd0655f10/models/formal-v1/World-RUA-4B/checkpoint-1816)
- 修订 · 已核对评级影响 · [RoboAide](https://github.com/changxuanfan/RoboAide/tree/68ad307133a84bb83980bc9fb0348bcd8ef88a2a)
- 修订 · 已核对评级影响 · [SkyRUA](https://github.com/HexaFuture/SkyRUA/tree/4d86621b3f9a926e8e60eb4e565ba274573aae50)
- 新增 · 关联至 CORES · [CORES · Parameter distributions](https://github.com/BoAi01/embodiment-scaling/blob/b46cb8546f7034bcd651fa00f577280f320f4788/media/v7/dist.json)
- 新增 · 关联至 OmniAct · [OmniAct · Arm generator](https://github.com/worldio/omniact-molmospaces/blob/8503ffe82c2825e423f6692ef63338eb2340e626/scripts/embodiments/generate_embodiment_dataset.py#L427-L505)
- 新增 · 关联至 OmniAct · [OmniAct · Action encoding](https://github.com/worldio/omniact/blob/52f73b0c8538d6f9fcfd80de761ddd1759232a8a/src/omniact/dataset.py#L364-L375)
- 新增 · 关联至 OmniAct · [OmniAct · Release index](https://huggingface.co/datasets/xiangfan00/omniact-bench/blob/28f00929c798624c7eca3ddd755af636cfc7c2a9/library/ids.txt)
- 新增 · 关联至 EmbodiX · [EmbodiVerse-110K](https://huggingface.co/datasets/embodix-project/EmbodiVerse-110k/blob/5508ad925f0a79a8e2125bf163ab2f02c5137520/README.md)
- 新增 · 关联至 SynREACH · [SynREACH · Contact data](https://huggingface.co/datasets/ntnu-arl/synreach/tree/d5311f5078b6e509e560eb6ba9d2415b4ac441ea)
- 新增 · 关联至 ABC-Sim · [ABC-Sim · Replay renderer](https://github.com/amazon-far/abc/blob/365761dea4834f081b1a5362751855738c606133/abc_sim/rendering/replay/renderer.py#L134-L147)
- 新增 · 关联至 ABC-Sim · [ABC-Sim · sim_224 manifest](https://abc-data.timehorizons.org/dataset/sim_224/manifest.json)
- 新增 · 关联至 FlashCUA · [FlashCUA · Live](https://github.com/Pranjal2041/FlashCUA/blob/98aa3f468634443458114c77ca95f7e33ae1edc1/live/session.py#L521-L554)
- 新增 · 关联至 CUA-Speedrun · [CUA-Speedrun · OSWorld-50](https://cuaspeedrun.com/)
- 新增 · 关联至 LiveWorldBench · [LiveWorldBench · Results](https://agentfrontierlab.org/LiveWorldBench/assets/data.js)
- 新增 · 关联至 MiniSkydive · [MiniSkydive · Conveyor](https://github.com/MiG-NJU/MiniSkydive/blob/1d828838ad9a9900a343149898f28bd771608701/skydive-arena/robot/simulation.js#L302-L366)
- 新增 · 关联至 DuplexCUA-Bench · [DuplexCUA · Stop rule](https://github.com/cybopal/full-duplex-cua-bench/blob/ed0290b673383629ce8f3861b922881f68a6c6a0/duplexcua/scoring/rules/stop.py#L120-L167)
- 新增 · 关联至 NightWatch · [NightWatch · Dispatch check](https://github.com/SuJQ0722/NightWatch/blob/60e47da9f00d6e4186fd9d6fb8348cd449d3c2dc/src/nightwatch/loop.py#L820-L857)
- 新增 · 关联至 Realtime-Bench · [Realtime-Bench · 1.5](https://github.com/RealtimeAgents/Realtime-Bench/blob/9426e26780687e436397e548488518951aef822e/realtime_tasks/sets/public.yaml#L1-L33)
- 新增 · 关联至 LAGEN · [LAGEN · GPU calibration](https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/blob/50d8f0aef64749a849760fc580ce3efb3c5c5e76/experiments/sim2real-calibration/report/run_returns.csv)
- 新增 · 关联至 LAGEN · [LAGEN · Burst model](https://github.com/mll-lab-nu/latency-aware-agents/blob/2420829e3dc07036d58054565ece08aee35aaff4/latency_bench/latency/burst_profile.py#L319-L380)
- 新增 · 关联至 EngineTailor · [EngineTailor · Orin timing](https://github.com/qhy991/EngineTailor/blob/a8bfdb7c42573eee6fd30c8d25c6e1ff12eab831/docs/cases/PI05-ORIN.md#L13-L35)
- 新增 · 关联至 TouchICL · [TouchICL · Paired outcomes](https://github.com/Jeffry-wen/TouchICL-Project-Page/blob/2bcb7e2b7f6e37ecf1bdd6e3d892d09e208de4ba/media/paper/results.csv)
- 新增 · 关联至 USDCraft v2 · [USDCraft · Physical checks](https://github.com/NVlabs/USDCraft/blob/8522224eb333df7752bd7b8fe291720e3e54e467/usdcraft/simulation/eval/rules.py#L28-L54)
- 新增 · 关联至 USDCraft v2 · [USDCraft · Daily-10K](https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K/blob/f798edbf3bbb97f9befe4c0d9fa5fccc799809bf/manifest.csv)
- 新增 · 关联至 Talk2Switch · [Talk2Switch · Revision scores](https://github.com/geyi-fan/Talk2Switch/blob/6fa8dd37f66a44623c57cfe31e9d707f0fb66b0f/results/results-main.js#L16-L42)
- 新增 · 关联至 RobotArena∞ 360 · [RobotArena 360 · State scorer](https://github.com/pcseanlo/RobotArena360/blob/2b1a6e586a524fd1ce83480b08f5ac28de4b5777/robotarena360/scoring/spec.py#L227-L295)
- 新增 · 关联至 Belief-grounded reasoning · [Belief update · Pushing results](https://github.com/Soil-L/Physical-intelligence-through-interaction-and-unified-belief-grounded-reasoning/blob/470f2faec1c2c0da834aa48994c4fee55ad3aecd/data/Figure%203/Figure%203g/group_summary.csv)
- 新增 · 关联至 Fast-RUA · [RUA-Scope · RoboDojo](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/30401d6a88f28a31e4dae7279ec78554efd7653c/README.md#motion-recovery)
- 修订 · 关联至 Online distillation · [Loop-RUA](https://huggingface.co/datasets/Zephyr271828/loop-rua-robodojo-rollouts/blob/4d1e77535e62cc377cccd1b7239306238eba64bb/rollout-n0of2-gen-20261218-161531/validation/summary.json)
- 修订 · 关联至 RoboAgentLab · [RoboAgentLab · Platform](https://github.com/RoboAgentLab/RoboAgentLab/blob/f12f20246b253b3387a23e4c75d9433acb9632be/packages/embodied/src/infra/gate.ts#L588-L610)
- 修订 · 关联至 PyRUA-Lean · [PyRUA-Lean · GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/924b4157f7e78f4c54ef61d6fa8e018e58d0052d/src/pyrualean/arms.py#L266-L287)
- 新增 · 关联至 RUA-Arena · [RUA-Arena · Custom harness](https://github.com/xwzhang221/RUA-Arena/blob/584890f13ae267666bf3018e0b3cd89fa7b4870e/rua_arena/harness/harness_api.py#L45-L79)
- 新增 · 关联至 Robota-PD · [Robota-PD · PEAR replication](https://github.com/robota-ai/robota-pd/blob/e7aba556728a79a6d2b3c063b8c1cb9a0b149552/index.html#L309-L324)
- 新增 · 关联至 PRIORA · [PRIORA · Final action](https://github.com/EchO-NN/PRIORA/blob/569ecdae667296238d2df0dbd94f9b3af722b078/priora/robocoliseum/finish.py#L1-L25)
- 新增 · 关联至 TensorOrbit · [TensorOrbit · program revisions](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/zipper/console.json?v=183ddaf5f808)
- 新增 · 关联至 TensorOrbit · [TensorOrbit · action trajectories](https://research.tensorworld.com/blog/tensororbit?lang=en#fine-grained-action-control)
- 新增 · 关联至 TensorAxiom · [TensorAxiom · field errors](https://research.tensorworld.com/blog/tensoraxiom?lang=en#errorTitle)
- 新增 · 关联至 SlotWorld · [SlotWorld · air hockey referee](https://github.com/slotworld/slotworld/blob/0311a0876fe51c34de1fd17048e0b75d2fc2c6d4/slotworld/airhockey/env.py#L211-L268)
