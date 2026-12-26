# -*- coding: utf-8 -*-
"""Arabic (Modern Standard Arabic, RTL) renderer. build.py calls arabic(html, page)."""
import re

TEXT = {
# meta / titles
"AiTxSol – Where AI, IT and Technology become solutions": "AiTxSol – حيث يصبح الذكاء الاصطناعي وتقنية المعلومات حلولاً",
"Our team – AiTxSol": "فريقنا – AiTxSol",
# nav / common
"What we do": "ما نقدّمه", "How we work": "طريقة عملنا", "Our team": "فريقنا", "Process": "مراحل العمل",
"Working together": "التعاون معنا", "Talk to us": "تواصل معنا", "WhatsApp": "واتساب", "Email us": "راسلنا",
"Where AI, IT and Technology become solutions.": "حيث يصبح الذكاء الاصطناعي وتقنية المعلومات حلولاً.",
# hero
"AiTxSol is a software, AI and customer support company. We build products, automation and support operations for businesses that want honest estimates, progress they can see, and work they can rely on.":
"AiTxSol شركة برمجيات وذكاء اصطناعي ودعم عملاء. نبني المنتجات والأتمتة وعمليات الدعم للشركات التي تريد تقديرات صادقة، وتقدّماً ترونه بأنفسكم، وعملاً يمكنكم الاعتماد عليه.",
"Start a conversation": "ابدأ المحادثة",
"Honest estimates": "تقديرات صادقة", "Visible progress": "تقدّم ظاهر", "Quality above all": "الجودة أولاً",
# strip
"AI solutions": "حلول الذكاء الاصطناعي", "Automation": "الأتمتة", "Web applications": "تطبيقات الويب",
"Mobile apps": "تطبيقات الجوال", "UI/UX design": "تصميم الواجهات وتجربة المستخدم", "Cloud and DevOps": "السحابة وDevOps",
"Call center operations": "عمليات مراكز الاتصال", "Quality assurance": "ضمان الجودة", "Staff augmentation": "تعزيز الفريق بكفاءات إضافية",
# feature 1
"AI that does real work, not demos.": "ذكاء اصطناعي يؤدي عملاً حقيقياً، لا عروضاً تجريبية.",
"We apply AI to the tasks that cost your team time every day, and we are upfront about where it helps and where it does not.":
"نطبّق الذكاء الاصطناعي على المهام التي تستهلك وقت فريقك كل يوم، ونكون صريحين بشأن أين ينفع وأين لا ينفع.",
"Assistants and automation built around your actual workflows": "مساعدون وأتمتة مبنية حول سير عملك الفعلي",
"A person reviews anything the AI is unsure about": "شخص يراجع كل ما لا يكون الذكاء الاصطناعي متأكداً منه",
"Clear assumptions and limits, written down before we build": "افتراضات وحدود واضحة، تُكتب قبل أن نبدأ البناء",
"Talk to us about AI": "تحدّث إلينا عن الذكاء الاصطناعي",
"Example conversation": "مثال على محادثة",
"Our team sorts support emails by hand every morning. Can AI help?": "يفرز فريقنا رسائل الدعم الإلكترونية يدوياً كل صباح. هل يمكن للذكاء الاصطناعي المساعدة؟",
"Yes. Start by classifying and routing incoming emails, and have a person check anything the model is unsure about. We can scope that together.":
"نعم. ابدؤوا بتصنيف الرسائل الواردة وتوجيهها، واجعلوا شخصاً يراجع أي رسالة لا يكون النموذج متأكداً منها. يمكننا تحديد نطاق ذلك معاً.",
"Assumption: a few weeks of past emails to learn from.": "افتراض: بضعة أسابيع من الرسائل السابقة للتعلّم منها.",
"What could go wrong?": "ما الذي قد يسوء؟",
"Unusual requests may be misrouted at first. We would measure accuracy and show you the numbers before going live.":
"قد تُوجَّه الطلبات غير المعتادة إلى الجهة الخطأ في البداية. سنقيس الدقة ونعرض عليك الأرقام قبل الإطلاق.",
"Illustration of how we talk about AI projects. Not client data.": "رسم توضيحي لطريقة حديثنا عن مشاريع الذكاء الاصطناعي. وليس بيانات عميل.",
# feature 2
"Delivery you can see.": "تسليم تراه بعينك.",
"Web and mobile applications, designed, built and shipped by one team. You always know what is done, what is next and what is blocked.":
"تطبيقات ويب وجوال يصمّمها ويبنيها ويسلّمها فريق واحد. تعرف دائماً ما أُنجز، وما التالي، وما المتعطّل.",
"Backend, frontend, mobile and UI/UX under one roof": "الواجهة الخلفية والأمامية والجوال وتصميم التجربة تحت سقف واحد",
"A shared project board and regular demos": "لوحة مشروع مشتركة وعروض دورية",
"Bad news travels first, with a plan attached": "الأخبار السيئة تصل أولاً، ومعها خطة",
"See how a project runs": "تعرّف على سير المشروع",
"Shared project board": "لوحة المشروع المشتركة",
"To do": "للتنفيذ", "Reporting screen": "شاشة التقارير", "Email templates": "قوالب البريد",
"In progress": "قيد التنفيذ", "Login and roles": "تسجيل الدخول والصلاحيات", "Order sync": "مزامنة الطلبات",
"In review": "قيد المراجعة", "Mobile checkout": "الدفع عبر الجوال",
"Done": "منجز", "Project setup": "تهيئة المشروع", "Design system": "نظام التصميم",
"Illustration of the shared board our clients see. Not client data.": "رسم توضيحي للوحة المشتركة التي يراها عملاؤنا. وليس بيانات عميل.",
# feature 3
"Quality is part of every release.": "الجودة جزء من كل إصدار.",
"Testing is not a final step we hope to have time for. It runs through the build, so what reaches you has been checked.":
"الاختبار ليس خطوة أخيرة نأمل أن يتسع لها الوقت. إنه يرافق البناء كله، فما يصلك يكون قد جرى فحصه.",
"Testing before every release": "اختبار قبل كل إصدار", "Work reviewed before it ships": "مراجعة العمل قبل تسليمه",
"Issues reported plainly, with a fix date": "يُبلَّغ عن المشكلات بوضوح، مع تحديد موعد لإصلاحها",
"Read our principles": "اقرأ مبادئنا",
"Release checklist": "قائمة فحص الإصدار", "release checklist": "قائمة فحص الإصدار",
"tests passed": "نجحت الاختبارات", "regression checks passed": "نجحت اختبارات الانحدار",
"work reviewed": "تمت مراجعة العمل", "known issues listed for you": "المشكلات المعروفة مدرجة لك",
"your sign-off": "موافقتك",
"Illustration of a typical release checklist.": "رسم توضيحي لقائمة فحص إصدار معتادة.",
# feature 4
"Call center operations that keep customers.": "عمليات مركز اتصال تحافظ على عملائك.",
"Inbound call center and helpdesk support, from first-line answers to technical escalation, run with clear expectations and regular reporting.":
"دعم مراكز الاتصال الواردة ومكاتب المساعدة، من الإجابات الأولى حتى التصعيد التقني، بتوقعات واضحة وتقارير دورية.",
"First-line support with a clear path to specialists": "دعم من الخط الأول مع مسار واضح إلى المختصين",
"Expectations agreed up front and reported on": "توقعات يُتفق عليها مسبقاً ويُرفع تقرير عنها",
"Flexible working hours to suit your time zone": "ساعات عمل مرنة تناسب منطقتك الزمنية",
"Talk to us about support": "تحدّث إلينا عن الدعم",
"Support queue": "قائمة طلبات الدعم", "Request": "الطلب", "Level": "المستوى", "Status": "الحالة",
"Billing question": "استفسار عن الفاتورة", "First line": "الخط الأول",
"Resolved": "تم الحل", "App login issue": "مشكلة تسجيل الدخول إلى التطبيق", "Second line": "الخط الثاني",
"Data sync error": "خطأ في مزامنة البيانات", "Technical": "تقني", "Escalated": "تم التصعيد",
"Illustration of a support queue. Not client data.": "رسم توضيحي لقائمة طلبات دعم. وليس بيانات عميل.",
# values
"Five principles shape every project. Each one is a commitment you can hold us to.": "خمسة مبادئ تشكّل كل مشروع. وكل مبدأ منها التزام يحق لك أن تحاسبنا عليه.",
"Honesty": "الصدق",
"We say “not yet” or “no” before we say “yes” and miss. Every estimate comes with the assumptions behind it.":
"نقول «ليس بعد» أو «لا» قبل أن نقول «نعم» ثم نخفق. وكل تقدير يأتي مع الافتراضات التي بُني عليها.",
"Transparency": "الشفافية",
"You see what we see: a shared project board, regular updates and time reports for hourly work. Bad news travels first.":
"ترى ما نراه: لوحة مشروع مشتركة وتحديثات منتظمة وتقارير وقت للعمل بالساعة. والأخبار السيئة تصل أولاً.",
"Ownership": "المسؤولية",
"A named person is accountable for each project from kickoff to delivery. We fix what we break, and we do not hand the problem back to you.":
"شخص محدد بالاسم مسؤول عن كل مشروع من الانطلاق حتى التسليم. نصلح ما نُفسده، ولا نعيد المشكلة إليك.",
"Innovation": "الابتكار",
"We try new tools and methods, then keep only what makes your product better, faster to ship or easier to run.":
"نجرّب أدوات وأساليب جديدة، ثم نُبقي فقط ما يجعل منتجك أفضل أو أسرع في الإطلاق أو أسهل في التشغيل.",
"Quality": "الجودة",
"Above everything else. We would rather deliver a little later than deliver something we would not use ourselves.":
"فوق كل اعتبار. نفضّل أن نسلّم متأخرين قليلاً على أن نسلّم ما لا نستخدمه نحن أنفسنا.",
# process
"How a project runs": "كيف يسير المشروع",
"The same five steps every time, so you always know where things stand and what comes next.":
"الخطوات الخمس نفسها في كل مرة، لتعرف دائماً أين وصل العمل وما الذي يليه.",
"Discover": "الاستكشاف", "We learn your goals, users and constraints before proposing anything.": "نتعرّف على أهدافك ومستخدميك وقيودك قبل أن نقترح أي شيء.",
"Scope": "تحديد النطاق", "A written scope, plan and estimate, with assumptions listed.": "نطاق وخطة وتقدير مكتوب، مع سرد الافتراضات.",
"Build": "البناء", "Short cycles with visible progress and regular demos.": "دورات قصيرة مع تقدّم ظاهر وعروض دورية.",
"Verify and ship": "التحقق والتسليم", "Testing, fixes and a controlled release.": "اختبار وإصلاحات وإصدار منضبط.",
"Support": "الدعم", "We stay available after launch to keep things running.": "نبقى متاحين بعد الإطلاق لضمان استمرار التشغيل.",
# engagement
"Three ways to work with us": "ثلاث طرق للعمل معنا",
"Choose the model that fits how certain your scope is. The terms are simple and written down before we start.":
"اختر النموذج الذي يناسب مدى وضوح نطاق عملك. الشروط بسيطة ومكتوبة قبل أن نبدأ.",
"Hourly": "بالساعة",
"For work that changes as you learn. You pay for the hours worked, with time reports to match.": "للأعمال التي تتغيّر مع تقدّم فهمك. تدفع مقابل الساعات المنجزة، مع تقارير وقت مطابقة.",
"Time reports included": "تقارير الوقت مشمولة",
"Dedicated team members": "أعضاء فريق مخصصون",
"Engineers, designers, support agents or a project manager working as an extension of your team, for a committed monthly block of hours.":
"مهندسون ومصمّمون ووكلاء دعم أو مدير مشروع يعملون كامتداد لفريقك، بعدد ساعات شهري ملتزم به.",
"A committed monthly block of hours": "عدد ساعات شهري ملتزم به",
"Fixed price by milestone": "سعر ثابت حسب المراحل",
"For well-defined projects. The price is estimated from our hourly rates and tied to clear milestones.": "للمشاريع محددة المعالم. يُقدَّر السعر انطلاقاً من أسعارنا بالساعة ويُربط بمراحل واضحة.",
"Charged by milestone": "تُحاسَب عند كل مرحلة",
'Extra people for your team, when you need them.': 'أشخاص إضافيون لفريقك، متى احتجت إليهم.',
'Add engineers, designers, testers, support agents or a project manager to your own team. They work in your tools and to your priorities, so you direct the work and we make sure the right people are in place.': 'أضف مهندسين ومصمّمين ومختبِرين ووكلاء دعم أو مدير مشروع إلى فريقك. يعملون على أدواتك وبحسب أولوياتك، فأنت توجّه العمل ونحن نتأكد من وجود الأشخاص المناسبين.',
'Skilled people who join your standups, boards and reviews': 'أشخاص أكفاء ينضمّون إلى اجتماعاتك اليومية ولوحاتك ومراجعاتك',
'Start with one or two people, then add or reduce as your needs change': 'ابدأ بشخص أو شخصين، ثم زد العدد أو قلّله مع تغيّر احتياجاتك',
'A committed monthly block of hours, with time reports included': 'عدد ساعات شهري ملتزَم به، مع تقارير الوقت',
'Talk to us about extending your team': 'تحدّث إلينا عن توسيع فريقك',
'Your extended team': 'فريقك الموسّع',
'Role': 'الدور',
'Works with': 'يعمل مع',
'Backend engineer': 'مهندس الواجهة الخلفية',
'Your sprint team': 'فريق السبرنت لديك',
'QA engineer': 'مهندس اختبار الجودة',
'Your release process': 'عملية الإصدار لديك',
'Support agent': 'وكيل دعم',
'Your helpdesk': 'مكتب المساعدة لديك',
'Active': 'نشط',
'Starting': 'يبدأ قريباً', 'UI/UX designer': 'مصمّم واجهات وتجربة مستخدم', 'Your product team': 'فريق منتجك',
'Illustration of how added people join a team. Not client data.': 'رسم توضيحي لكيفية انضمام أشخاص إضافيين إلى فريق. وليس بيانات عميل.',
'Digital marketing': 'التسويق الرقمي',
'Marketing that reaches the right people.': 'تسويق يصل إلى الأشخاص المناسبين.',
'Digital marketing for businesses that want more of the right customers. Search, social media, email and paid campaigns, planned around your goals and reported in plain language.': 'تسويق رقمي للشركات التي تريد المزيد من العملاء المناسبين. حملات البحث ووسائل التواصل الاجتماعي والبريد الإلكتروني والإعلانات المدفوعة، تُخطَّط وفق أهدافك وتُعرض نتائجها بلغة واضحة.',
'A plan built around your audience and goals, agreed before we start': 'خطة مبنية على جمهورك وأهدافك، نتفق عليها قبل أن نبدأ',
'Search, social media, email and paid campaigns run by one lead': 'حملات البحث ووسائل التواصل والبريد الإلكتروني والإعلانات المدفوعة يديرها قائد واحد',
'Plain monthly reports on what worked and what we will change': 'تقارير شهرية واضحة عمّا نجح وما سنغيّره',
'Talk to us about marketing': 'تحدّث إلينا عن التسويق',
'Your campaign plan': 'خطة حملتك',
'Channel': 'القناة',
'Focus': 'التركيز',
'Search': 'البحث',
'Social media': 'وسائل التواصل الاجتماعي',
'Paid ads': 'الإعلانات المدفوعة',
'Being found by people looking for you': 'أن يجدك من يبحثون عنك',
'SEO': 'تحسين محركات البحث', 'Keyword research': 'بحث الكلمات المفتاحية', 'Content': 'المحتوى',
'Finding the words your customers search for': 'معرفة الكلمات التي يبحث بها عملاؤك',
'Pages that answer what people ask': 'صفحات تجيب عمّا يسأل عنه الناس',
'Regular posts and replies': 'منشورات وردود منتظمة',
'Updates to your customers': 'تحديثات لعملائك',
'Reaching new audiences': 'الوصول إلى جماهير جديدة',
'Illustration of a campaign plan. Not client data.': 'رسم توضيحي لخطة حملة. وليس بيانات عميل.',
'Muhammad Kamran': 'محمد كامران',
'Digital Marketing &amp; Growth Strategist': 'استراتيجي التسويق الرقمي والنمو',
'Leads our digital marketing across healthcare, SaaS, e-commerce and travel. Specialises in performance marketing, SEO and paid advertising, with data-driven strategies that bring in qualified leads.': 'يقود التسويق الرقمي لدينا في قطاعات الرعاية الصحية والبرمجيات كخدمة والتجارة الإلكترونية والسفر. يتخصص في التسويق القائم على الأداء وتحسين محركات البحث والإعلانات المدفوعة، باستراتيجيات قائمة على البيانات تجلب عملاء محتملين مؤهلين.',
"Rates and payment terms are written into every proposal. If something in a quote does not make sense to you, ask and we will explain it.":
"الأسعار وشروط الدفع مكتوبة في كل عرض. وإن بدا لك شيء في العرض غير مفهوم، اسألنا وسنشرحه.",
# work
"Recent work": "أعمال حديثة",
"A look at what we are doing for a client, a Danish logistics software company.": "نظرة على ما ننجزه لعميل، وهو شركة دنماركية لبرمجيات الخدمات اللوجستية.",
"Platform, in progress": "منصة، قيد التنفيذ",
"A fleet and delivery platform rebuilt around tasklists, across backend, web, iOS and Android": "منصة أساطيل وتوصيل أُعيد بناؤها حول قوائم المهام، عبر الواجهة الخلفية والويب وiOS وأندرويد",
"Security and compliance": "الأمن والامتثال",
"Two-factor authentication and preparation for EU cybersecurity regulation": "المصادقة الثنائية والاستعداد للوائح الأمن السيبراني في الاتحاد الأوروبي",
"Data and analytics": "البيانات والتحليلات",
"A business intelligence dashboard that turns operations data into decisions": "لوحة ذكاء أعمال تحوّل بيانات التشغيل إلى قرارات",
# contact
"Tell us what you are building.": "أخبرنا بما تبنيه.",
"Send a short note about your project, even if it is still rough. We will reply with honest questions and, where it makes sense, a clear next step.":
"أرسل نبذة قصيرة عن مشروعك حتى لو كان تصوره غير مكتمل. سنردّ بأسئلة صادقة، وبخطوة تالية واضحة حيثما كان ذلك مناسباً.",
"Email": "البريد الإلكتروني", "WhatsApp": "واتساب", "Based in": "مقرّنا", "Based in Lahore, Pakistan": "مقرّنا: لاهور، باكستان",
"Short, practical tips from our team, shared on LinkedIn. One idea at a time, in plain language.": "نصائح قصيرة وعملية من فريقنا، تُنشر على لينكدإن. فكرة واحدة في كل مرة، بلغة بسيطة.",
"Sharing what we know matters as much as using it.": "مشاركة ما نعرفه لا تقل أهمية عن استخدامه.",
"Golden Jellies are our way of sharing practical tips and advice based on our experience.": "Golden Jellies هي طريقتنا في مشاركة نصائح وإرشادات عملية مستمدة من خبرتنا.",
"LinkedIn shows this post. It loads when you choose to show it.": "تعرض لينكدإن هذا المنشور، ويُحمَّل عندما تختار عرضه.",
"Show post from LinkedIn": "عرض المنشور من لينكدإن", "Show all LinkedIn posts": "عرض كل منشورات لينكدإن",
"Open on LinkedIn": "افتح على لينكدإن",
"Search the tips": "ابحث في النصائح",
"No tips match your search. Try another word.": "لا توجد نصائح مطابقة لبحثك. جرّب كلمة أخرى.",
"New tips appear on LinkedIn first.": "تظهر النصائح الجديدة على لينكدإن أولاً.",
"Follow our company page to see each Golden Jellies tip when it is published.": "تابع صفحة شركتنا لترى كل نصيحة من Golden Jellies فور نشرها.",
"Follow AiTxSol on LinkedIn": "تابع AiTxSol على لينكدإن",
"Our Golden Jellies tips for building better software are posted there first.": "تُنشر نصائح Golden Jellies لبناء برمجيات أفضل هناك أولاً.",
"Follow on LinkedIn": "تابعنا على لينكدإن",
"Read the Golden Jellies": "اقرأ Golden Jellies", "LinkedIn company page": "صفحة الشركة على لينكدإن", "Lahore, Pakistan": "لاهور، باكستان",
"Your name": "اسمك", "Email address": "عنوان بريدك الإلكتروني", "Company": "الشركة", "(optional)": "(اختياري)",
"What are you building?": "ما الذي تبنيه؟", "Leave this empty": "اترك هذا الحقل فارغاً", "Send message": "إرسال الرسالة",
"Why a jellyfish?": "لماذا قنديل البحر؟",
"You can see straight through one, which is how we try to work: honest estimates and visible progress. Jellyfish live in oceans around the world, from the surface to the deep sea.":
"يمكنك أن ترى من خلال قنديل البحر مباشرةً، وهذا ما نسعى إليه في عملنا: تقديرات صادقة وتقدّم مرئي. تعيش قناديل البحر في محيطات العالم، من السطح إلى أعماق البحر.",
"We take that adaptability as our model: we flow with the ebb and flow of a project’s life, stay buoyant when risk appears, and embrace change when it comes. Different projects, different depths, one team.":
"نتخذ من قدرتها على التكيّف نموذجاً لنا: ننساب مع مدّ المشروع وجزره، ونبقى طافين ومتفائلين حين تظهر المخاطر، ونرحّب بالتغيير حين يأتي. مشاريع مختلفة، وأعماق مختلفة، وفريق واحد.",
"Send a message": "أرسل رسالة", "Request a meeting": "اطلب اجتماعاً", "Request meeting": "إرسال طلب الاجتماع",
"Preferred date": "التاريخ المفضّل", "What would you like to discuss?": "ما الذي تودّ مناقشته؟",
"We will reply by email to confirm a time that suits you.": "سنردّ عليك عبر البريد الإلكتروني لتأكيد موعد مناسب لك.",
"Prefer to talk? Request a meeting": "تفضّل الحديث معنا؟ اطلب اجتماعاً",
# footer
"AI and automation": "الذكاء الاصطناعي والأتمتة", "Web and mobile apps": "تطبيقات الويب والجوال",
"Company": "الشركة", "Contact": "اتصل بنا",
"© 2026 AiTxSol. All rights reserved.": "© 2026 AiTxSol. جميع الحقوق محفوظة.",
"Privacy policy": "سياسة الخصوصية", "Terms and conditions": "الشروط والأحكام", "Cookie policy": "سياسة ملفات تعريف الارتباط",
"WhatsApp +92 345 4196569": "واتساب <bdi dir=\"ltr\">+92 345 4196569</bdi>",
"+92 345 4196569": "<bdi dir=\"ltr\">+92 345 4196569</bdi>",
"hello@aitxsol.com": "<bdi dir=\"ltr\">hello@aitxsol.com</bdi>",
# team page
"We are a family, working for something bigger.": "نحن عائلة، نعمل من أجل شيء أكبر.",
"Nobody at AiTxSol is a headcount. We look after each other, tell each other the truth, and each of us owns a piece of the result. Our clients become part of the family too.":
"لا أحد في AiTxSol مجرد رقم في كشف الموظفين. نعتني ببعضنا، ونصدق بعضنا القول، ويملك كلٌّ منا جزءاً من النتيجة. وعملاؤنا يصبحون جزءاً من العائلة أيضاً.",
"Muneeb Zubair": "منيب زبير", "Founder": "المؤسس",
"Vast experience across operations, product, delivery and support": "خبرة واسعة في العمليات والمنتجات والتسليم والدعم",
"It starts with one person who cares how it ends.": "كل شيء يبدأ بشخص يهمّه كيف ينتهي العمل.",
"AiTxSol was founded by Muneeb Zubair, a technology leader who has spent his career in operations, product management, project delivery, business analysis and technical support leadership. He has led large teams and worked with organisations across Pakistan, Europe and North America, comfortably in English, Urdu and Arabic.":
"أسّس AiTxSol منيب زبير، قائد تقني أمضى مسيرته في العمليات وإدارة المنتجات وتسليم المشاريع وتحليل الأعمال وقيادة الدعم الفني. قاد فرقاً كبيرة وعمل مع مؤسسات في باكستان وأوروبا وأمريكا الشمالية، وهو يتحدث الإنجليزية والأردية والعربية بطلاقة.",
"That experience taught him what separates work that lasts from work that only ships: clear ownership, honest communication and people who care about the outcome. AiTxSol is built around exactly that.":
"علّمته تلك الخبرة ما يميّز العمل الذي يدوم عن العمل الذي يُسلَّم فحسب: مسؤولية واضحة، وتواصل صادق، وأشخاص يهمّهم الناتج. وAiTxSol مبنية على هذا بالضبط.",
"A note from Muneeb": "كلمة من منيب",
"Nobody here is a resource. We are a family: we protect each other, we say what is true even when it is uncomfortable, and we each own our part. When you work with us, you become part of that family. Your goals are ours, your problems are ours to solve, and your success is part of our own.":
"لا أحد هنا مجرد «مورد». نحن عائلة: يحمي بعضنا بعضاً، ونقول الحقيقة حتى حين تكون محرجة، ويتحمّل كلٌّ منا مسؤولية نصيبه. وحين تعمل معنا تصبح جزءاً من هذه العائلة. أهدافك أهدافنا، ومشكلاتك علينا أن نحلّها، ونجاحك جزء من نجاحنا.",
"The go-to people in our family": "من نلجأ إليهم في عائلتنا",
"Every family has the people you turn to when something needs to be built, fixed or decided. These are ours. When you join us, you meet them from the start: every project begins with an introduction to the people who will do the work.":
"في كل عائلة أشخاص تلجأ إليهم حين يلزم بناء شيء أو إصلاحه أو اتخاذ قرار بشأنه. هؤلاء هم أشخاصنا. وحين تنضم إلينا تلتقي بهم من البداية: كل مشروع يبدأ بتعريفك على من سيتولون العمل.",
"Khalid Zubair": "خالد زبير", "Chief Technology Officer": "الرئيس التنفيذي للتقنية",
"Muhammad Moazzam": "محمد معظّم", "Software Architect": "مهندس معماري للبرمجيات",
"Mahrooz Khan": "محروز خان", "Principal iOS and Backend Developer": "مطوّر أول لتطبيقات iOS والواجهة الخلفية",
"Usama Chaudary": "أسامة تشودري", "Principal Android Developer": "مطوّر أول لتطبيقات أندرويد",
"Ahsan Saleem": "أحسن سليم", "DevOps Manager": "مدير DevOps",
"Gehna Eman": "غهنا إيمان", "Hassam Mubeen": "حسام مبين", "UI/UX Lead": "قائد تصميم الواجهات وتجربة المستخدم", "Ten years in design, the last seven in UI/UX. Turns requirements into clear, usable screens that people understand at first glance.": "عشر سنوات في التصميم، السبع الأخيرة منها في تصميم الواجهات وتجربة المستخدم. يحوّل المتطلبات إلى شاشات واضحة وسهلة الاستخدام تُفهم من النظرة الأولى.", "Operations and HR Head": "رئيسة العمليات والموارد البشرية",
'Over twenty years building and leading engineering teams, from founding-CTO to systems architect on high-volume platforms. Now focused on LLM and AI engineering.': 'أكثر من عشرين عاماً في بناء فرق الهندسة وقيادتها، من مؤسس ورئيس تنفيذي للتقنية إلى مهندس أنظمة لمنصات عالية الحمل. ويركّز اليوم على هندسة النماذج اللغوية الكبيرة والذكاء الاصطناعي.',
'Ten years of .NET, Angular and cloud-native microservices. Has led an enterprise platform re-architecture to event-driven services on Kubernetes, and now builds AI document and developer tools.': 'عشر سنوات مع .NET وAngular والخدمات المصغّرة السحابية. قاد إعادة بناء منصة مؤسسية لتعمل بخدمات قائمة على الأحداث فوق Kubernetes، ويبني اليوم أدوات ذكاء اصطناعي للمستندات والمطوّرين.',
'Senior mobile engineer with seven years of native iOS work in Swift and Objective-C, plus Node.js backends to match.': 'مهندس برمجيات أول بسبع سنوات من العمل على تطبيقات iOS الأصلية بلغتي Swift وObjective-C، إضافة إلى خوادم Node.js.',
'Seven years across native Android (Kotlin and Java) and Flutter. Has shipped logistics driver apps and a high-traffic marketplace app.': 'سبع سنوات بين تطبيقات أندرويد الأصلية بلغتي Kotlin وJava وإطار Flutter. أطلق تطبيقات لسائقي الخدمات اللوجستية وتطبيق سوق إلكترونية عالي الحركة.',
'Fourteen years running infrastructure on AWS, Azure, Linux and Windows. Covers security, backup and disaster recovery, and keeping cloud costs under control.': 'أربع عشرة سنة في إدارة البنية التحتية على AWS وAzure وخوادم Linux وWindows. تشمل خبرته الأمن والنسخ الاحتياطي والتعافي من الكوارث وضبط تكاليف السحابة.',
'Fifteen years of HR and operations in technology companies: recruitment, HR policy and people operations for teams of 120 and more.': 'خمس عشرة سنة في الموارد البشرية والعمليات في شركات التقنية: التوظيف وسياسات الموارد البشرية وشؤون الموظفين لفرق تضم 120 شخصاً وأكثر.',
'LinkedIn profile': 'الملف الشخصي على لينكدإن',
"Alongside them are our frontend and UI/UX design specialists.": "ومعهم مختصّونا في الواجهات الأمامية وتصميم الواجهات وتجربة المستخدم.",
"What we are working for": "ما نعمل من أجله",
"One objective sits above every project and every deadline.": "هدف واحد يعلو على كل مشروع وكل موعد تسليم.",
"Work you can trust": "عمل تثق به",
"Technology and support that does what we said it would, built to a high standard and explained honestly.": "تقنية ودعم يفعلان ما وعدنا به، مبنيّان بمعيار عالٍ ومشروحان بصدق.",
"Clients are family": "العملاء عائلة",
"You become part of the family. We give straight advice, even when it means a smaller project or saying no.": "تصبح جزءاً من العائلة. نقدّم نصيحة صريحة حتى لو كان ثمنها مشروعاً أصغر أو قول «لا».",
"Winning together": "ننتصر معاً",
"Credit and responsibility are shared. We grow as a team, not as individuals.": "الفضل والمسؤولية مشتركان. ننمو كفريق لا كأفراد.",
}

JT = 'Golden Jellies: نصائح قصيرة من AiTxSol'
META = {  # exact meta content replacements (per page)
"AiTxSol is a software, AI and customer support company. Honest estimates, visible progress, clear ownership and work built to a high standard.":
"AiTxSol شركة برمجيات وذكاء اصطناعي ودعم عملاء. تقديرات صادقة، وتقدّم ظاهر، ومسؤولية واضحة، وعمل مبني بمعيار عالٍ.",
"Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.":
"برمجيات وذكاء اصطناعي ودعم عملاء بتقديرات صادقة وتقدّم ظاهر ومسؤولية واضحة.",
"AiTxSol: Where AI, IT and Technology become solutions": "AiTxSol: حيث يصبح الذكاء الاصطناعي وتقنية المعلومات حلولاً",
"Meet the people behind AiTxSol: our founder Muneeb Zubair and the architects, developers, DevOps, support and HR leads who work as one family.":
"تعرّف على الأشخاص خلف AiTxSol: مؤسسنا منيب زبير والمعماريون والمطوّرون ومسؤولو DevOps والدعم والموارد البشرية الذين يعملون كعائلة واحدة.",
"Meet the founder and the go-to people in the AiTxSol family.": "تعرّف على المؤسس وأبرز الأشخاص في عائلة AiTxSol.",
"Golden Jellies: short, practical tips on software, AI and support from the AiTxSol team, shared on LinkedIn.": "Golden Jellies: نصائح قصيرة وعملية عن البرمجيات والذكاء الاصطناعي والدعم من فريق AiTxSol، تُنشر على لينكدإن.",
"Short, practical tips from the AiTxSol team, shared on LinkedIn.": "نصائح قصيرة وعملية من فريق AiTxSol، تُنشر على لينكدإن.",
}
ATTR = {
'placeholder="Search by topic, for example launch"': 'placeholder="ابحث بالموضوع، مثل: إطلاق"',
'data-keywords="launch core mvp start small grow first release product"': 'data-keywords="launch core mvp start small grow first release product إطلاق أساس نواة ابدأ صغيرا نمو منتج أول"',
'aria-label="Email hello@aitxsol.com"': 'aria-label="راسلونا عبر البريد hello@aitxsol.com"',
'title="Email hello@aitxsol.com"': 'title="راسلونا عبر البريد hello@aitxsol.com"',
'aria-label="Message us on WhatsApp (opens in a new tab)"': 'aria-label="راسلونا على واتساب (يفتح في تبويب جديد)"',
'title="Message us on WhatsApp"': 'title="راسلونا على واتساب"',
'aria-label="AiTxSol on LinkedIn (opens in a new tab)"': 'aria-label="AiTxSol على لينكدإن (يفتح في تبويب جديد)"',
'title="AiTxSol on LinkedIn"': 'title="AiTxSol على لينكدإن"',
'aria-label="Khalid Zubair on LinkedIn (opens in a new tab)"': 'aria-label="خالد زبير على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Muhammad Moazzam on LinkedIn (opens in a new tab)"': 'aria-label="محمد معظّم على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Mahrooz Khan on LinkedIn (opens in a new tab)"': 'aria-label="محروز خان على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Usama Chaudary on LinkedIn (opens in a new tab)"': 'aria-label="أسامة تشودري على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Ahsan Saleem on LinkedIn (opens in a new tab)"': 'aria-label="أحسن سليم على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Gehna Eman on LinkedIn (opens in a new tab)"': 'aria-label="غهنا إيمان على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="AiTxSol home"': 'aria-label="AiTxSol – الرئيسية"',
'aria-label="Main"': 'aria-label="القائمة الرئيسية"',
'aria-label="Quick contact"': 'aria-label="تواصل سريع"',
'aria-label="The AiTxSol mark: a globe whose right half dissolves into circuit traces"': 'aria-label="شعار AiTxSol: كرة أرضية يتحوّل نصفها الأيمن إلى مسارات دوائر إلكترونية"',
'alt="Muneeb Zubair, founder of AiTxSol"': 'alt="منيب زبير، مؤسس AiTxSol"',
'aria-label="How would you like to reach us?"': 'aria-label="كيف تفضّل التواصل معنا؟"',
'alt="Portrait of Khalid Zubair"': 'alt="صورة شخصية لخالد زبير"',
'alt="Portrait of Muhammad Moazzam"': 'alt="صورة شخصية لمحمد معظّم"',
'alt="Portrait of Mahrooz Khan"': 'alt="صورة شخصية لمحروز خان"',
'alt="Portrait of Usama Chaudary"': 'alt="صورة شخصية لأسامة تشودري"',
'alt="Portrait of Ahsan Saleem"': 'alt="صورة شخصية لأحسن سليم"',
'alt="Portrait of Gehna Eman"': 'alt="صورة شخصية لغهنا إيمان"',
'alt="Portrait of Muhammad Kamran"': 'alt="صورة شخصية لمحمد كامران"',
'aria-label="Muneeb Zubair on LinkedIn (opens in a new tab)"': 'aria-label="منيب زبير على لينكدإن (يفتح في تبويب جديد)"',
'aria-label="Muhammad Kamran on LinkedIn (opens in a new tab)"': 'aria-label="محمد كامران على لينكدإن (يفتح في تبويب جديد)"',
'alt="Portrait of Hassam Mubeen"': 'alt="صورة شخصية لحسام مبين"',
'aria-label="Hassam Mubeen on LinkedIn (opens in a new tab)"': 'aria-label="حسام مبين على لينكدإن (يفتح في تبويب جديد)"',
}
JS = {  # strings inside inline scripts (exact, quote-delimited)
"'Please fill in your name, a valid email address and a short message.'": "'يرجى كتابة اسمك وعنوان بريد إلكتروني صحيح ورسالة قصيرة.'",
"'Thanks, your message is on its way.'": "'شكراً لك، رسالتك في طريقها إلينا.'",
"'Sending...'": "'جارٍ الإرسال...'",
"'Please fill in your name, a valid email address and a short note.'": "'يرجى كتابة اسمك وعنوان بريد إلكتروني صحيح وملاحظة قصيرة.'",
"'Please choose a date within the next 90 days.'": "'يرجى اختيار تاريخ ضمن الأيام التسعين القادمة.'",
"'Thanks. We have your meeting request and will confirm a time by email.'": "'شكراً لك. وصلنا طلب الاجتماع وسنؤكد لك الموعد عبر البريد الإلكتروني.'",
"'We could not send your request. Please email hello@aitxsol.com instead.'": "'تعذّر إرسال طلبك. يرجى مراسلتنا على hello@aitxsol.com.'",
"'Thanks. We have your message and will reply by email.'": "'شكراً لك. وصلتنا رسالتك وسنردّ عليك عبر البريد الإلكتروني.'",
"'We could not send your message. Please email hello@aitxsol.com instead.'": "'تعذّر إرسال رسالتك. يرجى مراسلتنا على hello@aitxsol.com.'",
"['Reporting screen',1,'on'],['Mobile checkout',3,'done'],['Order sync',2,'on'],['Reporting screen',2,'on'],['Email templates',1,'on']":
"['شاشة التقارير',1,'on'],['الدفع عبر الجوال',3,'done'],['مزامنة الطلبات',2,'on'],['شاشة التقارير',2,'on'],['قوالب البريد',1,'on']",
"var S={g:['g','Resolved'],b:['b','In progress'],a:['a','Escalated']};": "var S={g:['g','تم الحل'],b:['b','قيد التنفيذ'],a:['a','تم التصعيد']};",
"var R={s:['b','Starting'],a:['g','Active']};": "var R={s:['b','يبدأ قريباً'],a:['g','نشط']};",
}
CSS = r'''
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:400;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-400.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:500;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-500.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:600;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-600.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:700;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-700.woff2) format("woff2")}
/* Arabic / right-to-left */
:root{--display:"Bricolage Grotesque","IBM Plex Sans Arabic",system-ui,sans-serif;--body:"Hanken Grotesk","IBM Plex Sans Arabic",system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif}
html[dir=rtl] body{line-height:1.8}
html[dir=rtl] h1,html[dir=rtl] h2,html[dir=rtl] h3,html[dir=rtl] .wordmark{letter-spacing:0;line-height:1.35;font-family:"IBM Plex Sans Arabic","Bricolage Grotesque",system-ui,sans-serif}
html[dir=rtl] .wordmark{direction:ltr;font-family:"Bricolage Grotesque",system-ui,sans-serif}
html[dir=rtl] .btn,html[dir=rtl] input,html[dir=rtl] textarea,html[dir=rtl] button{font-family:"IBM Plex Sans Arabic","Hanken Grotesk",system-ui,sans-serif}
html[dir=rtl] .strip .track{direction:ltr}
html[dir=rtl] .panel .bar em{margin-left:0;margin-right:auto}
html[dir=rtl] .msg.u{justify-self:start;border-bottom-right-radius:14px;border-bottom-left-radius:4px}
html[dir=rtl] .msg.a{justify-self:end;border-bottom-left-radius:14px;border-bottom-right-radius:4px}
html[dir=rtl] .chat .typing{left:auto;right:22px;border-bottom-left-radius:14px;border-bottom-right-radius:4px}
html[dir=rtl] .card-m.on,html[dir=rtl] .card-m.done{border-left:1px solid var(--line)}
html[dir=rtl] .card-m.on{border-right:4px solid var(--amber)}
html[dir=rtl] .card-m.done{border-right:4px solid var(--navy)}
html[dir=rtl] table.q th{text-align:right;padding:0 0 10px 8px}
html[dir=rtl] table.q td{padding:11px 0 11px 8px}
html[dir=rtl] .code{direction:rtl;text-align:right;font-family:"IBM Plex Sans Arabic",ui-monospace,monospace}
html[dir=rtl] .step{padding:0 0 0 22px}
html[dir=rtl] .step::after{left:0;right:40px}
html[dir=rtl] .steps .step::after{background-position:right}
html[dir=rtl] .model{border-right:0;border-left:1px solid #454A52}
html[dir=rtl] .model:last-child{border-left:0}
html[dir=rtl] .aims div{border-right:0;border-left:1px solid var(--line)}
html[dir=rtl] .aims div:last-child{border-left:0}
html[dir=rtl] .note-box{border-left:0;border-right:5px solid var(--amber);border-radius:12px 0 0 12px}
html[dir=rtl] .contact-grid,html[dir=rtl] .closing,html[dir=rtl] .cf-status{text-align:right}
html[dir=rtl] .cf-count{justify-self:start}
html[dir=rtl] .cform .cf-note,html[dir=rtl] .book-link{text-align:right}
html[dir=rtl] .cform input[type=date]{text-align:right}
html[dir=rtl] .hp{left:auto;right:-9999px}
html[dir=rtl] .case .thumb{transform:scaleX(-1)}
.lang{font-family:"IBM Plex Sans Arabic","Hanken Grotesk",system-ui,sans-serif}
html[dir=rtl] .lang{font-family:"Hanken Grotesk",system-ui,sans-serif}
nav.main a.lang{border:1px solid #50565F;border-radius:999px;padding:4px 12px;font-size:.88rem;color:#D3D6DB}
nav.main a.lang:hover{border-color:var(--amber);color:var(--white)}
@media (max-width:760px){nav.main a.lang{display:inline-block!important}
 html[dir=rtl] .step{padding:0}}
@media (max-width:760px){header.site .wordmark{white-space:nowrap;font-size:1.2rem}header.site .wrap{gap:10px}nav.main{gap:8px}nav.main .btn{padding:7px 14px;white-space:nowrap;font-size:.88rem}nav.main a.lang{padding:3px 10px;white-space:nowrap}}
'''
SW_EN = '<a class="lang" href="%s" hreflang="ar" lang="ar">العربية</a>\n      '
SW_AR = '<a class="lang" href="%s" hreflang="en" lang="en">English</a>\n      '

import services as _SV
for _k,_v in _SV.AR_TEXT.items(): TEXT.setdefault(_k,_v)
for _k,_v in _SV.AR_META.items(): META.setdefault(_k,_v)
JS["var old={'#team':'/team/','#staff-augmentation':'/services/staff-augmentation/','#digital-marketing':'/services/digital-marketing/'};"]="var old={'#team':'/ar/team/','#staff-augmentation':'/ar/services/staff-augmentation/','#digital-marketing':'/ar/services/digital-marketing/'};"
ATTR['<span>I agree that Google reCAPTCHA runs when I send this form, to stop spam. It sets cookies and sends technical data to Google. See the <a href="/privacy/">privacy policy</a> and <a href="/cookies/">cookie policy</a>.</span>']='<span>أوافق على تشغيل Google reCAPTCHA عند إرسال هذا النموذج لمنع الرسائل المزعجة. فهو يضبط ملفات تعريف ارتباط ويرسل بيانات تقنية إلى Google. راجع <a href="/privacy/">سياسة الخصوصية</a> و<a href="/cookies/">سياسة ملفات تعريف الارتباط</a>.</span>'
ATTR['<p>These posts are shown by LinkedIn. LinkedIn may set cookies and collect technical data when a post loads. Nothing loads until you choose to. See the <a href="/cookies/">cookie policy</a>.</p>']='<p>تعرض لينكدإن هذه المنشورات، وقد تضبط ملفات تعريف ارتباط وتجمع بيانات تقنية عند تحميل المنشور. لا يُحمَّل شيء حتى تختار ذلك. راجع <a href="/cookies/">سياسة ملفات تعريف الارتباط</a>.</p>'
JS["'Please tick the box to allow Google reCAPTCHA, or email us at hello@aitxsol.com instead.'"]="'يرجى وضع علامة على الخانة للسماح بـGoogle reCAPTCHA، أو راسلنا على hello@aitxsol.com.'"

PATHS = {'home': ('/', '/ar/'), 'team': ('/team/', '/ar/team/'), 'jellies': ('/golden-jellies/', '/ar/golden-jellies/'),
         'privacy': ('/privacy/', '/ar/privacy/'), 'terms': ('/terms/', '/ar/terms/'), 'cookies': ('/cookies/', '/ar/cookies/')}
for _s in _SV.SERVICES: PATHS['svc-'+_s['slug']] = (f'/services/{_s["slug"]}/', f'/ar/services/{_s["slug"]}/')

def _tr_text(html):
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', html, flags=re.S)
    def rep(m):
        raw = m.group(1); k = ' '.join(raw.split())
        if k in TEXT:
            lead = raw[:len(raw)-len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
            return '>' + lead + TEXT[k] + trail + '<'
        return m.group(0)
    for i, p in enumerate(parts):
        if i % 2 == 0: parts[i] = re.sub(r'>([^<>]+)<', rep, p)
    return ''.join(parts)

def arabic(html, page):
    """page: 'home' or 'team'. Returns Arabic RTL html."""
    h = html
    h = h.replace('<html lang="en">', '<html lang="ar" dir="rtl">', 1)
    h = _tr_text(h)
    for a, b in META.items(): h = h.replace(f'content="{a}"', f'content="{b}"')
    for a, b in ATTR.items(): h = h.replace(a, b)
    for a, b in JS.items(): h = h.replace(a, b)
    for k in list(TEXT)[:2]: h = h.replace(f'<title>{k}</title>', f'<title>{TEXT[k]}</title>')
    h = h.replace('content="AiTxSol – Where AI, IT and Technology become solutions"', f'content="{TEXT["AiTxSol – Where AI, IT and Technology become solutions"]}"')
    h = h.replace('<title>Golden Jellies – AiTxSol</title>', '<title>%s</title>' % JT).replace('content="Golden Jellies – AiTxSol"', 'content="%s"' % JT)
    h = h.replace('content="Our team – AiTxSol"', f'content="{TEXT["Our team – AiTxSol"]}"')
    h = h.replace('<span class="cf-count" id="cf-count">', '<span class="cf-count" id="cf-count" dir="ltr">').replace('<span class="cf-count" id="mf-count">', '<span class="cf-count" id="mf-count" dir="ltr">')
    # internal links -> Arabic pages
    for _l in ('privacy', 'terms', 'cookies'): h = h.replace(f'href="/{_l}/"', f'href="/ar/{_l}/"')
    h = h.replace('href="/jelly-game/" aria-label="Play Jelly Chase, a small game" title="Jelly Chase"', 'href="/ar/jelly-game/" aria-label="\u0627\u0644\u0639\u0628 \u00ab\u0645\u0637\u0627\u0631\u062f\u0629 \u0627\u0644\u062c\u064a\u0644\u064a\u00bb\u060c \u0644\u0639\u0628\u0629 \u0635\u063a\u064a\u0631\u0629" title="\u0645\u0637\u0627\u0631\u062f\u0629 \u0627\u0644\u062c\u064a\u0644\u064a"')
    h = h.replace('href="/team/"', 'href="/ar/team/"').replace('href="/golden-jellies/"', 'href="/ar/golden-jellies/"').replace('href="/services/', 'href="/ar/services/').replace('href="/#', 'href="/ar/#')
    if page != 'home': h = h.replace('href="/"', 'href="/ar/"')
    h = re.sub(r'(<a class="wordmark" href=")(#top|/ar/)(")', lambda m: m.group(1) + ('/ar/' if page != 'home' else '#top') + m.group(3), h)
    # language switch (header) + CSS
    other = PATHS[page][0]
    h = h.replace('<a class="btn btn-amber"', SW_AR % other + '<a class="btn btn-amber"', 1)
    h = h.replace('</style>', CSS + '</style>', 1)
    # canonical / og / hreflang / jsonld
    me = PATHS[page][1]
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://aitxsol.com{me}">', h, 1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://aitxsol.com{me}">\n<meta property="og:locale" content="ar_AR">', h, 1)
    h = h.replace('</title>', '</title>', 1)
    alts = (f'<link rel="alternate" hreflang="en" href="https://aitxsol.com{other}">\n'
            f'<link rel="alternate" hreflang="ar" href="https://aitxsol.com{me}">\n'
            f'<link rel="alternate" hreflang="x-default" href="https://aitxsol.com{other}">\n')
    h = h.replace('<link rel="icon" href="/favicon.ico"', alts + '<link rel="icon" href="/favicon.ico"', 1)
    h = h.replace('"inLanguage":"en"', '"inLanguage":"ar"')
    h = h.replace('"description":"AiTxSol is a software, AI and customer support company."', '"description":"AiTxSol شركة برمجيات وذكاء اصطناعي ودعم عملاء."')
    h = h.replace('"slogan":"Where AI, IT and Technology become solutions"', '"slogan":"حيث يصبح الذكاء الاصطناعي وتقنية المعلومات حلولاً"')
    return h

def english_alternates(h, page):
    """add hreflang + language switch to the English page."""
    me, ar = PATHS[page]
    alts = (f'<link rel="alternate" hreflang="en" href="https://aitxsol.com{me}">\n'
            f'<link rel="alternate" hreflang="ar" href="https://aitxsol.com{ar}">\n'
            f'<link rel="alternate" hreflang="x-default" href="https://aitxsol.com{me}">\n')
    h = h.replace('<link rel="icon" href="/favicon.ico"', alts + '<link rel="icon" href="/favicon.ico"', 1)
    h = h.replace('<a class="btn btn-amber"', SW_EN % ar + '<a class="btn btn-amber"', 1)
    h = h.replace('</style>', 'nav.main a.lang{border:1px solid #50565F;border-radius:999px;padding:4px 12px;font-size:.88rem;color:#D3D6DB}\nnav.main a.lang:hover{border-color:var(--amber);color:var(--white)}\n.lang{font-family:"IBM Plex Sans Arabic","Hanken Grotesk",system-ui,sans-serif}\n@media (max-width:760px){nav.main a.lang{display:inline-block!important}}\n@media (max-width:760px){header.site .wordmark{white-space:nowrap;font-size:1.2rem}header.site .wrap{gap:10px}nav.main{gap:8px}nav.main .btn{padding:7px 14px;white-space:nowrap;font-size:.88rem}nav.main a.lang{padding:3px 10px;white-space:nowrap}}\n</style>', 1)
    # the Arabic-only face is needed for the switch label
    h = h.replace('</style>', '@font-face{font-family:"IBM Plex Sans Arabic";font-weight:500;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-500.woff2) format("woff2")}\n</style>', 1)
    return h
