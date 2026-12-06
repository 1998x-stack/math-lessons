# Math Lessons · 数学交互式课程库

> 先证明，再可视化；先理解，再迁移。面向小学、初中、高中、奥数、A-Level 与跨学段探索的离线交互课件库。

[网站首页](index.html) · [数学思想与模型](models/index.html) · [知识点浏览](topics.html) · [题库](data/exercises/) · [知识目录](data/topics/) · [专项](data/collections/) · [开发规范](AGENTS.md)

## V0.4.1 · V2.9 全量课件重构

**1,138 知识点 · 19 份原题与综合课件 · 10 个数学思想阅读专题 · 10 个逐页课堂版 · 29 个独立修订提交。**

[统一课堂资源库](classrooms.html) · [逐课件提交清单](data/refactor/v29-report.json) · [Skill 版本锁](.pi/skills/skill-lock.json) · [升级与 Reflexion 文档](docs/skill-upgrade-v29.md) · [迁移 CI](https://github.com/1998x-stack/math-lessons/actions/runs/47615686692)

最新上游 V2.9 的 84 个文件已完整固定在 `.pi/skills/math-html-lesson/`。十个旧静态课件加入题目专属首屏、显式 MathML 公式跨度、共享 Ink 与键盘路由；八个已升级的教师版及30页空间向量专题保留原有渲染器和实验，逐一回归。模型采用双形态：原有阅读实验页 + 新增逐页课堂版。所有课件仍为 draft，未作独立数学审稿及人工逐页视觉验收；自动化门禁不代表教学认证。

| 数学思想 | 阅读与实验 | 逐页课堂 |
| --- | --- | --- |
| 向量统一模型 | [阅读版](models/vector-unification/index.html) | [课堂版](models/vector-unification/classroom.html) |
| 二次型统一模型 | [阅读版](models/quadratic-unification/index.html) | [课堂版](models/quadratic-unification/classroom.html) |
| 导数抽象统一模型 | [阅读版](models/derivative-abstraction/index.html) | [课堂版](models/derivative-abstraction/classroom.html) |
| 对称性与不变量 | [阅读版](models/symmetry-invariance/index.html) | [课堂版](models/symmetry-invariance/classroom.html) |
| 等价转化与消元 | [阅读版](models/equivalence-elimination/index.html) | [课堂版](models/equivalence-elimination/classroom.html) |
| 参数分离与临界状态 | [阅读版](models/parameter-critical/index.html) | [课堂版](models/parameter-critical/classroom.html) |
| 离散差分与递推 | [阅读版](models/discrete-recurrence/index.html) | [课堂版](models/discrete-recurrence/classroom.html) |
| 构造法与反证法 | [阅读版](models/construction-contradiction/index.html) | [课堂版](models/construction-contradiction/classroom.html) |
| 数形结合与可行域 | [阅读版](models/graph-feasible-region/index.html) | [课堂版](models/graph-feasible-region/classroom.html) |
| 极端原理与边界分析 | [阅读版](models/extremal-boundary/index.html) | [课堂版](models/extremal-boundary/classroom.html) |

## V0.4 · 首屏数学情境与课件分类（历史记录）

新增教师版 PDF 8 道填空题 / 67 页，总计18份习题课件。每题均为独立离线 HTML，首页呈现完整原题对象与约束、已知与所求，不提前泄露答案，保留 MathML、逐页 Ink 批注、统一快捷键与最后一页迁移练习。 [课件库](exercises.html) · [教师版专项数据](data/collections/shanghai-teacher-sprint-fill.json) · [分类体系](docs/lesson-classification-v04.md) · [本轮 QA](docs/v0.4-opening-qa.md)。

| 专题 | 来源（教师版 PDF） | 页数 |
|---|---|---:|
| [双曲线的中点与对称轴](lessons/senior/SH-TEACHER-SPRINT-P01-Q11/lesson.html) | 七宝中学 · 第11题 · p1 Q11 | 9 |
| [逆序对：把复杂数列压缩成 1 和 2](lessons/senior/SH-TEACHER-SPRINT-P01-Q12/lesson.html) | 七宝中学 · 第12题 · p1 Q12 | 9 |
| [分段函数：射线倾角与取值范围](lessons/senior/SH-TEACHER-SPRINT-P10-Q11/lesson.html) | 华师大一附中 · 第11题 · p10 Q11 | 9 |
| [三角零点：周期之外还有半周期](lessons/senior/SH-TEACHER-SPRINT-P11-Q12/lesson.html) | 华师大一附中 · 第12题 · p11 Q12 | 9 |
| [向量双层最值：圆与切线](lessons/senior/SH-TEACHER-SPRINT-P19-Q11/lesson.html) | 南洋模范 · 第11题 · p19 Q11 | 8 |
| [分段函数零点：两个计数器相加](lessons/senior/SH-TEACHER-SPRINT-P19-Q12/lesson.html) | 南洋模范 · 第12题 · p19 Q12 | 8 |
| [空间向量：投影为何可能反向](lessons/senior/SH-TEACHER-SPRINT-P28-Q11/lesson.html) | 2022学年第一学期质量调研 · 第11题 · p28 Q11 | 7 |
| [相关变化率：从匀速到变速](lessons/senior/SH-TEACHER-SPRINT-P28-Q12/lesson.html) | 2022学年第一学期质量调研 · 第12题 · p28 Q12 | 8 |

分类采用学段、原 taxonomy 领域、知识点 ID、数学思想 ID（建议映射）、试卷来源与题号五维检索，避免重复存放课件。18份包含历史10份，全部仍为草稿待完整独立验收。

## V0.3 数学思想与解题模型

**10 个专题 · 30 个子模型 · 39 条模型—案例关联 · 10 个交互实验 · 10 道原创迁移练习。**

| 专题 | 子模型 | 案例关联 |
| --- | ---: | ---: |
| [向量统一模型](models/vector-unification/index.html) | 3 | 3 |
| [二次型统一模型](models/quadratic-unification/index.html) | 3 | 5 |
| [导数抽象统一模型](models/derivative-abstraction/index.html) | 3 | 4 |
| [对称性与不变量](models/symmetry-invariance/index.html) | 3 | 4 |
| [等价转化与消元](models/equivalence-elimination/index.html) | 3 | 4 |
| [参数分离与临界状态](models/parameter-critical/index.html) | 3 | 3 |
| [离散差分与递推](models/discrete-recurrence/index.html) | 3 | 3 |
| [构造法与反证法](models/construction-contradiction/index.html) | 3 | 4 |
| [数形结合与可行域](models/graph-feasible-region/index.html) | 3 | 4 |
| [极端原理与边界分析](models/extremal-boundary/index.html) | 3 | 5 |

跨教材知识点、不同试卷通过有理由的 direct / analogy / contrast 关联；每个专题含推导、识别信号、反例边界、参数实验与末尾练习。39 条是关联边，不是39道独立试题。本轮七专题复用已有试卷习题，不虚构来源。所有模型仍为 draft。[扩展报告](docs/model-expansion-v03.md) · [模型架构](docs/model-architecture.md)。

## GitHub Pages

目标地址：https://1998x-stack.github.io/math-lessons/ （仓库 Pages 已启用；最新发布版本以 Actions 实际部署为准）。在 [Settings → Pages](https://github.com/1998x-stack/math-lessons/settings/pages) 选择 GitHub Actions；首次启用后运行 [Pages workflow](https://github.com/1998x-stack/math-lessons/actions/workflows/pages.yml)。[部署与验收说明](docs/pages-setup.md)。部署状态须以实际 Actions 及 HTTP 结果为准。

## 首批交付

从上传的高三冲刺 PDF 中选取 10 道完整小题，每题6页，最后一页为独立变式。题面已按 PDF 原页校对，独立公式推导和答案核对随结构化记录保存。当前标记 draft，未冒充完整视觉与浏览器验收。

| 课件 | 原卷位置 | 领域 |
| --- | --- | --- |
| [三角形整数正切](lessons/senior/SH-SPRINT-P01-Q11/lesson.html) | PDF p1 Q11 | 三角学 |
| [圆盘上的绝对值最值](lessons/senior/SH-SPRINT-P01-Q12/lesson.html) | PDF p1 Q12 | 向量 |
| [V形曲线与动圆交点](lessons/senior/SH-SPRINT-P02-Q11/lesson.html) | PDF p2 Q11 | 解析几何 |
| [周期偶函数的总变差](lessons/senior/SH-SPRINT-P02-Q12/lesson.html) | PDF p2 Q12 | 函数与数列 |
| [偶函数与绝对值不等式](lessons/senior/SH-SPRINT-P02-Q15/lesson.html) | PDF p2 Q15 | 函数与数列 |
| [正弦值去重与子集计数](lessons/senior/SH-SPRINT-P02-Q16/lesson.html) | PDF p2 Q16 | 组合与计数 |
| [对数方程的真实值域](lessons/senior/SH-SPRINT-P04-Q11/lesson.html) | PDF p4 Q11 | 函数与数列 |
| [向量圆轨迹与正交投影](lessons/senior/SH-SPRINT-P04-Q12/lesson.html) | PDF p4 Q12 | 向量 |
| [等差数列前n项和的离散最值](lessons/senior/SH-SPRINT-P04-Q15/lesson.html) | PDF p4 Q15 | 函数与数列 |
| [通项最值与前缀和最值](lessons/senior/SH-SPRINT-P06-Q15/lesson.html) | PDF p6 Q15 | 函数与数列 |

## 数据架构

```text
math-lessons/
├── data/
│   ├── topics/<stage>/<track>.jsonl  # 继承 math-notes ID、完整记录
│   ├── taxonomy.json
│   ├── curricula/
│   ├── exercises/<stage>/<exercise-id>.json
│   ├── collections/<collection-id>.json
│   ├── lessons.json                 # 可重建索引
│   └── upstream-snapshot.json
├── .pi/skills/math-html-lesson/     # 固定上游 V2.9 完整 Skill
├── data/classroom-index.json         # 可重建课堂资源索引
├── models/<model-id>/
│   ├── index.html                    # 阅读与实验
│   ├── classroom.html                # 逐页课堂
│   ├── classroom-storyboard.json
│   └── classroom-qa.json
├── schemas/                         # topic、exercise、storyboard
├── lessons/<stage>/<exercise-id>/
│   ├── storyboard.json
│   ├── lesson.html                  # 离线单文件
│   ├── qa.json
│   └── revision-v29.json             # 修订记录与 SHA-256
├── templates/deck.html              # 固定上游模板的适配版
├── tools/                           # 数据与课件检查
├── docs/
├── AGENTS.md
└── index.html                       # 静态入口
```

## 知识目录与发布策略

原始来源 [math-notes @ 69c60d2](https://github.com/1998x-stack/math-notes/tree/69c60d2ce406d56aac4946983912cec02ac977e2)；全部 22 个 topic JSONL 分片，共 1,138 条。保留原始字段与 ID，不复制历史 PNG、笔记成品或独立公式库。上游知识状态不代表课件状态。习题可关联多知识点，专项仅按 ID 引用，不重复复制题目。来源页与题号不可改写，题干有歧义则阻塞。

历史模板来自 [V2.5.1](https://github.com/1998x-stack/math-html-lesson/tree/48832ee9fcc6d0cac97c2a336075f82bbb86e866)；当前课件统一使用固定 [V2.9](https://github.com/1998x-stack/math-html-lesson/tree/29c8e94e39f04544618faf95b5a2ccb79002c175) 首屏规范；末页 practice 为硬约束。未完成完整 QA 的作品不标记 published。直接打开 HTML 文件无需 CDN。首页可用于 GitHub Pages；仓库设置是否启用 Pages 须另行核实。

## 本地开发

```bash
python tools/build_catalog.py --check
python tools/build_models.py --check
python tools/build_classroom_catalog.py --check
python tools/build_site.py
python tools/validate.py
node tools/check_storyboard.cjs lessons/senior/SH-SPRINT-P01-Q11/storyboard.json lessons/senior/SH-SPRINT-P01-Q11/lesson.html --new-deck
python -m http.server 8000
```

新增课件后执行 `python tools/build_catalog.py` 与 `python tools/build_classroom_catalog.py` 重建索引。知识点浏览需要 HTTP 服务，单题 HTML 可离线打开。

新增课件：原题锁定 → 数学账本 → topic IDs → 分镜 → HTML → 四层 QA → 重建目录；不为缺少作品的知识点批量生成空课件。详情见 AGENTS.md。
