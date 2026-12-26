"""Copy for the career profile. Korean, Chinese and English share the same sections."""
BASE = "https://dwldw.github.io/"
GH = "https://github.com/DWLDW"
LANGS = {"ko": ("ko", "", "한국어"), "zh": ("zh-CN", "zh/", "中文"), "en": ("en", "en/", "EN")}

def L(ko, zh, en):
    return dict(ko=ko, zh=zh, en=en)

skip = L('본문으로 건너뛰기','跳到正文','Skip to content')
case = L('대표 사례','项目案例','Case study')
career = L('경력','工作经历','Experience')
work = L('공개 자료','公开作品','Selected work')
title = L('업무시스템 기획·운영','业务系统规划与运营','Business systems & operations')
hero = L(('재무와 운영을 아는','업무시스템 기획자'),('从财务和运营出发','规划业务系统'),('Connecting finance','and operations'))
intro = L(
'한국에서 산업재 구매영업을 담당했고, 지금은 중국 선전에서 교육기관의 재무와 시스템 운영을 맡고 있습니다. 직원들이 여러 곳에서 찾아 대조하던 평가, 출결, 수강권 기록을 한 플랫폼으로 통합했습니다.',
'我曾在韩国从事工业品采购服务与企业客户管理，现负责深圳一家教育机构的财务与系统运营。我把过去需要员工跨平台查找、核对的测评、考勤和课时记录整合到同一个平台。',
'I worked in industrial procurement services in Korea. Today I manage finance and systems at a school in Shenzhen, where I brought assessments, attendance and prepaid lesson records together on one platform.')
read = L('통합 사례 읽기','查看项目案例','Read the case study')
more = L('경력 보기','查看工作经历','Experience')
layers = L(('학습 리포트','출결과 평가','수강권과 정산'),('学习报告','考勤与测评','课包与结算'),('Progress reports','Attendance & tests','Lesson balances'))
case_title = L('교육기관의 업무 통합','教育机构的业务整合','Connecting school operations')
headline = L(('흩어진 학습 기록을','한 플랫폼으로'),('把分散的学习记录','整合到一个平台'),('Bringing scattered records','into one school platform'))
problem = L(
'평가 결과는 외부 서비스에, 학습 자료는 폴더와 종이 그림책에 흩어져 있었습니다. 홈페이지와 메신저로 오간 정보까지 직원이 직접 연결했습니다. 저는 학생 한 명의 수업을 기준으로 이 과정을 다시 설계했습니다.',
'测评结果保存在外部系统，学习资料分散在本地文件夹和纸质绘本中。工作人员还要手动汇总网站和聊天软件里的信息。我以每个学生的每次课为单位，重新梳理了这套流程。',
'Assessments were in a separate service, materials in folders and printed books. Staff had to piece these together with information from the website and messaging app. I redesigned the workflow around each student’s lesson.')
before = L('통합 전','整合前','Before')
after = L('통합 후','整合后','After')
comparison = [
 (L('평가 서비스와 별도 파일','测评系统和单独的记录表','Test service and separate files'),
  L('학생별 평가 결과와 학습 이력 연결','测评结果归入学生学习档案','Assessment results in each student’s history')),
 (L('종이 그림책과 오프라인 폴더','纸质绘本和本地文件夹','Printed books and offline folders'),
  L('디지털 도서와 읽기 활동 기록 연결','电子图书关联阅读记录','Digital library linked to reading activity')),
 (L('홈페이지와 메신저에서 내역 확인','在网站和聊天记录中查找信息','Website and message history'),
  L('학습 리포트를 학부모 화면에서 확인','家长在同一页面查看学习报告','Progress reports in the parent view'))]
case_link = L('설계 과정과 운영 사례','设计过程与运营实例','Explore the design decisions')
now = L('현재','至今','Present')
since = L('2026년 3월부터','2026.03 至今','Since Mar 2026')
jobs = [
 ('2019.08', None, L('재무·기술 매니저','财务与技术经理','Finance & Technology Manager'),
  L('영어 교육기관 · 중국 선전','英语教育机构 · 中国深圳','English language school · Shenzhen, China'),
  [L('장부, 예산, 현금 흐름을 관리하고 외부 회계법인과 월별·연간 결산을 진행합니다.',
     '负责账务、预算和现金流管理，与外部会计师事务所协作完成月结和年结。',
     'Manage the books, budget and cash flow. Work with external accountants on monthly and annual closes.'),
   L('2026년 3월부터 수강권 결제, 출결, 학습 평가와 학부모 리포트를 연결하는 플랫폼을 설계하고 운영합니다.',
     '自2026年3月起，负责设计并运营贯通课包购买、考勤、学习测评和家长报告的平台。',
     'Since March 2026, I have designed and operated a platform linking lesson purchases, attendance, assessments and parent reports.')]),
 ('2014.01', '2017.12', L('산업재 구매영업','工业品采购服务与大客户管理','Industrial procurement & B2B sales'),
  L('기업 구매 서비스사 · 한국 서울','企业采购服务公司 · 韩国首尔','Procurement services company · Seoul, Korea'),
  [L('중공업·화학 분야 고객의 가격과 납기, 공급 조건을 협의하고 신설 법인의 구매 절차와 공급 체계를 설계했습니다.',
     '为重工和化工企业客户协调价格、交期与供货条款，并为新设公司设计采购流程和供应体系。',
     'Negotiated pricing, delivery schedules and supply terms for industrial and chemical accounts. Designed purchasing and supply processes for a newly established company.'),
   L('철강·구리·니켈의 가격과 수급 동향을 정리해 고객에게 제공했습니다. 2017년에는 팀 매니저로 중공업 그룹 고객을 총괄했습니다.',
     '跟踪钢材、铜、镍的价格及供需变化，为客户编写市场简报。2017年担任团队经理，统筹重工集团客户业务。',
     'Prepared client briefings on steel, copper and nickel markets. Led a heavy industry group account as team manager in 2017.')])]
edu = L('학력과 언어','教育与语言','Education & languages')
degree = L('경영학 학사 · 한국 서울','工商管理学士 · 韩国首尔','BBA · Seoul, Korea')
languages = L('한국어 모국어, 중국어·영어 업무 가능','韩语母语，中文和英语可用于工作','Native Korean, working proficiency in Mandarin and English')
samples_note = L(
'실무 주제를 바탕으로 별도로 만든 예제와 분석입니다. 데모는 가상 데이터를 사용합니다.',
'以下为围绕实际业务问题独立制作的示例和分析。演示使用模拟数据。',
'Independent examples and research inspired by my work. The demos use fictional data.')
projects = [
 ('prepaid-ledger', L('선불 수강권 원장','预付课时账本','Prepaid lesson ledger'),
  L('결제, 차감, 취소 기록으로 잔액을 대조하는 원리','用购买、扣减和取消记录核对余额','Reconciling balances against purchases, deductions and cancellations')),
 ('oral-reading-lab', L('영어 낭독 평가 실험','英语朗读测评实验','Oral reading study'),
  L('음성 인식이 잘못 표시한 단어를 교사가 검토하는 방법','教师如何复核语音识别标注的错词','How teachers can review errors flagged by speech recognition')),
 ('ai-memory-watch', L('AI 메모리 수급 보고서','AI 存储市场供需报告','AI memory market brief'),
  L('공개 자료로 분석한 HBM·DRAM·낸드 수급과 전망','根据公开资料分析 HBM、DRAM 和 NAND 的供需前景','HBM, DRAM and NAND supply outlook based on public sources'))]
disclosure = L('회사명과 내부 자료는 공개하지 않습니다. 지원 관련 연락은 제출한 이력서의 연락처를 이용해 주세요.',
'本页不披露任职单位名称及内部资料。招聘联系请使用应聘简历中的联系方式。',
'Employer names and internal records are private. For hiring inquiries, please use the contact details on my submitted résumé.')
ai = L('사이트와 예제 제작에 AI 코딩 도구를 사용했습니다.','网站和示例使用 AI 编程工具辅助制作。','I used AI coding tools to build this site and the examples.')
role = L('담당 업무','我的职责','My role')
role_body = L(
'재무와 운영을 맡으며 겪은 문제를 바탕으로 각 단계에서 누가 어떤 기록을 남기고 확인해야 하는지 정했습니다. AI 코딩 도구를 활용해 플랫폼을 구축하고, 실제 화면에서 업무 흐름을 검토하며 운영합니다.',
'结合财务和日常运营中的问题，我明确了每个环节由谁记录、谁核对、核对什么。我借助 AI 编程工具搭建平台，在实际界面逐步核验流程，并负责日常运营。',
'Drawing on my finance and operations work, I defined who records and checks each step. I used AI coding tools to build the platform, reviewed workflows on screen and now run the system.')
workflow = L('수업 한 건이 남기는 기록','一节课如何留下完整记录','Following a lesson through the system')
steps = [
 (L('수강권 구매','购买课包','Purchase'),
  L('결제 금액과 제공할 수업 횟수를 기록합니다.','记录实付金额和可用课时。','Record the payment and lessons owed.')),
 (L('출결 확정','确认考勤','Attendance'),
  L('수업에 참여한 학생의 출결을 확정합니다.','确认学生出勤情况。','Confirm who attended the lesson.')),
 (L('수강권 차감','扣减课时','Deduction'),
  L('차감 내역과 수강권 잔액을 대조합니다.','核对扣课记录与剩余课时。','Check deductions against the remaining balance.')),
 (L('평가 기록','记录测评','Assessment'),
  L('읽기 활동과 평가 결과를 학생별로 모읍니다.','按学生汇总阅读活动和测评结果。','Collect reading activity and results for each student.')),
 (L('학부모 확인','家长查看','Parent report'),
  L('학부모는 학습 리포트에서 결과를 확인합니다.','家长通过学习报告查看结果。','Parents review progress in the report.'))]
decisions_title = L('운영 예외 처리','如何处理日常运营中的例外情况','Decisions behind the workflow')
decisions = [
 (L('취소된 수업의 기록은 어떻게 남길까?','取消课程后，如何保留原有记录？','What happens to a cancelled lesson?'),
  L('수업을 삭제하면 보강이나 수강권 차감의 근거를 찾기 어렵습니다. 수업은 취소 상태로 남기고, 금액이나 횟수를 바로잡을 때는 조정 내역을 추가하도록 설계했습니다. 잔액과 변동 이력을 대조해 차이가 있는지 확인할 수 있습니다.',
  '删除课程后，补课和扣课就难以追溯。我保留了已取消的课程，金额或课时有误时追加调整记录。工作人员可以比对余额和变动明细，检查两者是否一致。',
  'Deleting a lesson obscures the reason for a make-up class or deduction. I kept cancelled lessons on record and used adjustment entries for corrections. Staff can compare balances with the transaction history.')),
 (L('지점마다 수업 시간이 다르면 무엇을 옮길까?','校区之间的课时长度不同，如何转课？','How should credits transfer between centres?'),
  L('지점마다 수업 한 회의 길이가 달라, 학생이 지점을 옮길 때 남은 시간을 기준으로 횟수를 환산하도록 했습니다. 예를 들어 60분 수업 3회는 90분 수업 2회와 같은 180분입니다.',
  '各校区每节课的时长不同。我将剩余上课时间作为转校区时的换算依据。例如，3节60分钟的课和2节90分钟的课都是180分钟。',
  'Lesson lengths varied by location. I used remaining teaching time to calculate the new balance. For example, three 60-minute lessons and two 90-minute lessons both represent 180 minutes.')),
 (L('녹음에 문제가 있을 때 점수를 매겨도 될까?','录音不合格时，应该打分吗？','Should an unusable recording get a score?'),
  L('무음이거나 읽은 분량이 부족한 녹음은 채점에서 제외했습니다. 학습을 격려하기 위해 표시 점수를 조정할 때도 원점수를 따로 보관합니다. 두 점수 모두 교사의 평가를 대체할 수 있는지 검증하지 않았습니다.',
  '静音或朗读内容不足的录音不参与打分。为了鼓励学生而调整展示分数时，系统也保留原始分数。目前尚未验证这些分数能否替代教师评价。',
  'I excluded silent and incomplete recordings from scoring. Where the display score is adjusted to encourage practice, the system keeps the original score. Neither score has been validated as a substitute for teacher assessment.'))]
outcome = L('운영에서 달라진 점','实际变化','What changed')
outcome_body = L(
'직원이 여러 곳에서 찾아 연결하던 평가 결과와 학습 이력을 학생별로 볼 수 있게 됐습니다. 출결과 수강권 차감은 같은 수업을 기준으로 확인하고, 학부모도 플랫폼에서 학습 결과를 볼 수 있습니다.',
'过去需要员工跨系统整理的测评结果和学习记录，现在可以按学生查看。考勤和扣课可按同一节课核对，家长也能在平台查看学习报告。',
'Staff can now see assessment results and learning history together for each student. Attendance and deductions refer to the same lesson, and families can view progress on the platform.')
note = L('학생 정보와 내부 화면은 제외하고 업무 절차를 재구성했습니다.',
'本案例根据业务流程整理，未展示真实学生信息或内部界面。',
'This account describes the workflow without student data or internal screenshots.')
back = L('프로필로 돌아가기','返回个人简介','Back to profile')
