# -*- coding: utf-8 -*-
"""Service pages: English copy and its Arabic twin live side by side.
Add a service: add a dict to SERVICES (and a panel in PANELS or NEW_PANELS). Pages, sitemap, home grid and footer follow."""
from panels import PANELS

NEW_PANELS = {
'cloud-and-devops': '''<div class="panel">
          <div class="bar"><i></i><i></i><i></i><em>Release pipeline</em></div>
          <div class="code" data-anim="check">
<span class="h">release pipeline</span><br>
<span class="ok">[x]</span> code built<br>
<span class="ok">[x]</span> automated tests passed<br>
<span class="ok">[x]</span> deployed to staging<br>
<span class="wait">[ ]</span> your approval to go live
          </div>
        </div>
        <p class="cap">Illustration of a typical release pipeline.</p>''',
'ui-ux-design': '''<div class="panel">
          <div class="bar"><i></i><i></i><i></i><em>Design review</em></div>
          <div class="body">
            <table class="q roster">
              <thead><tr><th>Screen</th><th>Stage</th><th>Status</th></tr></thead>
              <tbody data-anim="roster">
                <tr><td>Sign in</td><td>Final design</td><td><span class="pill g">Approved</span></td></tr>
                <tr><td>Dashboard</td><td>Clickable draft</td><td><span class="pill b">In review</span></td></tr>
                <tr><td>Settings</td><td>Sketch</td><td><span class="pill a">Up next</span></td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <p class="cap">Illustration of a design review. Not client data.</p>''',
}
PANELS = dict(PANELS, **NEW_PANELS)

# Each service: en / ar pair for every visible string.
SERVICES = [
dict(slug='ai-and-automation',
 name=('AI and automation','الذكاء الاصطناعي والأتمتة'),
 card=('Assistants and automation for the tasks that cost your team time.','مساعدون وأتمتة للمهام التي تستهلك وقت فريقك.'),
 h1=('AI and automation that does real work.','ذكاء اصطناعي وأتمتة يؤديان عملاً حقيقياً.'),
 lede=("Assistants and automation for the work that fills your team's day, with a person checking anything the AI is unsure about.","مساعدون وأتمتة للعمل الذي يملأ يوم فريقك، مع شخص يراجع كل ما لا يكون الذكاء الاصطناعي متأكداً منه."),
 desc=('AI and automation from AiTxSol: assistants and workflow automation for the tasks that cost your team time, with a person reviewing anything uncertain.','الذكاء الاصطناعي والأتمتة من AiTxSol: مساعدون وأتمتة لسير العمل للمهام التي تستهلك وقت فريقك، مع شخص يراجع كل ما فيه شك.'),
 h2=('AI that does real work, not demos.','ذكاء اصطناعي يؤدي عملاً حقيقياً، لا عروضاً تجريبية.'),
 p=('We apply AI to the tasks that cost your team time every day, and we are upfront about where it helps and where it does not.','نطبّق الذكاء الاصطناعي على المهام التي تستهلك وقت فريقك كل يوم، ونكون صريحين بشأن أين ينفع وأين لا ينفع.'),
 bullets=[('Assistants and automation built around your actual workflows','مساعدون وأتمتة مبنية حول سير عملك الفعلي'),
          ('A person reviews anything the AI is unsure about','شخص يراجع كل ما لا يكون الذكاء الاصطناعي متأكداً منه'),
          ('Clear assumptions and limits, written down before we build','افتراضات وحدود واضحة، تُكتب قبل أن نبدأ البناء')],
 more=('See how a project runs','تعرّف على سير المشروع'), more_href='#process',
 inc=[(('Finding the right task','اختيار المهمة المناسبة'),('We start with the work that costs your team the most time and check whether AI suits it.','نبدأ بالعمل الذي يستهلك أكبر قدر من وقت فريقك ونتحقق مما إذا كان الذكاء الاصطناعي يناسبه.')),
      (('Assistants and automation','المساعدون والأتمتة'),('Tools that sort, answer, summarise or route work, built around the way your team already works.','أدوات تفرز العمل وتجيب وتلخّص وتوجّه، مبنية حول الطريقة التي يعمل بها فريقك أصلاً.')),
      (('A person in the loop','شخص ضمن الحلقة'),('A person checks anything the AI is unsure about, so mistakes are caught before they reach customers.','يراجع شخص كل ما لا يكون الذكاء الاصطناعي متأكداً منه، فتُكتشف الأخطاء قبل أن تصل إلى العملاء.')),
      (('Measured results','نتائج مقيسة'),('We test accuracy and show you the numbers before anything goes live.','نختبر الدقة ونعرض عليك الأرقام قبل أن يُطلق أي شيء.'))]),
dict(slug='web-and-mobile-apps',
 name=('Web and mobile apps','تطبيقات الويب والجوال'),
 card=('Web and mobile apps, designed, built and shipped by one team.','تطبيقات ويب وجوال يصمّمها ويبنيها ويسلّمها فريق واحد.'),
 h1=('Web and mobile apps you can watch take shape.','تطبيقات ويب وجوال ترى كيف تتشكّل أمام عينيك.'),
 lede=('Web and mobile applications designed, built and shipped by one team, with progress you can see at every step.','تطبيقات ويب وجوال يصمّمها ويبنيها ويسلّمها فريق واحد، مع تقدّم تراه في كل خطوة.'),
 desc=('Web and mobile app development from AiTxSol: backend, frontend, mobile and UI/UX from one team, with a shared project board and regular demos.','تطوير تطبيقات الويب والجوال من AiTxSol: الواجهة الخلفية والأمامية والجوال وتصميم التجربة من فريق واحد، مع لوحة مشروع مشتركة وعروض دورية.'),
 h2=('Delivery you can see.','تسليم تراه بعينك.'),
 p=('Web and mobile applications, designed, built and shipped by one team. You always know what is done, what is next and what is blocked.','تطبيقات ويب وجوال يصمّمها ويبنيها ويسلّمها فريق واحد. تعرف دائماً ما أُنجز، وما التالي، وما المتعطّل.'),
 bullets=[('Backend, frontend, mobile and UI/UX under one roof','الواجهة الخلفية والأمامية والجوال وتصميم التجربة تحت سقف واحد'),
          ('A shared project board and regular demos','لوحة مشروع مشتركة وعروض دورية'),
          ('Bad news travels first, with a plan attached','الأخبار السيئة تصل أولاً، ومعها خطة')],
 more=('See how a project runs','تعرّف على سير المشروع'), more_href='#process',
 inc=[(('Web applications','تطبيقات الويب'),('Customer portals, internal tools and business systems that run in the browser.','بوابات للعملاء وأدوات داخلية وأنظمة أعمال تعمل في المتصفح.')),
      (('Mobile apps','تطبيقات الجوال'),('Mobile apps for your customers or your staff.','تطبيقات جوال لعملائك أو لموظفيك.')),
      (('Backend and integrations','الواجهة الخلفية والتكامل'),('The server side of your product, and the connections to the systems you already use.','الجانب الخادمي لمنتجك، والربط مع الأنظمة التي تستخدمها أصلاً.')),
      (('Launch and afterwards','الإطلاق وما بعده'),('We help you release the product and keep improving it once people are using it.','نساعدك على إطلاق المنتج ومواصلة تحسينه بعد أن يبدأ الناس باستخدامه.'))]),
dict(slug='cloud-and-devops',
 name=('Cloud and DevOps','السحابة وDevOps'),
 card=('Hosting, releases and monitoring that keep software running.','استضافة وإصدارات ومراقبة تُبقي البرمجيات تعمل.'),
 h1=('Cloud and DevOps that keep your software running.','سحابة وDevOps تُبقيان برمجياتك تعمل.'),
 lede=('The hosting, release process and monitoring that keep your software running and your releases uneventful.','الاستضافة وعملية الإصدار والمراقبة التي تُبقي برمجياتك تعمل وتجعل إصداراتك هادئة بلا مفاجآت.'),
 desc=('Cloud and DevOps from AiTxSol: cloud hosting, automated builds and releases, and monitoring so your software keeps running and problems are seen early.','السحابة وDevOps من AiTxSol: استضافة سحابية وبناء وإصدار آليان ومراقبة، لتبقى برمجياتك تعمل وتُكتشف المشكلات مبكراً.'),
 h2=('Software that stays up and ships safely.','برمجيات تبقى قيد التشغيل وتُصدَر بأمان.'),
 p=('We set up the hosting, deployment and monitoring around your software, so releases become routine and problems are noticed early.','نجهّز الاستضافة والنشر والمراقبة حول برمجياتك، لتصبح الإصدارات أمراً معتاداً وتُلاحَظ المشكلات مبكراً.'),
 bullets=[('Automated builds and releases, so every change ships the same way','بناء وإصدار آليان، فتُنشر كل تغييرات بالطريقة نفسها'),
          ('Hosting set up on the cloud platform that suits you','استضافة مهيّأة على المنصة السحابية التي تناسبك'),
          ('Monitoring and alerts, so problems are seen early','مراقبة وتنبيهات، فتُرى المشكلات مبكراً')],
 more=('See how a project runs','تعرّف على سير المشروع'), more_href='#process',
 inc=[(('Cloud setup','تهيئة السحابة'),('Hosting, networking and storage set up on the platform you choose.','استضافة وشبكات وتخزين مهيّأة على المنصة التي تختارها.')),
      (('Automated releases','إصدارات آلية'),('Pipelines that build, test and deploy your software the same way each time.','مسارات تبني برمجياتك وتختبرها وتنشرها بالطريقة نفسها في كل مرة.')),
      (('Monitoring','المراقبة'),('Dashboards and alerts that show how your software is doing.','لوحات وتنبيهات تُظهر حال برمجياتك.')),
      (('Environments and backups','البيئات والنسخ الاحتياطي'),('Separate test and live environments, with backups and a plan for restoring them.','بيئتان منفصلتان للاختبار والتشغيل، مع نسخ احتياطية وخطة لاستعادتها.'))]),
dict(slug='ui-ux-design',
 name=('UI/UX design','تصميم الواجهات وتجربة المستخدم'),
 card=('Flows and screens that are easy to understand and use.','مسارات وشاشات يسهل فهمها واستخدامها.'),
 h1=('Design that people find easy to use.','تصميم يجده الناس سهل الاستخدام.'),
 lede=('Flows, screens and clickable designs that make your product easy to understand before it is built.','مسارات وشاشات وتصاميم قابلة للنقر تجعل منتجك سهل الفهم قبل بنائه.'),
 desc=('UI/UX design from AiTxSol: user flows, wireframes, clickable prototypes and visual design, reviewed with you before development starts.','تصميم الواجهات وتجربة المستخدم من AiTxSol: مسارات المستخدم والمخططات الأولية والنماذج القابلة للنقر والتصميم المرئي، تُراجَع معك قبل بدء التطوير.'),
 h2=('Screens people understand the first time.','شاشات يفهمها الناس من المرة الأولى.'),
 p=('We design the flows and screens of your product around the people who will use it, and show you clickable designs before anything is built.','نصمّم مسارات منتجك وشاشاته حول الأشخاص الذين سيستخدمونه، ونعرض عليك تصاميم قابلة للنقر قبل بناء أي شيء.'),
 bullets=[('Flows and screens planned around real tasks','مسارات وشاشات مخطّطة حول مهام حقيقية'),
          ('Clickable designs you review before development starts','تصاميم قابلة للنقر تراجعها قبل بدء التطوير'),
          ('A shared design system, so screens stay consistent','نظام تصميم مشترك، فتبقى الشاشات متّسقة')],
 more=('See how a project runs','تعرّف على سير المشروع'), more_href='#process',
 inc=[(('Research and flows','البحث والمسارات'),('We learn who will use the product and map the steps they take to get things done.','نتعرّف على من سيستخدم المنتج ونرسم الخطوات التي يتبعها لإنجاز مهامه.')),
      (('Wireframes and prototypes','المخططات والنماذج الأولية'),('Sketches and clickable prototypes you can try before development begins.','رسومات أولية ونماذج قابلة للنقر تجرّبها قبل بدء التطوير.')),
      (('Visual design','التصميم المرئي'),('Colours, type and components that fit your brand and stay consistent across screens.','ألوان وخطوط ومكوّنات تناسب علامتك وتبقى متّسقة عبر الشاشات.')),
      (('Handover to developers','التسليم للمطوّرين'),('Designs and assets prepared so developers can build them accurately.','تصاميم وملفات مجهّزة ليبنيها المطوّرون بدقة.'))]),
dict(slug='quality-assurance',
 name=('Quality assurance','ضمان الجودة'),
 card=('Testing that runs through every release, not after it.','اختبار يرافق كل إصدار، لا يأتي بعده.'),
 h1=('Quality assurance built into every release.','ضمان جودة مدمج في كل إصدار.'),
 lede=('Testing that runs through the build, so what reaches you has already been checked.','اختبار يرافق البناء كله، فما يصلك يكون قد جرى فحصه.'),
 desc=('Quality assurance from AiTxSol: testing before every release, reviewed work and plainly reported issues, so what reaches you has been checked.','ضمان الجودة من AiTxSol: اختبار قبل كل إصدار وعمل مُراجَع ومشكلات تُبلَّغ بوضوح، فما يصلك يكون قد جرى فحصه.'),
 h2=('Quality is part of every release.','الجودة جزء من كل إصدار.'),
 p=('Testing is not a final step we hope to have time for. It runs through the build, so what reaches you has been checked.','الاختبار ليس خطوة أخيرة نأمل أن يتسع لها الوقت. إنه يرافق البناء كله، فما يصلك يكون قد جرى فحصه.'),
 bullets=[('Testing before every release','اختبار قبل كل إصدار'),('Work reviewed before it ships','مراجعة العمل قبل تسليمه'),('Issues reported plainly, with a fix date','يُبلَّغ عن المشكلات بوضوح، مع تحديد موعد لإصلاحها')],
 more=('Read our principles','اقرأ مبادئنا'), more_href='#values',
 inc=[(('Test planning','تخطيط الاختبار'),('We agree what will be tested, and how, before building starts.','نتفق على ما سيُختبر وعلى طريقة اختباره قبل أن يبدأ البناء.')),
      (('Manual and automated testing','اختبار يدوي وآلي'),('People and scripts checking that features work the way they should.','أشخاص وسكربتات يتحقّقون من أن الميزات تعمل كما ينبغي.')),
      (('Regression checks','فحوصات الانحدار'),('Re-checking existing features so that new changes do not break them.','إعادة فحص الميزات القائمة حتى لا تُفسدها التغييرات الجديدة.')),
      (('Clear issue reports','تقارير واضحة عن المشكلات'),('Problems reported in plain language, with a date for the fix.','تُبلَّغ المشكلات بلغة واضحة، مع تاريخ للإصلاح.'))]),
dict(slug='call-center-support',
 name=('Call center operations','عمليات مراكز الاتصال'),
 card=('Helpdesk and call center support with a clear path to specialists.','دعم مكتب مساعدة ومركز اتصال بمسار واضح إلى المختصين.'),
 h1=('Call center operations that keep customers.','عمليات مركز اتصال تحافظ على عملائك.'),
 lede=('Inbound call center and helpdesk support, from first-line answers to technical escalation.','دعم وارد لمركز الاتصال ومكتب المساعدة، من الإجابات الأولى إلى التصعيد التقني.'),
 desc=('Call center and helpdesk support from AiTxSol: first-line answers, technical escalation, flexible hours and regular reporting.','دعم مركز الاتصال ومكتب المساعدة من AiTxSol: إجابات أولى وتصعيد تقني وساعات عمل مرنة وتقارير دورية.'),
 h2=('Call center operations that keep customers.','عمليات مركز اتصال تحافظ على عملائك.'),
 p=('Inbound call center and helpdesk support, from first-line answers to technical escalation, run with clear expectations and regular reporting.','دعم وارد لمركز الاتصال ومكتب المساعدة، من الإجابات الأولى إلى التصعيد التقني، يُدار بتوقعات واضحة وتقارير دورية.'),
 bullets=[('First-line support with a clear path to specialists','دعم أول بمسار واضح إلى المختصين'),('Expectations agreed up front and reported on','توقعات متفق عليها مسبقاً ويُبلَّغ عنها'),('Flexible working hours to suit your time zone','ساعات عمل مرنة تناسب منطقتك الزمنية')],
 more=('Talk to us about support','تحدّث إلينا عن الدعم'), more_href='#contact',
 inc=[(('First-line support','الدعم الأول'),("Answering your customers' questions and logging their requests.",'الإجابة عن أسئلة عملائك وتسجيل طلباتهم.')),
      (('Technical escalation','التصعيد التقني'),('A clear path to specialists for the harder problems.','مسار واضح إلى المختصين للمشكلات الأصعب.')),
      (('Flexible hours','ساعات مرنة'),('Coverage arranged around your time zone.','تغطية مرتّبة بحسب منطقتك الزمنية.')),
      (('Regular reporting','تقارير دورية'),('Expectations agreed up front, and reports on how the team is doing against them.','توقعات متفق عليها مسبقاً، وتقارير عن أداء الفريق مقارنةً بها.'))]),
dict(slug='staff-augmentation',
 name=('Staff augmentation','تعزيز الفريق بكفاءات إضافية'),
 card=('Engineers, testers and support agents added to your own team.','مهندسون ومختبرون ووكلاء دعم يُضافون إلى فريقك.'),
 h1=('Extra people for your team, when you need them.','أشخاص إضافيون لفريقك عند حاجتك إليهم.'),
 lede=('Engineers, designers, testers, support agents or a project manager added to your own team.','مهندسون أو مصمّمون أو مختبرون أو وكلاء دعم أو مدير مشروع يُضافون إلى فريقك.'),
 desc=('Staff augmentation from AiTxSol: add engineers, designers, testers, support agents or a project manager to your team, working in your tools and to your priorities.','تعزيز الفريق من AiTxSol: أضف مهندسين أو مصمّمين أو مختبرين أو وكلاء دعم أو مدير مشروع إلى فريقك، يعملون في أدواتك وبحسب أولوياتك.'),
 h2=('Extra people for your team, when you need them.','أشخاص إضافيون لفريقك عند حاجتك إليهم.'),
 p=('Add engineers, designers, testers, support agents or a project manager to your own team. They work in your tools and to your priorities, so you direct the work and we make sure the right people are in place.','أضف مهندسين أو مصمّمين أو مختبرين أو وكلاء دعم أو مدير مشروع إلى فريقك. يعملون في أدواتك وبحسب أولوياتك، فتوجّه أنت العمل ونحرص نحن على وجود الأشخاص المناسبين.'),
 bullets=[('Skilled people who join your standups, boards and reviews','أشخاص مهرة ينضمّون إلى اجتماعاتكم اليومية ولوحاتكم ومراجعاتكم'),('Start with one or two people, then add or reduce as your needs change','ابدأ بشخص أو اثنين، ثم زد أو قلّل بحسب تغيّر احتياجاتك'),('A committed monthly block of hours, with time reports included','حزمة ساعات شهرية ملتزَم بها، مع تقارير الوقت')],
 more=('Talk to us about extending your team','تحدّث إلينا عن تعزيز فريقك'), more_href='#contact',
 inc=[(('Engineers and testers','المهندسون والمختبرون'),('Developers and QA engineers who join your sprint team.','مطوّرون ومهندسو جودة ينضمّون إلى فريق السبرنت لديك.')),
      (('Designers and project managers','المصمّمون ومديرو المشاريع'),('UI/UX designers and a project manager to keep the work organised.','مصمّمو واجهات وتجربة ومدير مشروع لإبقاء العمل منظّماً.')),
      (('Support agents','وكلاء الدعم'),('People to staff your helpdesk or call center queue.','أشخاص لتشغيل مكتب المساعدة أو طابور مركز الاتصال لديك.')),
      (('Time reports','تقارير الوقت'),('A committed monthly block of hours, with time reports included.','حزمة ساعات شهرية ملتزَم بها، مع تقارير الوقت.'))]),
dict(slug='digital-marketing',
 name=('Digital marketing and growth','التسويق الرقمي والنمو'),
 card=('Performance marketing, SEO and paid advertising, built around data.','تسويق قائم على الأداء وتحسين محركات البحث وإعلانات مدفوعة، بالاعتماد على البيانات.'),
 h1=('Digital marketing and growth, built around data.','التسويق الرقمي والنمو، بالاعتماد على البيانات.'),
 lede=('Performance marketing, SEO, paid advertising, keyword research and content optimisation, built around data and qualified leads.','تسويق قائم على الأداء، وتحسين محركات البحث، وإعلانات مدفوعة، وبحث الكلمات المفتاحية، وتحسين المحتوى، بالاعتماد على البيانات وجذب عملاء محتملين مؤهلين.'),
 desc=('Digital marketing and growth from AiTxSol: performance marketing, SEO, paid advertising, keyword research and content optimisation, built around data and qualified leads.','التسويق الرقمي والنمو من AiTxSol: تسويق قائم على الأداء، وتحسين محركات البحث، وإعلانات مدفوعة، وبحث الكلمات المفتاحية، وتحسين المحتوى، بالاعتماد على البيانات وجذب عملاء محتملين مؤهلين.'),
 h2=('Marketing built around data and qualified leads.','تسويق مبني على البيانات وعلى جذب عملاء محتملين مؤهلين.'),
 p=('Our digital marketing lead specialises in performance marketing, SEO, paid advertising, keyword research and content optimisation, with experience across healthcare, SaaS, e-commerce and travel.','يتخصص قائد التسويق الرقمي لدينا في التسويق القائم على الأداء، وتحسين محركات البحث، والإعلانات المدفوعة، وبحث الكلمات المفتاحية، وتحسين المحتوى، مع خبرة في قطاعات الرعاية الصحية والبرمجيات كخدمة والتجارة الإلكترونية والسفر.'),
 bullets=[('A strategy built around data and the qualified leads you want','استراتيجية مبنية على البيانات وعلى العملاء المحتملين المؤهلين الذين تريدهم'),('Performance marketing, SEO and paid advertising run by one lead','التسويق القائم على الأداء وتحسين محركات البحث والإعلانات المدفوعة يديرها قائد واحد'),('Plain monthly reports on what worked and what we will change','تقارير شهرية واضحة عمّا نجح وما سنغيّره')],
 more=('Talk to us about marketing','تحدّث إلينا عن التسويق'), more_href='#contact',
 inc=[(('Performance marketing','التسويق القائم على الأداء'),('Campaigns planned around clear goals, with marketing costs kept under control.','حملات مخطّطة حول أهداف واضحة، مع ضبط تكاليف التسويق.')),
      (('SEO and keyword research','تحسين محركات البحث وبحث الكلمات المفتاحية'),('Finding the words your customers search for, so the right people find you.','معرفة الكلمات التي يبحث بها عملاؤك، ليجدك الأشخاص المناسبون.')),
      (('Paid advertising','الإعلانات المدفوعة'),('Paid campaigns aimed at qualified leads.','حملات مدفوعة موجّهة إلى عملاء محتملين مؤهلين.')),
      (('Content optimisation','تحسين المحتوى'),('Improving your pages so they answer what people ask and show up in search.','تحسين صفحاتك لتجيب عمّا يسأل عنه الناس وتظهر في نتائج البحث.'))]),
]

# Shared page copy
COMMON = {
 'Other services': 'خدمات أخرى',
 'Choose a service to see what it includes and how we work on it.': 'اختر خدمة لترى ما تشمله وكيف نعمل عليها.',
 'Software, support and marketing from one team.': 'برمجيات ودعم وتسويق من فريق واحد.',
 'What it includes': 'ما تشمله الخدمة',
 'Learn more': 'اعرف المزيد',
 'See all services': 'اطّلع على كل الخدمات',
 'Tell us what you need.': 'أخبرنا بما تحتاج إليه.',
 'Send a short note about your project. We reply with honest questions and a clear next step.': 'أرسل ملاحظة قصيرة عن مشروعك. نردّ عليك بأسئلة صادقة وخطوة تالية واضحة.',
 'Release pipeline': 'مسار الإصدار', 'release pipeline': 'مسار الإصدار',
 'code built': 'اكتمل بناء الشيفرة', 'automated tests passed': 'نجحت الاختبارات الآلية',
 'deployed to staging': 'نُشرت في بيئة الاختبار', 'your approval to go live': 'موافقتك على الإطلاق',
 'Illustration of a typical release pipeline.': 'رسم توضيحي لمسار إصدار نموذجي.',
 'Design review': 'مراجعة التصميم', 'Screen': 'الشاشة', 'Stage': 'المرحلة',
 'Sign in': 'تسجيل الدخول', 'Final design': 'التصميم النهائي', 'Approved': 'معتمد',
 'Dashboard': 'لوحة المعلومات', 'Clickable draft': 'مسودة قابلة للنقر', 'In review': 'قيد المراجعة',
 'Settings': 'الإعدادات', 'Sketch': 'رسم أولي', 'Up next': 'التالي',
 'Illustration of a design review. Not client data.': 'رسم توضيحي لمراجعة تصميم. وليس بيانات عميل.',
}

def title(s): return f'{s["name"][0]} – AiTxSol'
def title_ar(s): return f'{s["name"][1]} – AiTxSol'

def _build_ar():
    T, M = dict(COMMON), {}
    for s in SERVICES:
        for k in ('name','card','h1','lede','h2','p','more'):
            T[s[k][0]] = s[k][1]
        for b in s['bullets']: T[b[0]] = b[1]
        for (a,b) in s['inc']:
            T[a[0]] = a[1]; T[b[0]] = b[1]
        T[title(s)] = title_ar(s)
        M[s['desc'][0]] = s['desc'][1]
        M[title(s)] = title_ar(s)
    return T, M
AR_TEXT, AR_META = _build_ar()
BY_SLUG = {s['slug']: s for s in SERVICES}

def main_html(s):
    i = SERVICES.index(s)
    rel = [SERVICES[(i+k) % len(SERVICES)] for k in (1,2,3)]
    flip = ''
    bl = ''.join(f'\n          <li>{b[0]}</li>' for b in s['bullets'])
    inc = ''.join(f'\n        <li><h3>{a[0]}</h3><p>{b[0]}</p></li>' for a,b in s['inc'])
    rl = ''.join(f'\n        <li><a href="/services/{r["slug"]}/">{r["name"][0]}</a></li>' for r in rel)
    more_href = ('/'+s['more_href']) if s['more_href'].startswith('#') else s['more_href']
    return f'''<main id="top" class="view-service">
  <section class="sv-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/#services">What we do</a><span aria-current="page">{s["name"][0]}</span></nav>
      <h1>{s["h1"][0]}</h1>
      <p class="lede">{s["lede"][0]}</p>
      <div class="actions">
        <a class="btn btn-amber" href="/#contact">Talk to us</a>
        <a class="btn btn-light" href="/#services">See all services</a>
      </div>
    </div>
  </section>

  <section class="feature">
    <div class="wrap">
      <div class="copy">
        <h2>{s["h2"][0]}</h2>
        <p>{s["p"][0]}</p>
        <ul>{bl}
        </ul>
        <a class="more" href="{more_href}">{s["more"][0]}</a>
      </div>
      <div>
        {PANELS[s["slug"]]}
      </div>
    </div>
  </section>

  <section class="sv-inc">
    <div class="wrap">
      <h2>What it includes</h2>
      <ul class="inc-grid">{inc}
      </ul>
    </div>
  </section>

  <section class="sv-rel">
    <div class="wrap">
      <h2>Other services</h2>
      <ul>{rl}
      </ul>
    </div>
  </section>

  <section class="sv-cta">
    <div class="wrap">
      <div>
        <h2>Tell us what you need.</h2>
        <p>Send a short note about your project. We reply with honest questions and a clear next step.</p>
      </div>
      <a class="btn btn-amber" href="/#contact">Talk to us</a>
    </div>
  </section>
</main>'''

ART = {'ai-and-automation': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><rect x="28" y="22" width="112" height="34" rx="10" fill="#fff" fill-opacity=".14"/><rect x="100" y="70" width="112" height="34" rx="10" fill="#F7792B" fill-opacity=".9"/><path d="M44 39h56M116 87h70" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><g stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"><circle cx="196" cy="34" r="4"/><path d="M196 18v8M196 42v8M180 34h8M204 34h8"/></g></svg>', 'web-and-mobile-apps': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><rect x="22" y="22" width="130" height="92" rx="8" fill="#fff" fill-opacity=".14"/><path d="M22 42h130" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="34" cy="32" r="2.5" fill="#F7792B"/><circle cx="44" cy="32" r="2.5" fill="#fff" fill-opacity=".6"/><path d="M36 58h60M36 72h96M36 86h44" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="158" y="44" width="52" height="84" rx="9" fill="#2A2D32" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="166" y="56" width="36" height="22" rx="4" fill="#F7792B"/><path d="M166 90h36M166 102h24" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>', 'cloud-and-devops': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><path d="M80 74a24 24 0 0 1 4-47 32 32 0 0 1 60 6 22 22 0 0 1 2 41z" fill="#fff" fill-opacity=".14" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><g stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M46 112h40M128 112h66"/><path d="M180 102l12 10-12 10"/></g><circle cx="106" cy="112" r="9" fill="#F7792B"/><path d="M102 112l3 3 6-7" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', 'ui-ux-design': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><rect x="26" y="20" width="188" height="100" rx="8" fill="#fff" fill-opacity=".14"/><rect x="40" y="34" width="60" height="38" rx="5" fill="#F7792B" fill-opacity=".9"/><path d="M114 38h86M114 52h70M114 66h50M40 88h160M40 102h110" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M166 76l4 30 8-9 10 14 5-3-10-14 12-3z" fill="#fff" stroke="#2A2D32" stroke-width="2" stroke-linejoin="round"/></svg>', 'quality-assurance': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><rect x="40" y="16" width="124" height="108" rx="9" fill="#fff" fill-opacity=".14"/><g stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M56 42l7 7 13-14"/><path d="M56 72l7 7 13-14"/></g><path d="M92 42h54M92 72h44" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="64" cy="102" r="5" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2.5"/><path d="M92 102h34" stroke="#fff" stroke-opacity=".4" stroke-width="2.5" stroke-linecap="round"/><circle cx="184" cy="92" r="26" fill="#F7792B"/><path d="M171 92l9 9 16-18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', 'call-center-support': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><path d="M62 80V68a46 46 0 0 1 92 0v12" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="52" y="74" width="20" height="34" rx="8" fill="#F7792B"/><rect x="144" y="74" width="20" height="34" rx="8" fill="#F7792B"/><path d="M154 108c0 14-14 18-34 18" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="176" y="30" width="46" height="28" rx="8" fill="#fff" fill-opacity=".14"/><path d="M186 44h26" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M186 58l-6 9 14-9" fill="#fff" fill-opacity=".14"/></svg>', 'staff-augmentation': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><g stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"><circle cx="62" cy="50" r="12"/><path d="M40 100c0-17 10-26 22-26s22 9 22 26"/><circle cx="118" cy="50" r="12"/><path d="M96 100c0-17 10-26 22-26s22 9 22 26"/></g><g stroke-dasharray="4 5" stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"><circle cx="188" cy="50" r="12"/><path d="M166 100c0-17 10-26 22-26s22 9 22 26"/></g><circle cx="206" cy="26" r="11" fill="#F7792B"/><path d="M206 20v12M200 26h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>', 'digital-marketing': '<svg viewBox="0 0 240 140" aria-hidden="true" focusable="false"><path d="M30 114h180" stroke="#fff" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="46" y="86" width="26" height="28" rx="3" fill="#fff" fill-opacity=".14"/><rect x="88" y="68" width="26" height="46" rx="3" fill="#fff" fill-opacity=".14"/><rect x="130" y="50" width="26" height="64" rx="3" fill="#fff" fill-opacity=".14"/><rect x="172" y="30" width="26" height="84" rx="3" fill="#F7792B"/><path d="M52 70l42-20 40-6 52-20" stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M176 20l12 2-4 12" stroke="#F7792B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'}

ICON = {'ai-and-automation': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="14" width="30" height="22" rx="6"/><path class="a-ant" d="M24 14V8M20 8h8"/><circle class="a-eye" cx="18" cy="25" r="2.2"/><circle class="a-eye a-wink" cx="30" cy="25" r="2.2"/><path class="a-mouth" d="M19 31h10"/></svg>', 'web-and-mobile-apps': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><g class="w-win"><rect x="5" y="9" width="28" height="22" rx="3"/><path d="M5 15h28"/></g><g class="w-ph"><rect x="29" y="19" width="14" height="22" rx="3" class="mk"/><path d="M34 37h4"/></g></svg>', 'cloud-and-devops': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 34a8 8 0 0 1-1-16 11 11 0 0 1 21 3 6.5 6.5 0 0 1-1 13z"/><path class="c-up" d="M20 27l4-4 4 4M24 23v10"/></svg>', 'ui-ux-design': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="30" height="24" rx="3"/><path d="M6 15h30M14 15v17"/><path class="u-cur mk" d="M30 28l3 14 4-5 6 3-8-10z"/></svg>', 'quality-assurance': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 5l15 6v11c0 10-6 17-15 21C15 39 9 32 9 22V11z"/><path class="q-tick" pathLength="1" d="M17 24l5 5 9-10"/></svg>', 'call-center-support': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><g class="k-ring"><path d="M10 28v-5a14 14 0 0 1 28 0v5"/><rect class="k-cup" x="6" y="26" width="8" height="12" rx="3"/><rect class="k-cup k-r" x="34" y="26" width="8" height="12" rx="3"/><path d="M38 38c0 5-6 6-12 6"/></g></svg>', 'staff-augmentation': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="17" cy="16" r="6"/><path d="M5 38c0-8 5-12 12-12s12 4 12 12"/><g class="s-new"><circle cx="35" cy="14" r="5" stroke-dasharray="3 3.5"/><path d="M33 26c6 0 10 4 10 11" stroke-dasharray="3 3.5"/></g></svg>', 'digital-marketing': '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 40h34"/><g class="m-bars"><path d="M11 34V24"/><path d="M20 34V18"/><path d="M29 34V22"/><path d="M38 34V10"/></g><path d="M11 18l9-8 9 5 9-9"/><path d="M33 6h5v5"/></svg>'}

def home_grid():
    cards = ''.join(f'''
        <li><a class="svc-card" href="/services/{s["slug"]}/">
          <span class="svc-ico">{ICON[s["slug"]]}</span>
          <h3>{s["name"][0]}</h3>
          <p>{s["card"][0]}</p>
          <span class="more">Learn more</span>
        </a></li>''' for s in SERVICES)
    return f'''<section id="services" class="svc-home">
    <div class="wrap">
      <h2>Software, support and marketing from one team.</h2>
      <p class="sub">Choose a service to see what it includes and how we work on it.</p>
      <ul class="svc-grid">{cards}
      </ul>
    </div>
  </section>'''
