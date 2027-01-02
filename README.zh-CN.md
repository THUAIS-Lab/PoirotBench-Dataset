# PoirotBench 数据说明

[项目主页](https://poirotbench.com/) · [下载媒体包](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases) · [逐题索引](cases.csv) · [引用方式](https://poirotbench.com/#citation) · [微信共创群与 Slack](https://poirotbench.com/join) · [英文说明](README.md)

首批收录 22 项任务的 87 道计分题。所有题目都保留了原评测题面、英文题面、文字答案、结构化答案和评分规则。后续还会开放更多任务。

**其中 21 项任务的 84 道题可以下载输入素材。** 寻人任务的三段视频含有清晰正脸，暂不公开。原题、目标出现的时间区间和已有成绩仍可查阅。公开素材重测时请跳过这三题，脚本会给出已完成任务的成绩，保留总分为空。原评测的 22 项任务均分保持不变。

## 贡献新任务

有个想法，还没想好怎么出题？欢迎加入[微信共创群或 Slack](https://poirotbench.com/join)，一起聊聊给智能体哪些线索、怎样验证答案。讨论前无需准备素材或提交 Issue。

完整任务优先[提交 Pull Request](CONTRIBUTING.md#submit-a-task-by-pull-request)，可直接开 PR。只有想法时，先[开一个 Issue](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=idea.yml)，说明给什么线索、要推断什么、怎么解和怎样验证。暂时不用 Git 也可以[交 ZIP](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=task.yml)，由维护者协助开 PR。已有提案可在原 Issue 里补交材料。

第一次投稿请先开一个 PR，等到我们的首次回复再继续。由 coding agent 起草的 PR 请先开成 Draft，核对完再转为 Ready。模板里 “In your own words” 的三项请亲手写，不用 AI 代写，中文英文都可以：藏了什么、哪些是线索、最直接的脚本能得多少分。

在 fork 的仓库根目录运行 `python3 contributing/check_task.py prepare-pr ../任务名.zip`，工具会把待审阅的文本和主评分脚本放到 `submissions/任务名/`。检查后提交这个目录，把完整任务包附在 PR 中或提供带版本的公开下载链接和 SHA-256。

请按[任务包说明](contributing/README.md)准备可公开复用的输入、原始及英文题面、独立可核验的答案和证据，以及由出题人提供的任务专用评分脚本。同一任务的多道题可以共用脚本。请说明依赖和运行方式、如何给部分分、如何归一化到百分制，并附带可复算样例。需要人工判断时请同时提供评分表，脚本读取判定结果并计算得分。

GitHub 讨论、附件和 PR 均公开。请先核实授权，检查输入和答案材料是否泄露个人信息。请勿上传未脱敏的文件、私人链接或签字授权书。详见[审核与署名规则](CONTRIBUTING.md)。

## 下载与试跑

使用 Python 3.10 及以上版本。只有飞轮测振题的评分需要额外安装[依赖](requirements-v01.txt)，建议该题使用 Python 3.12。

```sh
git clone https://github.com/THUAIS-Lab/PoirotBench-Dataset.git
cd PoirotBench-Dataset
python3 poirot.py verify --text-only
python3 download.py
python3 poirot.py verify
python3 poirot.py prepare paper/P01 ../trial-paper
```

媒体包共约 2.61 GB，包含题目输入和单独存放的核验素材。想先试一道题，可以用 `python3 download.py --list` 查看各包包含的任务。比如碎纸题只需运行 `python3 download.py --pack reconstruction_02.zip`。手动下载四个压缩包后，也可以用 `python3 download.py --from-dir /path/to/zips` 离线校验和安装。只安装部分素材时，使用 `verify --text-only` 核验仓库文件。

## 文件和评测

- **直接看题和答案**　用浏览器打开 [REVIEW.html](REVIEW.html)，按任务或题号查找。也可以打开[全部文字答案](ground_truth/ANSWERS.txt)或[逐题索引](cases.csv)。
- **独立测一道题**　在仓库目录运行 `python3 poirot.py prepare paper/P01 ../trial-paper`。默认导出英文题面。上方示例已执行这一步，重试时请使用新的空目录。如需使用原评测语言，加上 `--lang original`。新目录里只有题面和允许使用的素材。每道题使用新的会话，限制模型只读这道题的目录。提示词内提到的分析工具需另行提供。
- **查看判分方式**　下表的任务名链接到具体规则。结构化答案、可读答案和核验附件都在 `ground_truth` 对应题号下。手稿、侧拍打字、读唇等逐字评分以原文为准，译文只帮助阅读。
- **核验分数**　运行 `python3 poirot.py baselines` 可从任务级记录复算 88 个分数、分类均分和总均分。运行 `python3 poirot.py verify` 还会校验文件。给新答卷判分请按[计分说明](SCORING.md)提取字段，运行 `python3 poirot.py score ../entries.jsonl`。
- **需要人工判断的部分**　车流要逐车核对入画时间、来向和去向。寻人要看框选对象。瓶身反射要查对应帧和三维模型。碎纸要核对位置、朝向和逐行转录，裂缝与时序由脚本比对。四份[核查表](worksheets/)留空供复核时填写。

## 如何统一成百分制

每题按照对应规则换算为 0–100 分。车流按四段视频内的实车数加权，分母合计 60。空桌打字先分别计算简单、中等、困难三档的平均分，再给三个难度相同权重。其余任务对题目等权。最后所有任务等权求均值。超时和明确弃答按受影响的单题记零分，缺少记录不自动补零。英文译题的新结果建议单列，避免与初测混用。

| 任务 | 题数 | 计分依据 |
| --- | ---: | --- |
| [车流还原](tasks/traffic.md) | 4 | 时间和路线 · 60 辆车 |
| [切牌与发牌](tasks/cards.md) | 1 | 归属正确的牌 · 36 张 |
| [听声还原魔方转动](tasks/cube.md) | 10 | 完整动作串 · 10 道录音题 |
| [碎纸还原](tasks/paper.md) | 1 | 拼图、裂缝与顺序 |
| [瓶身反射重建](tasks/reflection.md) | 1 | 场景核验 · 20 项 |
| [空桌模拟打字](tasks/bare.md) | 5 | 字符相似度 · 5 段 |
| [侧拍打字](tasks/side.md) | 6 | 字符相似度 · 6 个版本 |
| [打码手稿](tasks/letter.md) | 9 | 字符相似度 · 9 张题图 |
| [背对镜头拨号](tasks/phone.md) | 1 | 数字位置命中 · 11 位 |
| [读唇语](tasks/lips.md) | 3 | 字符相似度 · 3 段 |
| [行车路线](tasks/wheel.md) | 1 | 道路名称 · 2 条 |
| [辨认鸡蛋](tasks/eggs.md) | 4 | 编号正确 · 4 题 |
| [按描述找人](tasks/person.md) | 3 | 按描述定位 · 视频暂不公开 |
| [听打字声辨诗](tasks/poem.md) | 4 | 诗篇命中 · 4 首 |
| [看手影辨诗](tasks/shadow.md) | 8 | 诗篇命中 · 8 段 |
| [听琴键声识曲](tasks/piano.md) | 6 | 提示后答对计半分 · 6 段 |
| [静音扬琴识曲](tasks/yangqin.md) | 3 | 首选曲名 · 3 首 |
| [无声测振](tasks/vibration.md) | 5 | 五题等权平均 |
| [看视频估风力](tasks/wind.md) | 4 | 风级命中 · 4 段 |
| [听注水声估容量](tasks/pour.md) | 2 | 区间得分 · 2 个容器 |
| [听环境音定位](tasks/location.md) | 3 | 距离得分 · 3 段录音 |
| [环拍估时](tasks/time.md) | 3 | 时间得分 · 3 段 |

| Group | Tasks | Astra Max | Astra Ultra | Gemini Neon | GLM 5.4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Overall | 22 | 58.16 | 53.19 | 39.55 | 14.97 |
| Reconstruct | 10 | 59.18 | 58.38 | 37.55 | 15.50 |
| Identify | 7 | 61.90 | 45.83 | 29.17 | 3.57 |
| Estimate | 5 | 50.88 | 53.13 | 58.08 | 29.86 |

[版本记录](release.json)列出了去除定位标签和附加数据轨的 7 个公开文件。音频和视频均保留原始流。部分素材含路人、环境人声等细节，请遵守[素材来源与使用说明](SOURCES.md)。
