# GPT 审查报告 · poster_text_v3

> GPT (Codex CLI) 只读审查，2026-12-08。45,453 tokens。

## 1. 数字核对

审查期间 v3 有更新。以下以复读确认的最新版本为准，SHA‑256 开头为 `827ADFB7`。 [poster_text_v3.md](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/poster_text_v3.md)

| 位置 | 正文写的 | 数据里的 | 结论 |
|---|---|---|---|
| 第 9、15、42、48 行 · 样本量 | 总计 `456`，训练 `319`，验证 `68`，测试 `69`，合并重训 `387` | `319+68+69=456`，`319+68=387`。 [results.md 第 3 行](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/results.md:3) | 一致 |
| 第 9 行 · 切分比例与标签 | `70%/15%/15%`，`{0, 1}`，各组类别比例相同 | 实际切分 `69.96%/14.91%/15.13%`，标签为 `0/1`。由验证指标可复算验证集正例 `25/68`，测试集正例为 `25/69` | 名义比例和标签一致。类别比例接近，“the same class ratio”不准确 |
| 第 9、42、48 行 · 实验次数 | 三个模型家族，各六组，共 `18` 组，最终测试一次 | 验证表各六组，最终模型在合并训练和验证集后测试一次 | 一致。训练和验证的措辞另见第 4 节 |
| 第 15、30、42 行 · 类别数量与基线 | `288` 完好、`168` 失败，`63%/37%`，全预测 `0` 的准确率为 `63%` | 四个来源均未报告全量类别计数。按正文计数可算出 `63.16%/36.84%`。测试集全预测 `0` 则为 `44/69=63.77%` | 全量计数无法核实。正文百分比算术正确，基线需注明适用范围 |
| 第 15、19–30、36 行 · 输入与缺失值 | `11` 个预测变量。五列缺失数为 `4/3/2/1/1`，其余列及标签均为 `0` | 系数表涉及 `8` 个数值变量、`2` 个类别变量，无 `inspector_id`。来源未列原始缺失统计 | `11` 含 ID，实际模型输入是 `10` 个原始变量。缺失数均无法核实 |
| 第 15、20、25、36 行 · 描述统计与截尾 | `vibration_exposure` 范围 `4.74–5.25`、均值 `4.96`、SD `0.08`。`material_flexibility` 均值 `32.6`、第 `75` 百分位 `34.0`、最大值 `91.2`、上限 `40` | 四个来源均未报告这些统计量或截尾阈值 | 无法核实 |
| 第 28–29、36 行 · One-hot 列数 | 两个变量各 `4` 类，各生成 `4` 列，共 `8` 列 | 系数表列出 `inspection_season` 的 `4` 列和 `inspection_window` 的 `3` 列，共 `7` 列。它无法确认原始 `inspection_window` 的类别总数。 [table_importance.csv 第 10 行](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/table_importance.csv:10) | **编码列数不符，`4→3`、`8→7`** |
| 第 42 行 · 超参数 | LR 的 `C=0.01/0.1/1/10` 与 `L1/L2`。DT 的深度 `3/5/7/None`、叶节点最小样本数 `1/2/5/10`、`ccp_alpha=0/0.01`。MLP 的四种层宽、`alpha=1e-4/1e-3`、学习率 `0.001/0.01` | 所列 `C`、罚项、深度、叶节点样本数、层宽、`alpha` 和学习率均出现。`ccp_alpha` 只显式记录 `0.01`，未记录 `0`。 [table_hyperparams.csv](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/table_hyperparams.csv) | 已列参数值基本一致。`ccp_alpha=0` 未获证实 |
| 第 42 行 · 最终入选 LR | `C=0.1, L2`，F1 `0.960`，ROC‑AUC `0.987` | 同一配置的 F1 `0.960`、AUC `0.986977`。LR 家族最高 AUC 为 `0.992`，对应 `C=1` 和 `C=10` 的 L2 配置，两者 F1 均为 `0.941` | 按 F1 入选及其对应 AUC 均正确。若指家族最高 AUC，`0.987` 不对 |
| 第 42 行 · DT 最佳分数 | F1 `0.898`，AUC `0.953` | 两个并列最高 F1 `0.898` 的配置，AUC 分别为 `0.950` 和 `0.944`。AUC `0.953` 那组的 F1 为 `0.846` | **把不同配置的分数配在一起了** |
| 第 42 行 · MLP 最佳分数 | F1 `0.906`，AUC `0.980` | 两个并列最高 F1 `0.906` 的配置，AUC 均为 `0.972`。AUC `0.980` 那组的 F1 为 `0.898` | **把不同配置的分数配在一起了** |
| 第 48 行 · 测试指标 | F1 `0.844`、AUC `0.942`、accuracy `0.899`、precision `0.950`、recall `0.760`。段末重复 `0.76`、`0.95` | 依次为 `0.844444`、`0.941818`、`0.898551`、`0.95`、`0.76`。 [results.md 第 29 行](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/results.md:29) | 全部一致，舍入正确 |
| 第 48 行 · 混淆矩阵 | `2×2`，TN `43`、FP `1`、FN `6`、TP `19` | 对应四格完全相同，合计 `69`。 [results.md 第 43 行](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/results.md:43) | 全部一致 |
| 第 54 行 · LR 系数与赔率 | 未直接列三个系数。称 `surface_debris` 每变化一单位，赔率变化 `91.7%` | `surface_debris=0.6506`、`asset_density=0.6064`、`vibration_exposure=0.0815`。`exp(0.6506)−1≈91.7%`。 [table_importance.csv 第 6 行](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/table_importance.csv:6) | 百分比算对了。适用条件是标准化后的特征**增加**一单位，且其他变量不变 |
| 第 15、19、54 行 · Inspector | ID `1–11`，准确率 `0.667`（7 号）至 `1.000`（3 号） | 测试表覆盖 `1–11`。7 号 `4/6=0.667`，3 号 `10/10=1.000`。1、2、5、9、11 号也为 `1.000`。 [table_inspector_bias.csv](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/table_inspector_bias.csv) | 范围和示例正确，上限有并列 |

课程号、学号、节号及参考文献编号、年份、卷期和页码与 v2 一致。四个实验来源无法独立核验这些信息。

## 2. 无依据的论断

- **第 9、15、19–30、36 行 · 数据与预处理细节。** 四个来源未记录分层抽样的实际执行、原始类别及缺失统计、是否做过过采样、训练中位数和类别众数填补、截尾阈值、缩放范围或整条 `Pipeline` 的拟合过程。系数表能支持 ID 未出现在最终 LR 的输出特征中，也能看到类别编码列。正文的 “validation and test stats never leak” 需要拟合流程支撑，单凭使用 `Pipeline` 无法保证。
- **第 15、36 行 · “oversampling is not needed” 和 “Before-and-after histograms show…”** 没有过采样对照实验，也没有前后直方图。若确实按 `40` 截尾，低于 `40` 的值在截尾这一步会保持原值。这是规则本身的推论。
- **第 42 行 · 模型配置与选择。** 结果表未记录 `lbfgs`、`liblinear` 或 MLP 的 early stopping。最终配置确实有最高验证 F1，但来源没有交代 F1 与 ROC‑AUC 如何共同决定排序。
- **第 48 行 · 现场成本与部署。** 派人检查完好资产会浪费多少预算、漏报会不会引发水电故障、部署应该如何权衡召回与精确率，均未测试。`0.76` 和 `0.95` 是同一次测试的指标，来源没有阈值扫描或现场数据支撑这项部署结论。
- **第 54 行 · 三类模型都把两个特征排在首位。** 唯一的特征重要性来源是 LR 系数表，没有树模型重要性或 MLP permutation importance。按 LR 系数绝对值，`surface_debris` 和 `asset_density` 是**数值特征**前两名。计入类别编码后，`inspection_season_summer`（`1.1413`）居首，`inspection_season_winter`（绝对值 `0.6367`）也高于 `asset_density`（`0.6064`）。“failure drivers”还把模型关联写成了失效成因。
- **第 15、54 行 · `vibration_exposure` 因为原始 SD 小，所以信号弱。** 原始尺度上的 SD 无法推出预测价值，尤其正文还称做了标准化。`0.0815` 支持的说法限于它在这次 LR 中的系数较小。来源没有消融或跨模型结果支撑“adds minimal signal”。
- **第 54 行 · “a measurable bias across staff”。** 数据只显示按人员分组的测试准确率不同，每组仅 `1–11` 条。没有组间不确定性估计，也没有控制资产类型、案例难度或标签差异，无法归因到人员偏差。
- **第 54 行 · “Linear models are also easier to check.”** LR 可以直接查看系数。来源没有比较工程人员审查两种模型的效果或难度。

## 3. AI 腔残余

按六段英文正文计，排除标题、表格和参考文献，v3 共 **38 句，平均 15.9 词，最长 24 词**。数字和参数按空格计入。v2 平均 **23.6 词**。v3 已经短于目标平均值 **20–25 词**，句长没有超标，主要问题是短句之间重复和推论接得太快。 [poster_text_v2.md](C:/Users/33239/Documents/deepseek-harness/default-workspace/ml-assignment/poster_text_v2.md)

- “All three model families—linear, tree, and neural—rank `surface_debris` and `asset_density` as the main failure drivers.” 紧接着是 “Logistic Regression weights, Decision Tree `feature_importances_`, and Neural Network permutation importances all put them on top.” 两句都在说同一排名，第二句换了一套术语，却没有补上具体名次或数值。
- “By contrast, `vibration_exposure` adds minimal signal because its 0.08 standard deviation leaves little spread.” “0.08 standard deviation” 和 “little spread” 重述同一个观察，第 15 行也已讲过。尾部因果关系让整句看起来像模板式解释。
- “In practice, those errors cost very differently.” 接着两句把假警报写成必然浪费预算、把漏报写成必然发展到水电中断。句子很短，读起来仍像套用应用场景的模板。
- “That means deployment favours recall (`0.76`) while keeping precision at `0.95`.” “That means” 把上文的设想直接接成部署决定，括号里的两个值又重复了同段开头。

**文风还得改一轮。** 重点是合并重复句，把实测结果和推测写清楚。

## 4. 硬伤

- **训练与验证混写。** 第 9 行 “We trained 18 models … on validation” 和第 42 行 “We trained 18 candidates on the validation split” 字面上都在说用验证集训练。如果实际流程是训练集拟合、验证集比较，两处都写错了，直接影响读者对验证分数的理解。
- **模型排名口径不清。** “Best validation scores” 将各家族的 F1 和 AUC 并排放在括号里，读者会将它们理解为同一配置的结果。DT 和 MLP 两组配对错误。“selected models by F1 and ROC-AUC” 还留下两个指标如何排序的歧义。
- **把 ID 的数值比例当成模型效应。** “inspector 11 is eleven times inspector 1” 缺少可解释的计量对象。把名义 ID 当连续数值会引入人为顺序和距离，但无法据此断言人员、风险或预测效应相差十一倍。
- **赔率解释漏了方向、尺度和条件。** “Each unit change” 没说增加还是减少，也没说是标准化后的模型输入。`91.7%` 对应在其他变量不变时，该输入增加一单位的**赔率增幅**。它描述的是赔率，无法直接读成失效概率的增幅。
- **类别术语与时态。** 两个输入变量的 “4 classes” 容易和 `failure` 的目标类别混淆，输入项用 `categories` 或 `levels` 更准确。第 36 行 “we capped” 紧接 “We drop”，同一段叙述本次实验时态不一致。
- **Precision 和 recall 没有说反。** Precision = `19/(19+1)=0.950`，recall = `19/(19+6)=0.760`。没有发现明显拼写错误。

## 总评

**有硬伤必须先修**，优先修正验证分数错配、编码列数和训练用集的表述，再收紧特征归因、人员偏差和部署结论。
