"""All visible copy. L(ko, en, zh). Facts under `items[*].check` must be reproducible in the linked repo."""
def L(ko, en, zh): return dict(ko=ko, en=en, zh=zh)
BASE = "https://dwldw.github.io/"
GH = "https://github.com/DWLDW"

meta = dict(
 title=L("DWLDW · 숫자를 알고, 시스템을 만듭니다","DWLDW · Knows the numbers, builds the system","DWLDW · 懂数字，也做系统"),
 desc=L("구매 영업 4년, 재무·기술 매니저 7년. AI 에이전트를 지휘해 실제로 돌아가는 시스템을 만드는 사람의 작업물.",
        "Four years in B2B procurement, seven running finance and technology for a school in Shenzhen. Working systems, built by directing AI agents.",
        "四年B2B采购销售，七年深圳教育机构财务与技术管理。指挥AI智能体，做出真正能用的系统。"))

ui = dict(
 skip=L("본문으로 건너뛰기","Skip to content","跳到正文"), no=L("번호","No.","编号"), date=L("발행일","Issued","日期"), who=L("공급자","Supplier","供方"),
 paper=L("용지 색","Paper","纸色"), white=L("1매 백지","Copy 1, white","第一联 白"), pink=L("2매 홍지","Copy 2, pink","第二联 红"), yellow=L("3매 황지","Copy 3, yellow","第三联 黄"), carbon=L("먹지","Carbon sheet","复写纸"),
 check=L("검수 항목","Inspection","验收项目"), open=L("직접 해 보기","Try it","在线体验"), read=L("보고서 읽기","Read the report","阅读报告"), play=L("플레이","Play","开始游戏"), code=L("코드","Code","代码"),
 stamp=L(("직접","검수","하세요"),("SEE","FOR","YOURSELF"),("欢迎","当面","验货")), back=L("← 품목으로 돌아가기","← Back to the items","← 返回品目"),
)

hero = dict(
 h=[L("숫자를 알고,","Knows the numbers.","懂数字，"),L("시스템을 만듭니다.","Builds the system.","也做系统。")],
 p=L("대기업에서 구매 영업 4년, 중국 심천의 교육 법인에서 재무·기술 매니저 7년. 장부를 맡던 사람이 AI 에이전트를 지휘해, 그 장부가 돌아가는 시스템까지 만들었습니다. 아래 품목은 모두 지금 눌러서 확인할 수 있습니다.",
     "Four years selling and sourcing industrial supplies at a large Korean company. Seven years as finance and technology manager of a school in Shenzhen. I kept the books, then directed AI agents to build the system the books run on. Everything listed below can be opened and checked right now.",
     "在韩国大型企业做了四年B2B采购供应，又在深圳一家教育机构担任了七年财务与技术经理。先管账，再指挥AI智能体，把账背后的系统做了出来。下面每一项都可以现在点开查验。"))

items_h = L("납품 품목","Items delivered","交付品目")
items_p = L("이력을 말로 설명하는 대신, 해 온 일을 하나씩 물건으로 만들었습니다. 오른쪽은 각 저장소에서 다시 확인할 수 있는 사실만 적었습니다.",
            "Instead of describing my background, I turned each part of it into something you can use. The inspection column lists only facts you can reproduce from the repository.",
            "与其用文字介绍经历，不如把每段经验做成可以直接使用的东西。右侧只写能在代码仓库中复核的事实。")

items = [
 dict(id="calculator-city", kind="play", name=L("계산기의 도시","Calculator City","计算器之城"), spec=L("브라우저 게임 · 한 판 20분 안팎","Browser game · about 20 min a run","网页游戏 · 一局约20分钟"),
  p=L("춘절을 앞둔 심천 전자상가에서 부품을 조달하는 게임입니다. 상인과 계산기를 주고받으며 값을 깎고, 돋보기로 재생 칩을 가려내고, 명절에 가게들이 문을 닫기 전에 재고를 확보해야 합니다. 구매 현장에서 배운 납기, 결제 조건, 현금 흐름이 그대로 규칙이 됩니다.",
      "Source electronic parts in a Shenzhen market in the weeks before Spring Festival. Haggle by passing a calculator back and forth, spot re-marked chips under a loupe, and stock up before the dealers close for the holiday. Lead time, payment terms and cash flow are not flavour text; they are the rules.",
      "春节前的深圳电子市场，你负责采购元器件：和档口老板来回按计算器砍价，用放大镜挑出翻新芯片，赶在档口放假关门之前备好货。交期、账期和现金流不是背景，而是规则本身。"), check=[]),
 dict(id="prepaid-ledger", kind="open", name=L("선불 원장","prepaid-ledger","预付账本"), spec=L("파이썬 라이브러리 · 의존성 없음","Python library · no dependencies","Python 库 · 零依赖"),
  p=L("수강권이나 API 크레딧처럼 미리 받은 돈을 다루는 장부입니다. 기록은 고칠 수 없고 취소도 새 기록으로 남습니다. 쓴 만큼만 매출이 되도록 복식 분개까지 함께 만듭니다. 웹 데모에서 기록 하나를 몰래 고쳐 보면, 어느 줄이 깨졌는지 바로 짚어 냅니다.",
      "A ledger for money taken in advance: lesson packs, API credits, gift cards. Entries cannot be edited, and corrections are new entries. Every operation also produces balanced journal lines, so revenue appears only as units are used. In the demo, tamper with one entry and watch it point to the exact line.",
      "用来记录预收款的账本，例如课时包、API额度、礼品卡。记录不可修改，更正也只能新增一条。每笔操作同时生成平衡的复式分录，用掉多少才确认多少收入。在演示里偷偷改一条记录，它会立刻指出是哪一行。"), check=[]),
 dict(id="ai-memory-watch", kind="read", name=L("AI 메모리 수급 노트","AI memory watch","AI 存储供需观察"), spec=L("시장 분석 · 한국어, 영어, 중국어 요약","Market research · Korean, English, Chinese summary","市场研究 · 韩文、英文、中文摘要"),
  p=L("AI 수요가 HBM, DRAM, 낸드의 공급과 가격을 어떻게 움직이는지 심천의 공급 쪽에서 본 분석입니다. 숫자마다 출처와 신뢰 등급을 붙였고, 틀리면 틀렸다고 확인할 수 있는 예측 다섯 개를 날짜와 함께 적었습니다. 현장 조사에 쓰는 양식도 들어 있습니다.",
      "How AI demand is moving HBM, DRAM and NAND supply and price, seen from the Shenzhen side. Every figure carries a source and a confidence grade, and five dated predictions can be proved wrong. A field-survey form for the electronics market is included.",
      "从深圳供应端观察：AI需求如何推动HBM、DRAM和NAND的供给与价格。每个数字都附来源和可信度等级，并列出五个写明日期、可以被证伪的预测，另附一份电子市场实地调查表。"), check=[]),
 dict(id="oral-reading-lab", kind="open", name=L("낭독 연구실","oral-reading-lab","朗读实验室"), spec=L("브라우저 음성 분석 · 녹음은 기기 밖으로 나가지 않음","In-browser speech analysis · audio stays on the device","浏览器端语音分析 · 录音不离开设备"),
  p=L("영어 지문을 소리 내어 읽으면 빠뜨린 단어, 바꿔 읽은 단어, 멈춘 자리를 지문 위에 표시합니다. 선생님은 표시를 눌러 고칠 수 있습니다. 기계는 초안을 만들고 판단은 사람이 합니다. 일부러 오류를 넣은 음성으로 정확도를 재고, 나쁜 결과까지 그대로 공개했습니다.",
      "Read an English passage aloud and see omissions, substitutions and pauses marked on the text itself. A teacher can overrule any mark: the machine drafts, the teacher decides. Accuracy was measured on recordings with planted errors, and the unflattering results are published too.",
      "朗读一段英文，漏读、误读和停顿会直接标在原文上。老师可以推翻任何标记：机器出草稿，老师做判断。准确率用人为植入错误的录音测得，不好看的结果也一并公开。"), check=[]),
]

rec_h = L("거래 실적","Track record","业绩记录")
rec = [
 dict(t="2019.08 –", h=L("심천 교육 법인 · 재무·기술 매니저","School in Shenzhen · Finance & Technology Manager","深圳教育机构 · 财务与技术经理"),
  p=L("회계 장부, 예산, 현금 흐름을 맡고 외부 회계법인과 월별·연간 결산을 진행합니다. 같은 기관의 교육 플랫폼을 설계하고, 만들고, 운영합니다. 음성 인식과 생성형 AI를 직접 비교해 보고 쓸 만한 것만 수업에 넣었습니다.",
      "Responsible for the books, budget and cash flow, working with outside accountants on monthly and annual closing. Designed, built and operate the school's own platform. Compared speech and generative AI services hands-on and shipped only what held up in class.",
      "负责账务、预算和现金流，并与外部会计师事务所完成月度及年度结账。同时设计、开发并运营该机构的教学平台。亲自对比语音识别和生成式AI服务，只把真正好用的放进课堂。")),
 dict(t="2014.01 – 2017.12", h=L("한국 대기업 계열 구매 서비스사 · B2B 영업","Procurement arm of a Korean conglomerate · B2B sales","韩国大型集团旗下采购服务公司 · B2B销售"),
  p=L("마지막 해에는 팀 매니저로 중공업 그룹 고객을 총괄했습니다. 신설 법인의 구매 체계를 설계했고, 철·구리·니켈 시황을 정리해 고객에게 보냈습니다.",
      "Led the heavy-industry account as team manager in the final year. Designed the purchasing process for a newly founded subsidiary, and wrote steel, copper and nickel market notes for customers.",
      "最后一年任团队经理，负责重工集团客户。为其新设法人设计采购体系，并定期向客户整理发送钢、铜、镍行情。"),
  bars=[(L("중공업 그룹 총괄 (2017)","Heavy industry, lead (2017)","重工集团，负责人（2017）"),120),(L("화학 소재 사업부","Chemicals division","化工材料事业部"),60),(L("중공업 그룹 MRO","Heavy industry, MRO","重工集团 MRO"),30),(L("공조 설비 사업부","HVAC division","空调设备事业部"),20)],
  barcap=L("담당 거래 규모, 연간 약","Annual volume handled, approx.","年度负责交易额，约"), barunit=L("{}억 원","KRW {}bn","{}亿韩元")),
 dict(t="2007 – 2014", h=L("경영학 학사 · 서울","Bachelor of Business Administration · Seoul","工商管理学士 · 首尔"), p=L("CPSM(미국 공급관리협회) 모듈 1, 2, 3 이수, 2017년.","CPSM modules 1, 2 and 3 (Institute for Supply Management), 2017.","2017年通过CPSM（美国供应管理协会）模块1、2、3。")),
]

case_h = L("주력 납품: 학교 하나를 통째로 돌리는 플랫폼","Main delivery: a platform that runs a whole school","主要交付：支撑整所学校运转的平台")
case_p = L("수강권을 팔고, 수업을 열고, 출결을 확정하고, 학습 결과를 학부모에게 보내는 일이 한 시스템 안에서 이어집니다. 회사 자산이라 코드와 화면은 공개하지 않습니다. 대신 어떤 문제를 어떻게 결정했는지, 무엇이 아직 약한지 적었습니다.",
           "Selling lesson packs, running classes, confirming attendance and reporting to parents all happen in one system. It belongs to the school, so code and screens stay private. What I can share is which problems came up, how I decided, and what is still weak.",
           "卖课时包、开课、确认考勤、向家长发送学习结果，都在同一个系统里完成。它属于学校，因此不公开代码和界面。可以公开的是：遇到了什么问题、如何决策、哪里仍然薄弱。")
case_btn = L("결정과 한계 읽기","Read the decisions and limits","查看决策与不足")
flow = dict(steps=[L("수강권 결제","Lesson pack sold","购买课时包"),L("수업 · 출결","Class · attendance","上课 · 考勤"),L("크레딧 차감","Credit deducted","扣除课时"),L("평가 · 리포트","Assessment · report","评估 · 报告"),L("학부모 확인","Parent view","家长查看")],
 ledger=L("고칠 수 없는 원장: 돈과 수업 횟수가 움직일 때마다 한 줄씩 쌓입니다","Append-only ledger: one line for every movement of money or lessons","只增不改的账本：每一次金额或课时变动都新增一行"),
 aria=L("수강권 결제부터 학부모 확인까지 다섯 단계와, 결제와 차감이 기록되는 원장을 나타낸 그림","Five steps from selling a lesson pack to the parent view, with payment and deduction written to a ledger","从购买课时包到家长查看的五个步骤，其中付款与扣课时写入账本"))
facts = [(L("약 18.5만","~185k","约18.5万"),L("줄, 애플리케이션 파이썬 코드","lines of application Python","行应用层 Python 代码")),(L("2,687","2,687","2,687"),L("개의 테스트 함수","test functions","个测试函数")),(L("7 × 3","7 × 3","7 × 3"),L("역할 7개, 한국어·영어·중국어 화면","roles, in Korean, English and Chinese","7种角色，韩英中三语界面")),(L("10개월","10 months","10个月"),L("커밋 1,425개, 2026년 3월부터 매달","1,425 commits, every month since March 2026","1,425次提交，自2026年3月起每月不断"))]
facts_note = L("2026년 12월 25일 저장소 기준. 문제은행 같은 데이터 파일은 줄 수에서 뺐습니다. AI 에이전트를 지휘해 만든 코드이며, 테스트 개수는 통과율을 뜻하지 않습니다.",
               "Counted in the repository on 25 December 2026, excluding data files such as question banks. The code was produced by directing AI agents. A test count is not a pass rate.",
               "按2026年12月25日代码仓库统计，已剔除题库等数据文件。代码由指挥AI智能体完成；测试数量不等于通过率。")

how_h = L("제작 방식: 만든 모델이 판정하지 않습니다","How it is made: the maker never judges","制作方式：谁做的，谁不验收")
how_p = L("코드는 대부분 AI 에이전트가 씁니다. 제가 하는 일은 무엇을 만들지 정하고, 일을 나누고, 결과를 실제 화면에서 확인하고, 틀렸을 때 되돌리는 것입니다. 몇 달 동안 여러 프로젝트를 돌리며 굳힌 규칙은 네 가지입니다.",
          "AI agents write most of the code. My job is to decide what gets made, split the work, check the result on the real screen, and roll it back when it is wrong. Months of running several projects this way left me with four rules.",
          "代码大多由AI智能体编写。我负责决定做什么、拆分任务、在真实画面上验收，出错时回退。几个月里同时推进多个项目，沉淀出四条规则。")
how = [
 (L("만드는 쪽과 판정하는 쪽을 나눈다","Separate maker and judge","制作与验收分开"),L("같은 모델은 자기 실수를 잘 못 봅니다. 구현한 모델과 다른 모델이 검토하고, 마지막 결정은 사람이 합니다.","A model is poor at seeing its own mistakes. A different model reviews, and a person makes the final call.","同一个模型很难发现自己的错误。由另一个模型复核，最终由人拍板。")),
 (L("결정은 기록으로 남긴다","Write decisions down","决定要留下记录"),L("프로젝트마다 결정 기록을 한 파일에 쌓습니다. 게임 프로젝트 두 개에서만 1,200개쯤 쌓였습니다. 새 에이전트는 이 파일부터 읽고, 규칙끼리 부딪히면 가장 최근 결정이 이깁니다.","Each project keeps one decision log; two game projects alone hold about 1,200 entries. A new agent reads it first, and when rules conflict the latest decision wins.","每个项目只有一份决策日志，仅两个游戏项目就积累了约1200条。新的智能体先读它；规则冲突时，以最近的决定为准。")),
 (L("되돌릴 수 없는 일은 막아 둔다","Block what cannot be undone","不可逆的操作先锁住"),L("외부 공개, 삭제, 운영 데이터 변경은 에이전트가 혼자 할 수 없습니다. 운영 서버에는 확정된 커밋만 올라갑니다.","Publishing, deleting and touching production data are never left to an agent alone. Only an exact, merged commit reaches production.","对外发布、删除、改动生产数据，智能体都不能擅自执行。只有确定的提交才能上线。")),
 (L("보고가 아니라 화면을 믿는다","Trust the screen, not the report","相信画面，不相信汇报"),L("“완료했습니다”는 증거가 아닙니다. 실제 속도로 돌아가는 화면, 테스트 출력, 다시 셀 수 있는 숫자만 완료로 칩니다.","“Done” is not evidence. Only a screen running at real speed, test output, or a number I can recount closes a task.","“已完成”不算证据。只有真实速度运行的画面、测试输出、可以重新核对的数字，才算完成。")),
]

terms_h = L("거래 조건","Terms","交易条件")
terms = [
 (L("찾는 일","Looking for","求职方向"),L("AI 전환·AI 프로덕트 매니저, AI 하드웨어·메모리 공급망 분석과 전략 구매, 에듀테크 PM, 게임 제작 PM","AI transformation or AI product management; AI hardware and memory supply-chain analysis or strategic sourcing; edtech PM; game production PM","AI转型 / AI产品经理，AI硬件与存储供应链分析及战略采购，教育科技PM，游戏制作PM")),
 (L("언어","Languages","语言"),L("한국어(모국어), 중국어·영어(업무 가능)","Korean (native), Chinese and English (working level)","韩语（母语），中文、英语（可用于工作）")),
 (L("시기","Availability","到岗时间"),L("2027년부터, 협의","From 2027, to be discussed","2027年起，可协商")),
 (L("문의","Contact","联系方式"),L('<a href="https://github.com/DWLDW">github.com/DWLDW</a>. 이력서는 요청하시면 보내 드립니다.','<a href="https://github.com/DWLDW">github.com/DWLDW</a>. Résumé on request.','<a href="https://github.com/DWLDW">github.com/DWLDW</a>，简历可应要求提供。')),
 (L("표시 사항","Labelling","标示事项"),L("이 사이트와 위 품목은 AI 코딩 에이전트를 지휘해 만들었습니다. 게임 삽화는 생성형 이미지입니다. 데모에 나오는 거래와 이름은 모두 가상입니다.","This site and the items above were built by directing AI coding agents. The game illustrations are AI-generated. All transactions and names in the demos are fictional.","本站及以上品目均由本人指挥AI编程智能体完成。游戏插画为AI生成。演示中的交易与姓名均为虚构。")),
]
foot = L("글꼴 IBM Plex (SIL OFL 1.1). 이 페이지는 추적 도구를 쓰지 않습니다.","Set in IBM Plex (SIL OFL 1.1). No tracking on this page.","字体 IBM Plex（SIL OFL 1.1）。本页面不使用任何跟踪工具。")

# --- case study page -------------------------------------------------------
cs_title = L("학교 하나를 통째로 돌리는 플랫폼","A platform that runs a whole school","支撑整所学校运转的平台")
cs_intro = L("중국 심천의 영어 교육 기관에서 쓰는 시스템입니다. 원장, 상담, 회계, 교사, 학부모, 학생이 같은 데이터를 각자의 화면으로 봅니다. 저는 이 기관의 재무 담당자이면서 만드는 사람이었습니다. 그래서 기능 목록보다 “돈과 기록이 어긋나지 않는가”를 먼저 따졌습니다.",
             "The system used by an English-language school in Shenzhen. Owner, front desk, accountant, teachers, parents and students see the same data through their own screens. I was both its finance manager and its builder, so I asked “can the money and the records ever disagree?” before I asked about features.",
             "这是深圳一家英语教育机构使用的系统。校长、前台、会计、老师、家长和学生通过各自的界面查看同一份数据。我既是财务负责人，也是开发者，所以先问“钱和记录会不会对不上”，再谈功能。")
cs_blocks = [
 (L("선불 수강권은 매출이 아니라 빚입니다","A prepaid lesson is a debt, not revenue","预收的课时是负债，不是收入"),
  L("잔여 횟수를 숫자 한 칸으로 두면 누가 언제 왜 바꿨는지 알 수 없습니다. 그래서 잔액을 저장하는 대신 움직임을 쌓기로 했습니다. 모든 기록은 앞 기록의 지문을 품고, 데이터베이스가 수정과 삭제를 거부합니다. 금액과 횟수는 소수점 없이 정수로만 다룹니다.",
    "If the remaining balance is one number in one cell, nobody can say who changed it, when or why. So movements are stored instead of balances. Each record carries the fingerprint of the one before it, the database refuses edits and deletions, and money and lessons are integers only.",
    "如果剩余课时只是一个格子里的数字，就说不清谁在何时为何改了它。所以系统记录的是每一次变动，而不是余额。每条记录都带有上一条的指纹，数据库拒绝修改和删除，金额与课时只用整数。"),
  L("남은 약점: 데이터베이스 관리자가 전체를 다시 쓰면 이 방식만으로는 못 잡습니다. 바깥에 보관한 확인점과 대조해야 합니다.","Still weak: an administrator who rewrites the entire chain cannot be caught by the chain alone. It takes a checkpoint kept elsewhere.","仍然薄弱：如果数据库管理员重写整条链，仅靠链本身无法发现，需要与存放在外部的检查点比对。")),
 (L("수업을 지우지 않고 취소합니다","Lessons are cancelled, never deleted","课只能取消，不能删除"),
  L("수업 하나를 지우면 거기 걸린 보강, 차감, 평가가 함께 떠돕니다. 삭제를 없애고 취소 이력을 남겼습니다. 두 사람이 동시에 출석을 누르면 한 번만 처리하고, 앞뒤가 맞지 않으면 추측해서 고치지 않고 멈춥니다.",
    "Delete one lesson and its makeup class, deduction and assessment are left hanging. Deletion was removed and cancellation leaves history. If two people mark attendance at once it counts once, and when records conflict the system stops rather than guessing.",
    "删掉一节课，与它相关的补课、扣课和评估就会悬空。因此取消了删除功能，只保留取消记录。两个人同时点名只算一次；记录相互矛盾时，系统会停下来，而不是猜着改。"),
  L("남은 약점: 현장 요구로 지난 수업을 고칠 수 있는 예외 권한이 늘었고, 다시 줄여야 합니다.","Still weak: day-to-day requests added exceptions for editing past lessons, and those need trimming.","仍然薄弱：为满足一线需求，增加了一些可修改过往课程的例外权限，需要重新收紧。")),
 (L("아이의 발음 점수는 두 개를 남깁니다","Two scores for a child's pronunciation","孩子的发音分数保留两个"),
  L("음성 평가 엔진의 점수는 교실에서 쓰기에 너무 박했습니다. 그렇다고 점수를 그냥 올리면 거짓말이 됩니다. 녹음이 쓸 만하고 단어를 충분히 읽었을 때만 격려용 점수를 보여 주고, 엔진의 원점수는 항상 옆에 보관합니다.",
    "Raw engine scores were too harsh for a classroom, but quietly inflating them would be a lie. An encouraging score appears only when the recording is usable and enough words were read, and the engine's raw score is always kept beside it.",
    "语音评测引擎的原始分数对课堂来说过于苛刻，但悄悄加分就是说谎。只有录音可用、读出的单词足够多时，才显示鼓励分数，引擎原始分数始终一并保留。"),
  L("남은 약점: 교사 평가와 통계로 맞춰 본 점수가 아닙니다. 격려 장치이지 측정 도구가 아닙니다.","Still weak: it is not calibrated against teacher ratings. It is encouragement, not measurement.","仍然薄弱：尚未与教师评分做统计校准。它是鼓励手段，不是测量工具。")),
 (L("수업 중에도 배포할 수 있어야 합니다","Releases happen while classes run","上课期间也要能发布"),
  L("새 버전을 옆에서 먼저 띄우고, 상태와 버전을 확인한 뒤에 길을 바꿉니다. 옛 버전은 멈춘 채로 남겨 두어 바로 되돌릴 수 있습니다. 배포 전에는 데이터베이스와 설정을 백업하고, 확정된 커밋만 올립니다.",
    "The new version starts beside the old one, and traffic moves only after its health and version check out. The old one stays parked for rollback. Database and configuration are backed up first, and only an exact merged commit ships.",
    "新版本先在旁边启动，确认状态和版本无误后再切换流量；旧版本停在一边，随时可以回退。发布前备份数据库与配置，只上线确定的提交。"),
  L("남은 약점: 서버가 한 대라 장비가 고장 나면 함께 멈춥니다. 코드를 되돌려도 데이터베이스는 자동으로 되돌아가지 않습니다.","Still weak: it is one server, so a hardware failure stops everything. Rolling back code does not roll back the database.","仍然薄弱：只有一台服务器，硬件故障就会全部停摆；回退代码并不会自动回退数据库。")),
 (L("한 번은 우리가 만든 스크립트가 장부를 우회했습니다","Once, our own script went around the ledger","有一次，我们自己的脚本绕过了账本"),
  L("오래된 계정을 정리하는 스크립트가 원장을 거치지 않고 잔액을 직접 바꿨습니다. 검증기가 불일치를 잡아냈습니다. 과거 기록을 고쳐 숫자를 맞추는 대신, 조정 기록을 새로 추가하고 같은 스크립트가 다시는 그러지 못하게 막았습니다.",
    "A script for cleaning up old accounts changed balances directly, bypassing the ledger. The verifier caught the mismatch. Instead of editing history until the numbers agreed, we appended adjustment entries and blocked the script from ever doing it again.",
    "一个清理旧账户的脚本绕过账本，直接改了余额，校验程序发现了不一致。我们没有去改历史记录凑数字，而是新增调整记录，并堵住了脚本再次这样做的可能。"),
  L("배운 점: 좋은 원장도 우회로가 있으면 소용없습니다. 이 경험이 공개 라이브러리 prepaid-ledger를 새로 만든 이유입니다.","Lesson: a good ledger is worthless with a side door. That is why I wrote prepaid-ledger from scratch as a public library.","教训：账本再好，留了旁门也没用。这也是我从零编写公开库 prepaid-ledger 的原因。")),
]
