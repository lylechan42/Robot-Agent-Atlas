# 哪些起点双方都没见过？

仿真可以让两个控制器从同一状态出发。要判断泛化能力，还得知道双方何时第一次见到这个状态，后来又据此改过什么。

[mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L196) · [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) · [原始证据与复算](audit/README.md)

## 同一张榜单，两套留出集

[Native-RUA](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-libero-eval-results/blob/4ed5001bbb59404ec51ec8ff6cdd121a32b9437e/README.md) 和 [PyRUA-Coder](https://github.com/Littleor/RUA-Leaderboards/blob/5cce9f3166d46007e86b2b380c34ada27a8a3d51/data/libero/agents.json#L160-L272) 都跑了 LIBERO 的 2,000 个样本。前者成功 1,895 次，后者成功 1,796 次。按编号配对，只有前者成功的有 183 局，只有后者成功的有 84 局。

但双方都没见过的起点有 **0 个**。Native 留出编号 0–9，PyRUA 留出 40–49。各自的考题都进了对方的训练集或验证集。两边用的传感器、工具和推理预算也不同。单看各自的留出分数，无法判断谁更能应对新起点。

## 换一套执行框架，哪些任务得了分，哪些丢了分？

[mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) 的每组对照固定模型和机器人接口，两侧都要自行宣布完成。开发者在选择框架配置时，留出了同一批 40 项任务中的 1,600 个起点。我们把正式配置与模型自带的终端智能体逐局配对。

| 模型 | 仅 mini-RUA 成功 | 仅原框架成功 | 净增 |
| --- | --- | --- | --- |
| GPT-6 Astra | 287 | 147 | +140 |
| GPT-6.2 Astra | 186 | 157 | +29 |
| Opus 5.5 | 310 | 212 | +98 |
| Opus 5.6 | 60 | 52 | +8 |

Opus 5.6 净增 8 局，实际有 112 局结果不同。每个起点每侧只计一次，还需重复采样才能分辨随机波动与稳定回退。正式配置只给 GPT-6 Astra 增加了结束复核，因此这里比较的是整套配置。

## 如果由智能体自己决定保留哪版改动

[DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L196) 的五次修改都通过了练习任务的验收。但在每项任务测五个场景的独立测试中，第三次修改后，未见单步任务成功率从 19% 降到 16%。换一批新场景，每项测 20 次，只比初版和末版，单步成功率从 12.0% 升到 26.3%，多步最终只到 3.1%。整个开发过程只跑了一次，控制程序和改程序的方法同时变化，尚不清楚各自贡献多大。

[抽屉实验](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) 检查的是仿真本身。给抽屉补上闭合力后，预先指定的对照里有 2/24 次结果翻转。把探索时用过的起点加进来，变成 11/48。另一位评审换新起点，报告的是 0/24。前两组有逐例记录可复算，最后一组只见汇总。仿真确实少了一股力，它会不会改变结果还取决于夹爪怎样施力。

## 除了起点编号，仿真平台还该记什么？

对每个版本，记录哪些起点用于训练、筛选改动和最终验收，并保存同一起点改动前后的结果。一旦某次失败指导了下一轮修改，就把它留下做回归测试。下一次要判断泛化能力时，再抽一组新起点。
