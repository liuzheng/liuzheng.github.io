# 前言

十年前，《Site Reliability Engineering》（《站点可靠性工程》）第一版试图说明什么是站点可靠性工程（SRE），以及 Google 的站点可靠性工程师（SRE）如何开展工作。此后这些年，这个角色在 Google 之外广泛传播，我们描述的方法也在业界被普遍接受。与此同时，支撑大规模分布式计算系统运行的技术已经变得更加标准化和商品化：除非你有非常特殊的需求，否则不太可能自己搭建一套[负载均衡器](https://sre.google/sre-book/load-balancing-frontend)或者一套[基于 Paxos 的分布式共识系统](https://sre.google/sre-book/managing-critical-state)——你多半是直接向云服务商购买，或者运行一份开源软件实例。

此外，就在我们写作之际，AI 正在以惊人的速度重塑我们这个领域，也重塑着许多其他领域。我们没有水晶球可以预言十年之后——甚至很可能只是十**个月**之后——生产环境的运营会是什么样子。[^1]

那么，什么没有改变？是那些基本要素：SRE 依然是**工程师**，聚焦于大规模分布式计算**服务**的**可靠性**。

所有这些趋势，加上我们所知的那些不变之处，促使我们把本版的关注点转向第一版着墨不多、却对高效团队至关重要的内容：SRE 的社会技术层面。因此，你会在本书中看到更多关于“理解我们所做之事的价值、如何在组织内提供并体现这种价值”的讨论——这在十年前很重要，如今则更加重要。第一版之后我们还认识到一点：这项工作——管理软件的整个生命周期——覆盖面极广，而且被冠以各种不同的名称。我们在[《站点可靠性工作手册》](https://sre.google/books)中讨论过 [DevOps 与 SRE 的关系](https://sre.google/workbook/how-sre-relates)，但此后又兴起了平台工程，而资深工程师（staff engineer）往往兼具深厚的专业能力与端到端的责任意识，这正是 SRE 的标志。无论这个角色被叫作什么，我们都希望本书的内容对那些关心生产系统的人有所助益。

在第一版中，我们用“生孩子”与“养孩子”来比喻系统诞生前后的两类工作。我们认为这个比喻依然成立，尤其是在当前的形势下（参见[第 19 章](28-ch19.md#ch19)）：把一个系统“生下来”变得更容易了，但“养育”和“家务”是否也变容易了，目前还说不清楚。软件工程的大部分问题，其实是你能够成功忽略什么；而“存在一个完整生命周期”这一事实，恰恰是不容忽略的。

不过，自第一版以来的十年里，软件工程话语中另一个概念愈发凸显：<a id="id996"></a>技术债务。我们用这个词来描述这样一个令人不安的境地——我们不知不觉地在软件之上层层叠加，最终一切都变得举步维艰。抽象被拉伸到极限；往生产环境推送代码，就像试图把方块砸进圆孔，锤子还时不时弹回来砸到自己的膝盖。最终，你只想停下来，把已经搭建起来的东西拆开重来。

我们在这里拿技术债务作类比，是因为尽管它在软件系统中无处不在，却常常只被视为“开发者不开心”的来源。但对关心生产系统的我们而言，技术债务是一个重要问题的先行指标：不可靠。

在金融世界里，负债本身并不是坏事，它是一种杠杆工具。你借入资本以加速增长、投资未来，并接受连本带息偿还的代价。在软件领域我们也是如此：我们透支未来的稳定性，换取今天交付一个功能——也许牺牲的是更健壮的架构，或者本应投入更多时间与精力的全面测试。

但软件债和金融债一样，终究要求偿还，而且要付利息。

在生产环境中，这笔利息以复杂性、摩擦和脆弱系统的形式支付。每一次走捷径，都在压缩我们的容错空间。如果我们无视债务，利息就会悄无声息地滚雪球。最终，如果放任不管，我们就会面临“可靠性破产”。这不仅仅是功能交付变慢，而是那场摧毁用户信任的故障，或者是一个脆弱到没人愿意碰、更别说部署的代码库。

SRE 并非要发起一场“零技术债务”的圣战——对任何真正有用的系统来说，那种状态既在经济上愚蠢，在实践中也不可能实现。相反，SRE 是一门管理这组风险组合的学科。我们既是工程师，也是生产顾问，帮助组织判断何时可以安全借债，以及何时必须在我们约定的风险上限之内偿还本金——为此暂时停下功能开发，转而投入偿还。

本版讨论的正是我们如何管理这种平衡。自第一版以来的十年间，我们运行的许多系统和采用的方法都发生了变化，但这一点没有变：可靠性不是一个达成之后就可以抛之脑后静止状态，而是复杂度与业务需求之间持续的博弈。接下来的各章将探讨我们在 Google 用来驾驭这种复杂性、提供可靠服务的工具、文化与实践。

## 如何阅读本书

与第一版一样，本书是由 Google 站点可靠性工程组织的成员与校友撰写的一系列文章。这一次，我们的视野有所扩展：作者中加入了与 Google Cloud 客户打交道的合作团队成员，甚至还收录了来自 Disney、Etsy、Microsoft 和 Spotify 的案例研究。它更像一本会议论文集，而不是由一位或少数几位作者写就的常规图书。每一章都应当作为有机整体的一部分来阅读，但只要你专注于自己特别感兴趣的题目，也能收获颇丰。在需要其他章节或小节提供支撑或补充时，我们会给出引用，方便你延伸阅读。

[本书第一版](https://sre.google/books)讲述的是 SRE 的基础原则与实践，而本版则深入探讨这些概念与实践在过去十年中的演进与成熟。此外，我们还涉及一些新主题：STPA 与 CAST（[第 12 章](18-ch12.md#ch12)），以及 AI 如何改变 SRE 这一职业（[第 19 章](28-ch19.md#ch19)、[第 20 章](29-ch20.md#ch20)和[第 22 章](31-ch22.md#ch22)）。对于那些在第一版中已被充分讨论、且长期有效的主题，我们不再花太多篇幅。因此你会发现，本版的章节与第一版并不是一一对应的。把它看作那本书的补充，而不是彻底替代，会更有帮助。

你不需要按固定顺序阅读本书，不过我们建议至少从[第 1 章](05-ch01.md#ch01)、[第 2 章](06-ch02.md#ch02)和[第 4 章](09-ch04.md#ch04)读起。当然，从头读到尾也是有意义、完全可行的。全书按主题分为六个部分：[第一部分“SRE 的背景”](04-part01.md#parti)、[第二部分“社会技术基础”](08-part02.md#partii)、[第三部分“态势感知与持续准备”](13-part03.md#partiii)、[第四部分“基础设施设计”](19-part04.md#partiv)、[第五部分“韧性产品与涌现可靠性”](24-part05.md#partv)，以及[第六部分“展望”](27-part06.md#partvi)。每个部分都有简短的导言，说明其中各章的内容。

我们希望这本书对你来说，至少和我们编写它时一样有用、一样有趣。

—— 编者

## 给特定读者群的阅读建议

在构思本书时，把读者划分为几大类对我们很有帮助。我们识别出以下三类读者，并据此指导写作：

**有志于从事 SRE 的人**

刚刚接触 SRE 核心概念的人，例如应届毕业生，或者从其他学科转行进入 SRE 的人

**实践者**

正在 SRE 领域一线动手工作的资深技术工程师

**管理者**

需要理解 SRE 在战略、组织和业务层面价值的高管、经理与 C 级管理者

尽管任何分类或阅读指南都不可能完美或面面俱到，但以下是按照你所属的类别，可能对你特别有帮助的内容分组。

### 有志于从事 SRE 的人：背景与概览

我们向有志于从事 SRE 的读者推荐以下资源：

**[本书第一版](https://sre.google/books)**

涵盖 SRE 的基础原则与实践。

**[序言](02-foreword01.md#foreword)**

为本书铺陈历史背景，回顾 SRE 过去十年的发展，并引入“默认可靠”这样的总体性概念。

**六个部分的导言**

帮助新读者把握全书各大板块的主题、定义与即将展开的技术概念。

**[第 1 章“引言：为我们的工作与动机建模”](05-ch01.md#ch01)**

作为结构化路线图，帮助读者建立本书所涵盖 SRE 概念的全景认识。

**[第 3 章“生产环境的趋势”](07-ch03.md#ch03)**

解释现代生产生态是如何演进的，以及确立现代生产环境基本参数的行业性转变（从资本开支到运营开支、从虚拟机到容器、FinOps 等）。

**[第 10 章“事件管理与值班”](16-ch10.md#ch10)**

讨论如何建立值班轮转、组建事件响应团队（IRT），以及缓解线上故障。

**[企业 SRE 路线图](https://goo.gle/enterprise-roadmap-to-sre)**

提供把 SRE 职能引入组织的一步步方法。

### 实践者：技术实现与运营

我们向实践者推荐以下资源：

**[第 1 章“引言：为我们的工作与动机建模”](05-ch01.md#ch01)**

作为结构化路线图，帮助读者建立本书所涵盖 SRE 概念的全景认识。

**[第 8 章“服务等级目标”](14-ch08.md#ch08)**

提供定义服务等级指标（SLI）、设定错误预算、编写告警规则，以及实施客户端／按客户监控的实用建议。

**[第 9 章“可观测性与监控”](15-ch09.md#ch09)**

提供构建可观测性平台、使用 OpenTelemetry 以及埋点客户端遥测的架构指导。

**[第 10 章“事件管理与值班”](16-ch10.md#ch10)**

讨论如何建立值班轮转、组建 IRT，以及缓解线上故障。

**[第 11 章“从事件中学习”](17-ch11.md#ch11)**

概述开展无责事后复盘、分层评审，以及把系统思维融入日常运营的实操流程。

**[第 12 章“面向 SRE 的安全工程：STPA 与 CAST”](18-ch12.md#ch12)**

深入探讨如何运用 STAMP、STPA 与 CAST 框架进行主动式危害分析与复杂根因定位。

**[第 13 章“自动化与工具”](20-ch13.md#ch13)**

提供何时以及如何编写自动化的战术框架，评估技术债务，并避免“自动化的反讽”。

**[第 14 章“测试”](21-ch14.md#ch14)**

提供把测试从单纯的部署前门禁转变为主动运营策略的路线图，运用生产环境测试、故障注入和形式化方法等高级技术。

**[第 15 章“容量规划”](22-ch15.md#ch15)**

就降级限流、故障域管理、资源池化以及容量效率的数学提供技术指导。

**[第 16 章“数据管理”](23-ch16.md#ch16)**

详述数据复制、差异备份与增量备份、校验和，以及恢复受损数据的具体策略。

**[第 17 章“为韧性而设计”](25-ch17.md#ch17)**

从技术角度介绍如何实现架构故障域、优雅降级、自适应限流与回退机制。

**[第 18 章“SRE 中的平台工程”](26-ch18.md#ch18)**

概述 SRE 中的平台工程如何通过把基础设施的复杂度收敛到“黄金路径”、标准化策略和精选的自助服务方案中，降低认知负荷并提升可靠性。

**[第 20 章“SRE 如何支撑 AI”](29-ch20.md#ch20)**

聚焦管理 ML/AI 工作负载的技术挑战，例如 TPU 容量规划、ML goodput 以及构建模型准入流水线。

**[第 21 章“AI 如何支持 SRE”](30-ch21.md#ch21)**

提供一个框架，帮助从确定性自动化过渡到概率式的“SRE AI”，同时确保自主智能体能够安全地管理大规模系统复杂性。

**[第 22 章“多样环境中的 SRE”](31-ch22.md#ch22)**

为初创公司的“独狼”SRE，以及身处资源受限、遗留系统或强监管环境的工程师，提供务实的指引。

### 管理者：战略、文化与组织

我们向管理者推荐以下资源：

**[第 1 章“引言：为我们的工作与动机建模”](05-ch01.md#ch01)**

作为结构化路线图，帮助读者建立本书所涵盖 SRE 概念的全景认识。

**[第 2 章“可靠性的价值”](06-ch02.md#ch02)**

聚焦 SRE 的商业论证，涵盖亚线性扩展、FinOps 以及不可靠系统带来的财务与机会成本。

**[第 4 章“SRE 的文化语境”](09-ch04.md#ch04)**

讨论 SRE 实践被采纳背后的一些研究，以及心理安全感，以及如何培育一种持续学习与改进的生成型文化。

**[第 5 章“SRE 的招聘、培训与职业管理”](10-ch05.md#ch05)**

就招聘、搭建人才渠道、建立入职培训项目以及人才保留提供指导。

**[第 6 章“SRE 的组织结构”](11-ch06.md#ch06)**

探讨团队的战略设计（集中式与分散式）、成熟度矩阵，以及记分卡如何参与 SRE 绩效治理。

**[第 7 章“SRE 的协作模式”](12-ch07.md#ch07)**

详述 SRE 团队如何与产品研发对接、如何谈判运维边界的战略框架。

**[第 19 章“SRE 的临界点”](28-ch19.md#ch19)**

反思 AI 如何压缩传统的软件开发生命周期（SDLC），以及这意味着什么。

**[第 21 章“AI 如何支持 SRE”](30-ch21.md#ch21)**

呈现把 AI 融入工作流的战略愿景，强调成熟度模型、治理以及采纳 AI 所需的组织变革。

**[第 23 章“SRE 的未来”](32-ch23.md#ch23)**

考察全行业的战略转变，例如向平台“下沉”、把风险视为先行指标，以及 AI 时代 SRE 角色的演变。

我们为上述每一类读者都设计了学习路径——请访问 [*https://sre.google*](https://sre.google) 查看。

## 本书使用的排版约定

本书使用以下排版约定：

***斜体***

表示新术语、URL、电子邮件地址、文件名和文件扩展名

**`等宽字体`**

用于程序清单，以及在正文中指代程序元素，例如变量名或函数名、数据库、数据类型、环境变量、语句和关键字

> **提示**
>
> 此元素表示一个技巧或建议。

> **注意**
>
> 此元素表示一般性的说明。

> **警告**
>
> 此元素表示警告或需要谨慎对待的情况。

## 关于代码示例

补充材料（代码示例、练习等）可在 [*https://sre.google*](https://sre.google) 下载。本书同样依照知识共享“署名—非商业性使用—禁止演绎 4.0 国际”（CC BY-NC-ND 4.0）公共许可协议发布。

如果你在使用代码示例时遇到技术问题，请发送邮件至 *support@oreilly.com*。

本书旨在帮助你完成工作。一般而言，如果本书提供了示例代码，你可以在自己的程序和文档中使用它们。除非你要复制相当大一部分代码，否则无需联系我们获取许可。例如，编写一个使用本书中若干段代码的程序不需要许可；销售或分发 O'Reilly 图书中的示例则需要许可。通过引用本书并摘录示例代码来回答问题不需要许可；将本书中大量示例代码并入你的产品文档则需要许可。

我们感谢但不强制要求署名。署名通常包括书名、作者、出版社和 ISBN，例如：“*Site Reliability Engineering*, 2nd ed., edited by Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, and Niall Richard Murphy (O'Reilly). Copyright 2026 Google LLC and Niall Murphy, 979-8-341-60768-2.”

如果你认为自己对示例代码的使用超出了合理使用范围或上述授权，欢迎通过 *permissions@oreilly.com* 联系我们。

## O'Reilly 在线学习

> **注意**
>
> 四十多年来，[O'Reilly Media](https://oreilly.com) 一直通过技术内容与业务培训、知识和洞见，帮助企业走向成功。

我们由专家与创新者组成的独特网络，通过图书、文章和在线学习平台分享他们的知识与经验。O'Reilly 的在线学习平台让你可以按需访问直播培训课程、深度学习路径、交互式编程环境，以及来自 O'Reilly 和 200 多家出版社的海量文字与视频内容。更多信息请访问 [*https://oreilly.com*](https://oreilly.com)。

## 如何联系我们

有关本书的意见和问题，请通过出版社联系：

- O'Reilly Media, Inc.
- 141 Stony Circle, Suite 195
- Santa Rosa, CA 95401
- 800-889-8969（美国或加拿大）
- 707-827-7019（国际或本地）
- 707-829-0104（传真）
- *support@oreilly.com*
- [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)

我们为本书设有一个网页，上面列出了勘误和补充信息。你可以通过 *[*https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e)* 访问。

欲了解我们的图书与课程的最新消息，请访问 *[*https://oreilly.com*](https://oreilly.com)*。

在 LinkedIn 上关注我们：*[*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)*。

在 YouTube 上观看我们：*[*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)*。

## 致谢

如果没有作者、技术写作者和评审们的不懈努力，本书不可能问世。Matt Zelesko、Kesh Subramanian 和 Jenn Petoff 是本书在 Google 内部的赞助人；他们对此项目的信念，以及对分享我们在运行大规模服务中所学经验的坚持，是本书得以完成的关键。

各章的作者与技术写作者已在相应章节中致谢，这里我们想感谢那些通过提供深思熟虑的意见、讨论与评阅而为各章做出贡献的人。按章节顺序，他们是：

- [第 1 章](05-ch01.md#ch01)：JC van Winkel
- [第 2 章](06-ch02.md#ch02)：Pereira Braga
- [第 3 章](07-ch03.md#ch03)：Alex Matey、Ben Appleton、JC van Winkel、Steve McGhee
- [第 4 章](09-ch04.md#ch04)：James Brookbank、Marcus Mitchell、Preston Yoshioka、Trisha Weir
- [第 5 章](10-ch05.md#ch05)：Andrew Harvey、Angela Karam、Brad Lipinski、Daniel Crawford、Ed Doyle、JC van Winkel、Jess Der、Josh Kenitzer、Laura Baum、Mallory Rivera、Pim van Pelt、Preston Yoshioka、Roland Hess、Tom Cranitch
- [第 6 章](11-ch06.md#ch06)：Hannes Eder
- [第 7 章](12-ch07.md#ch07)：Andrew Calman、Sanjay Sha
- [第 8 章](14-ch08.md#ch08)：Roman Seibel、Stepan Davidovic
- [第 9 章](15-ch09.md#ch09)：Alan Antonuk、Andrei Chirila、Brice Arnould、Jake Finnegan、James Maffey、Jeffrey Borwey、Jose Andrade、Julius Plenz、Mary Koes、Peter Balsiger、Robert Lehmann、Rowan Kloti、Sidnei Silva、Stepan Davidovic、Steve McGhee、Sujay Solomon、Summit Tuladhar、Tyler Sanderson
- [第 10 章](16-ch10.md#ch10)：Nick Soda、Trevor Mattson-Hamilton
- [第 11 章](17-ch11.md#ch11)：Nick Soda、Trevor Mattson-Hamilton
- [第 12 章](18-ch12.md#ch12)：David Ferguson、Theo Klein
- [第 13 章](20-ch13.md#ch13)：Jessica Hainey、Stephen Ryan
- [第 14 章](21-ch14.md#ch14)：Adriana Maggiore、Alex Perry、Allison Morris、Axel Freyn、Barclay Osborn、Boris Bokowski、Brian Roddy、Chris Wasik、Corinna Cortes、Eric Miller、Hariharasudhan Reghuraman、Jeff Mogul、Kieran Broadfoot、Rich Alimi、Sean Finney、Steffen Smolka、Suruchi Pundir、Thyla van der Merwe、Timon Van Overveldt、Vitaliy Shipitsyn
- [第 15 章](22-ch15.md#ch15)：Andrew Calman、Des Keane、Tom Kennedy
- [第 16 章](23-ch16.md#ch16)：Andrew Calman、Catalin Nicutar
- [第 17 章](25-ch17.md#ch17)：Kieran Broadfoot
- [第 18 章](26-ch18.md#ch18)：James Brookbank、Salim Virji
- [第 20 章](29-ch20.md#ch20)：Carl Evankovich、Jake Prasad
- [第 21 章](30-ch21.md#ch21)：Ioannis Papapanagiotou

我们非常感谢外部评审给出的深思熟虑而又深入的反馈：Daria Barteneva、David Blank-Edelman、Matt Brown、Shilpa Daga、Chris Devers、Noah Gift、David Hixson、Laura Nolan、John O'Connor、Matt Olson、Lipi Deepaakshi Patnaik、J. Paul Reed、Vishwesh Ravi Shrimali、Andrea Spadaccini、Todd Underwood 和 Jesse van Herk。也感谢 Randall Munroe 允许我们使用他的 xkcd 漫画《值不值得？》。

我们要特别感谢 Shylaja Nukala，她慷慨地投入了技术写作者的时间，并全心全意地支持他们必要而宝贵的工作。Henry Faulkner 在让我们众多工作会的后勤安排“魔法般地”顺利运转上发挥了关键作用。还要大大感谢 Amanda Corey，她对本书的大片内容进行了及时而周到的审阅。

编者还想亲自感谢以下各位：

*Betsy Beyer：* 感谢 Jenn 和 Kesh，感谢你们在推动这个项目冲线过程中给予的非凡指导与实地支持。感谢 Polly、Trudy、Gregg 和 Mary，你们始终激励我全力以赴。感谢 Elliott、Beyers 一家、Simpsons 和 Todds 一家，以及我的祖父母，是你们给了我最本真的幸福。

*Chris Jones：* 感谢多年来与我共事、让我受益的每一个人。感谢 Betsy、Christof、David、Jenn 和 Niall，是你们让这个项目充满乐趣。也感谢 Sally、Sprout 和我的家人，感谢你们的一切。

*Christof Leng：* 感谢我的妻子 Vera 和我们的儿子 Samson、Adam、Joshua，你们是我的生命。感谢我的母亲和兄弟姐妹，帮助我成为今天的我。感谢所有与我共事过的 Google 杰出同事，是你们帮助我学习与成长。感谢 Betsy、Chris、David、Jenn 和 Niall 让我一路同行，这是我的莫大荣幸。

*David Huska：* 感谢我的父母。感谢所有工程师，我每天都站在你们的想象力与理性之上。感谢我的合著者们，你们的经验与技艺让这本书成为现实。也感谢每一位是通过收到某个服务的寻呼才得知自己在为该服务值班的人。

*Jennifer Petoff：* 感谢 Betsy——谁能想到 SRE 之书会开启十年的合作与友谊？感谢 Niall，把我拉进来做他这个关于 SRE 的图书项目的项目管理者——它最终成了我在 Google 近二十年里做过的最酷的事。非常感激我们能重组乐队（甚至还增加了两位新成员！）来写这第二版。感谢我的丈夫 Scott，如此支持我所有由 SRE 驱动的冒险，并一路同行。

*Niall Richard Murphy：* 感谢 Léan、Oisín 和 Fiachra，你们是我做这一切的原因。感谢 Kay，永远、无尽地。感谢 Grays 一家（是的，你们所有人）。感谢 Paul，在洒满阳光的林间空地上。感谢 Todd，毫不矫饰。感谢 Cian，温和而可爱地固执。感谢我所做的这件古怪的事——不管它是什么，我以前从未听说过它，至今也不敢说完全理解，但二十年过去它依然令我着迷。致那个挽歌般的未来。

[^1]: 不过，可以看看[第 19 章](28-ch19.md#ch19)的一些思考！
