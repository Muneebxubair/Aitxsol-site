# -*- coding: utf-8 -*-
"""Privacy policy, terms and cookie policy (English + Arabic). Generic templates, not legal advice."""
UPDATED_EN = "14 December 2026"
UPDATED_AR = "14 ديسمبر 2026"
MAIL = '<a href="mailto:hello@aitxsol.com">hello@aitxsol.com</a>'

SLUGS = ['privacy', 'terms', 'cookies']

EN = {
'privacy': dict(
 title='Privacy policy – AiTxSol',
 desc='How AiTxSol collects, uses and protects personal data when you visit aitxsol.com or contact us.',
 h1='Privacy policy',
 lede='What we collect, why, and the choices you have. We keep it short and plain.',
 body=f'''
<p class="upd">Last updated: {UPDATED_EN}</p>
<h2>Who we are</h2>
<p>AiTxSol is a software, AI and customer support company based in Lahore, Pakistan. Our founder is Muneeb Zubair. We run this website (aitxsol.com) and decide how personal data collected through it is used. You can reach us at {MAIL}.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Contact form.</strong> Your name, email address, company (optional) and message.</li>
<li><strong>Meeting request form.</strong> Your name, email address, preferred date and the note you write.</li>
<li><strong>Jelly Chase high-score form.</strong> Your name, email address and score, and whether you ticked the box to receive news from us.</li>
<li><strong>Email and WhatsApp.</strong> If you write to us by email or WhatsApp, we receive what you send and the address or number you send it from.</li>
<li><strong>Technical data.</strong> Like any website, our hosting and security providers handle your IP address, browser type and the pages requested, to deliver the site and keep it safe.</li>
<li><strong>Spam protection data.</strong> If you tick the reCAPTCHA box on a form, Google receives technical data from your browser (see below).</li>
</ul>
<p>We do not ask for payment details, passwords or sensitive personal data on this website, and the site has no user accounts.</p>
<h2>How we use it, and why</h2>
<ul>
<li>To reply to your message or meeting request. Our basis is your request to us and our legitimate interest in answering business enquiries.</li>
<li>To save your Jelly Chase score and show the first three letters of your name, with your score, on the public list. Our basis is your request.</li>
<li>Only if you tick the news box: to email you news and updates from AiTxSol. Our basis is your consent, which you can withdraw at any time by replying to one of our emails or writing to hello@aitxsol.com.</li>
<li>To protect the site and the forms from spam and abuse (legitimate interest). For the forms, Google reCAPTCHA runs only with your consent.</li>
<li>To keep the site running and secure, and to understand in general terms how the site is used (legitimate interest).</li>
</ul>
<p>We do not sell your data and we do not use it for advertising or profiling.</p>
<h2>What happens to your form messages</h2>
<p>Form messages are sent to our mailbox at hello@aitxsol.com. The website does not keep them in a database. The one exception is the Jelly Chase high-score form: we also keep its entries (name, email, score, your choice on the news box, and the date) in a private database on our hosting account, outside the public website, until you ask us to delete them or withdraw your consent. The public list shows only the best scores, each with just the first three letters of the name. Your email address is never shown. To limit abuse, the server briefly keeps a counter tied to a one-way hash of your IP address. It is used only to limit how often a form can be sent and is not used to identify you.</p>
<h2>Who else handles data</h2>
<ul>
<li><strong>Web hosting.</strong> The site is hosted with GoDaddy, which processes server logs and delivers the site.</li>
<li><strong>Cloudflare.</strong> We use Cloudflare for DNS, security and analytics. It can process requests to the site, including IP addresses. We use Cloudflare Web Analytics to count visits and see which pages are read. Cloudflare describes it as privacy-first: it does not use cookies and does not track you across websites.</li>
<li><strong>Google reCAPTCHA.</strong> Used on the forms, only if you tick the box on the form. Google&rsquo;s own <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">privacy policy</a> and <a href="https://policies.google.com/terms" target="_blank" rel="noopener noreferrer">terms</a> apply.</li>
<li><strong>LinkedIn.</strong> Posts on the Golden Jellies page are shown by LinkedIn and load only after you choose to show them. LinkedIn&rsquo;s <a href="https://www.linkedin.com/legal/privacy-policy" target="_blank" rel="noopener noreferrer">privacy policy</a> applies to what it collects.</li>
<li><strong>Email provider.</strong> Messages you send us are handled by our email service.</li>
<li><strong>MailerLite.</strong> If you tick the news box on the high-score form, your name and email address are added to our newsletter list at MailerLite, which sends our newsletters. MailerLite&rsquo;s <a href="https://www.mailerlite.com/legal/privacy-policy" target="_blank" rel="noopener noreferrer">privacy policy</a> applies to that list. Every email carries an unsubscribe link.</li>
</ul>
<p>The site uses its own fonts and images, so no data is sent to a font or image service when you browse.</p>
<h2>International transfers</h2>
<p>We are based in Pakistan, and the providers above may process data in other countries, including the United States. If you are in the European Economic Area, the United Kingdom or Switzerland, this means your data can be transferred outside your region. Our providers use their own safeguards for such transfers.</p>
<h2>How long we keep it</h2>
<p>We keep enquiry emails for as long as needed to deal with your request and the business relationship that may follow, then delete them when they are no longer needed. Spam counters are kept only briefly in the server&rsquo;s temporary storage and are not used for anything else.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may have the right to ask for access to your data, correction, deletion, restriction or a copy of it, to object to certain uses, and to withdraw consent at any time. Email {MAIL} and we will respond. If you are in the EEA or the UK you can also complain to your local data protection authority.</p>
<h2>Children</h2>
<p>This website is for businesses and is not aimed at children. We do not knowingly collect data from children.</p>
<h2>Security</h2>
<p>The site is served over HTTPS, the forms are protected against spam and abuse, and we limit who can read the messages you send. No method is perfectly secure, so please do not send passwords or sensitive personal data through the forms.</p>
<h2>Changes</h2>
<p>We may update this policy. The date at the top shows when it last changed.</p>
<h2>Contact</h2>
<p>Questions about privacy: {MAIL}.</p>
'''),
'terms': dict(
 title='Terms and conditions – AiTxSol',
 desc='The terms for using the AiTxSol website, aitxsol.com.',
 h1='Terms and conditions',
 lede='The terms for using this website. Work we do for clients is agreed separately in writing.',
 body=f'''
<p class="upd">Last updated: {UPDATED_EN}</p>
<h2>About these terms</h2>
<p>These terms apply to your use of aitxsol.com, run by AiTxSol in Lahore, Pakistan. By using the site you agree to them. If you do not agree, please do not use the site.</p>
<h2>Our services</h2>
<p>The site describes our services and lets you contact us. Information on it is general and is not a quote, offer or contract. Any project, price or support arrangement applies only when we agree it with you in writing.</p>
<h2>Using the site</h2>
<ul>
<li>Use the site and its forms lawfully and for genuine business enquiries.</li>
<li>Do not send spam, malicious code or anything unlawful, and do not try to break, overload or gain unauthorised access to the site or its servers.</li>
<li>Do not use automated tools to scrape the site or to send forms in bulk.</li>
</ul>
<h2>Intellectual property</h2>
<p>The site&rsquo;s text, design, logo, illustrations and code belong to AiTxSol or are used with permission. You may view the site and share its links. Please do not copy or reuse our content or branding without written permission. Third-party names and logos belong to their owners.</p>
<h2>Third-party content and links</h2>
<p>The site links to other sites and shows LinkedIn posts. We do not control them and are not responsible for their content or practices.</p>
<h2>No warranty</h2>
<p>We work to keep the site accurate and available, but it is provided &ldquo;as is&rdquo;, without promises that it will be error-free, always available or up to date.</p>
<h2>Limit of liability</h2>
<p>To the extent the law allows, AiTxSol is not liable for indirect or consequential loss arising from your use of the site. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>Privacy and cookies</h2>
<p>How we handle personal data is explained in the <a href="/privacy/">privacy policy</a> and the <a href="/cookies/">cookie policy</a>.</p>
<h2>Changes</h2>
<p>We may change these terms. The updated version applies from the date shown at the top.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of Pakistan, and the courts of Lahore have jurisdiction, unless the law of your country gives you mandatory rights that say otherwise.</p>
<h2>Contact</h2>
<p>Questions about these terms: {MAIL}.</p>
'''),
'cookies': dict(
 title='Cookie policy – AiTxSol',
 desc='Which cookies and browser storage aitxsol.com uses, and how to choose or withdraw consent.',
 h1='Cookie policy',
 lede='What this site stores in your browser, and how to change your choice.',
 body=f'''
<p class="upd">Last updated: {UPDATED_EN}</p>
<h2>The short version</h2>
<p>We do not use advertising or tracking cookies. Two optional features involve third parties, and both stay off until you choose to switch them on: Google reCAPTCHA on our forms, and LinkedIn posts on the Golden Jellies page.</p>
<h2>What we use</h2>
<table class="ct">
<thead><tr><th>Name</th><th>Who sets it</th><th>Purpose</th><th>When</th></tr></thead>
<tbody>
<tr><td>aitx_recaptcha (browser storage)</td><td>AiTxSol</td><td>Remembers that you allowed Google reCAPTCHA on our forms.</td><td>Only after you tick the box on a form.</td></tr>
<tr><td>aitx_linkedin (browser storage)</td><td>AiTxSol</td><td>Remembers that you chose to show LinkedIn posts.</td><td>Only after you choose &ldquo;Show all LinkedIn posts&rdquo;.</td></tr>
<tr><td>Google reCAPTCHA cookies, such as _GRECAPTCHA</td><td>Google</td><td>Tell people from bots on our forms. Google also receives technical data from your browser.</td><td>Only after you tick the reCAPTCHA box on a form.</td></tr>
<tr><td>LinkedIn cookies</td><td>LinkedIn</td><td>Set by LinkedIn when an embedded post loads. We do not control them.</td><td>Only after you choose to show a post.</td></tr>
<tr><td>None (analytics)</td><td>Cloudflare Web Analytics</td><td>Counts visits and page views without cookies.</td><td>When you visit the site.</td></tr>
<tr><td>Security cookies</td><td>Cloudflare</td><td>Cloudflare may set strictly necessary cookies that help it tell people from bots and keep the site secure.</td><td>When you visit the site.</td></tr>
</tbody></table>
<p>Our own two entries are not cookies. They are small items in your browser&rsquo;s local storage that never leave your device, and they exist only to remember your choices.</p>
<h2>Do you need to accept anything?</h2>
<p>No banner is needed for browsing. The site works fully without the optional features. If you do not tick the reCAPTCHA box you can still reach us by email at {MAIL}, WhatsApp or LinkedIn. If you do not show LinkedIn posts, you can still open each one on LinkedIn through its link.</p>
<h2>Change or withdraw your choice</h2>
<p>You can reset your choices here at any time. This clears what we remembered on this device. Cookies already set by Google or LinkedIn can be removed in your browser&rsquo;s settings.</p>
<p><button type="button" class="btn btn-navy" id="reset-choices">Reset my choices</button> <span id="reset-status" role="status" aria-live="polite"></span></p>
<h2>More information</h2>
<p>See the <a href="/privacy/">privacy policy</a> for how personal data is handled. Questions: {MAIL}.</p>
'''),
}

AR = {
'privacy': dict(
 title='سياسة الخصوصية – AiTxSol',
 desc='كيف تجمع AiTxSol البيانات الشخصية وتستخدمها وتحميها عند زيارتك aitxsol.com أو تواصلك معنا.',
 h1='سياسة الخصوصية',
 lede='ما الذي نجمعه ولماذا، وما الخيارات المتاحة لك. نكتبها مختصرة وواضحة.',
 body=f'''
<p class="upd">آخر تحديث: {UPDATED_AR}</p>
<h2>من نحن</h2>
<p>AiTxSol شركة برمجيات وذكاء اصطناعي ودعم عملاء مقرّها لاهور في باكستان، ومؤسسها منيب زبير. نُدير هذا الموقع (aitxsol.com) ونحدّد كيفية استخدام البيانات الشخصية التي تُجمع من خلاله. يمكنك التواصل معنا على {MAIL}.</p>
<h2>ما الذي نجمعه</h2>
<ul>
<li><strong>نموذج التواصل.</strong> اسمك وبريدك الإلكتروني والشركة (اختياري) ورسالتك.</li>
<li><strong>نموذج طلب الاجتماع.</strong> اسمك وبريدك الإلكتروني والتاريخ المفضّل والملاحظة التي تكتبها.</li>
<li><strong>نموذج نتائج مطاردة الجيلي.</strong> اسمك وبريدك الإلكتروني ونتيجتك، وهل وضعت علامة على خانة تلقّي أخبارنا.</li>
<li><strong>البريد الإلكتروني وواتساب.</strong> إذا راسلتنا بالبريد أو واتساب فإننا نستلم ما ترسله والعنوان أو الرقم الذي أرسلته منه.</li>
<li><strong>بيانات تقنية.</strong> كأي موقع، يعالج مزوّدو الاستضافة والحماية لدينا عنوان الـIP ونوع المتصفح والصفحات المطلوبة، لتقديم الموقع وحمايته.</li>
<li><strong>بيانات الحماية من الرسائل المزعجة.</strong> إذا وضعت علامة على خانة reCAPTCHA في أحد النماذج، تتلقى Google بيانات تقنية من متصفحك (انظر أدناه).</li>
</ul>
<p>لا نطلب على هذا الموقع بيانات الدفع أو كلمات المرور أو بيانات شخصية حسّاسة، ولا توجد حسابات مستخدمين فيه.</p>
<h2>كيف نستخدمها ولماذا</h2>
<ul>
<li>للردّ على رسالتك أو طلب الاجتماع. أساسنا في ذلك طلبك منّا ومصلحتنا المشروعة في الردّ على استفسارات الأعمال.</li>
<li>لحفظ نتيجتك في مطاردة الجيلي، وإظهار أول ثلاثة أحرف من اسمك مع نتيجتك في القائمة العامة. وأساسنا في ذلك طلبك.</li>
<li>فقط إذا وضعت علامة على خانة الأخبار: لإرسال أخبار AiTxSol ومستجداتها إلى بريدك. وأساسنا في ذلك موافقتك، ويمكنك سحبها في أي وقت بالردّ على إحدى رسائلنا أو بالكتابة إلى hello@aitxsol.com.</li>
<li>لحماية الموقع والنماذج من الرسائل المزعجة وإساءة الاستخدام (مصلحة مشروعة). وفي النماذج لا يعمل Google reCAPTCHA إلا بموافقتك.</li>
<li>لإبقاء الموقع يعمل وآمناً ولفهم كيفية استخدامه بشكل عام (مصلحة مشروعة).</li>
</ul>
<p>لا نبيع بياناتك ولا نستخدمها للإعلانات أو لبناء ملفات تعريفية عنك.</p>
<h2>ما الذي يحدث لرسائل النماذج</h2>
<p>تُرسل رسائل النماذج إلى صندوق بريدنا hello@aitxsol.com، ولا يحتفظ بها الموقع في قاعدة بيانات. والاستثناء الوحيد هو نموذج نتائج مطاردة الجيلي: فنحتفظ أيضاً بمدخلاته (الاسم والبريد الإلكتروني والنتيجة واختيارك في خانة الأخبار والتاريخ) في قاعدة بيانات خاصة على حساب الاستضافة خارج الموقع العام، إلى أن تطلب حذفها أو تسحب موافقتك. وتعرض القائمة العامة أفضل النتائج فقط، مع أول ثلاثة أحرف من الاسم فقط، ولا يظهر بريدك الإلكتروني أبداً. وللحدّ من إساءة الاستخدام يحتفظ الخادم لفترة وجيزة بعدّاد مرتبط ببصمة أحادية الاتجاه (hash) لعنوان الـIP الخاص بك. يُستخدم فقط للحدّ من عدد مرات إرسال النموذج ولا يُستخدم لتحديد هويتك.</p>
<h2>من يعالج البيانات أيضاً</h2>
<ul>
<li><strong>استضافة الموقع.</strong> يُستضاف الموقع لدى GoDaddy التي تعالج سجلات الخادم وتقدّم الموقع.</li>
<li><strong>Cloudflare.</strong> نستخدم Cloudflare لخدمة DNS والحماية والإحصاءات، وقد تعالج الطلبات الموجّهة إلى الموقع بما فيها عناوين الـIP. ونستخدم Cloudflare Web Analytics لإحصاء الزيارات ومعرفة الصفحات التي تُقرأ. وتصفها Cloudflare بأنها تضع الخصوصية أولاً: فهي لا تستخدم ملفات تعريف ارتباط ولا تتتبّعك عبر المواقع.</li>
<li><strong>Google reCAPTCHA.</strong> يُستخدم في النماذج فقط إذا وضعت علامة على الخانة في النموذج. وتسري <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">سياسة الخصوصية</a> و<a href="https://policies.google.com/terms" target="_blank" rel="noopener noreferrer">شروط</a> Google.</li>
<li><strong>لينكدإن.</strong> تعرض لينكدإن المنشورات في صفحة Golden Jellies ولا تُحمَّل إلا بعد أن تختار عرضها. وتسري <a href="https://www.linkedin.com/legal/privacy-policy" target="_blank" rel="noopener noreferrer">سياسة خصوصية لينكدإن</a> على ما تجمعه.</li>
<li><strong>مزوّد البريد الإلكتروني.</strong> تُعالَج الرسائل التي ترسلها إلينا عبر خدمة البريد لدينا.</li>
<li><strong>MailerLite.</strong> إذا حددت خانة الأخبار في نموذج أعلى النتائج، تُضاف بياناتك (الاسم والبريد الإلكتروني) إلى قائمتنا البريدية لدى MailerLite التي ترسل نشراتنا. تسري <a href="https://www.mailerlite.com/legal/privacy-policy" target="_blank" rel="noopener noreferrer">سياسة الخصوصية</a> الخاصة بها على هذه القائمة. تتضمن كل رسالة رابطًا لإلغاء الاشتراك.</li>
</ul>
<p>يستخدم الموقع خطوطه وصوره الخاصة، فلا تُرسل أي بيانات إلى خدمة خطوط أو صور أثناء التصفح.</p>
<h2>نقل البيانات دولياً</h2>
<p>نحن في باكستان، وقد يعالج المزوّدون المذكورون أعلاه البيانات في دول أخرى منها الولايات المتحدة. وإذا كنت في المنطقة الاقتصادية الأوروبية أو المملكة المتحدة أو سويسرا فهذا يعني أن بياناتك قد تُنقل خارج منطقتك. ويستخدم مزوّدونا ضماناتهم الخاصة لمثل هذا النقل.</p>
<h2>مدة الاحتفاظ</h2>
<p>نحتفظ برسائل الاستفسار بالقدر اللازم لمعالجة طلبك والعلاقة التجارية التي قد تنشأ عنه، ثم نحذفها عند انتفاء الحاجة إليها. وتبقى عدّادات الرسائل المزعجة لفترة وجيزة فقط في التخزين المؤقت للخادم ولا تُستخدم لأي غرض آخر.</p>
<h2>حقوقك</h2>
<p>بحسب مكان إقامتك قد يكون لك الحق في طلب الاطلاع على بياناتك أو تصحيحها أو حذفها أو تقييد معالجتها أو الحصول على نسخة منها، وفي الاعتراض على بعض الاستخدامات وسحب موافقتك في أي وقت. راسلنا على {MAIL} وسنردّ عليك. وإذا كنت في المنطقة الاقتصادية الأوروبية أو المملكة المتحدة فيمكنك أيضاً تقديم شكوى إلى جهة حماية البيانات في بلدك.</p>
<h2>الأطفال</h2>
<p>هذا الموقع موجّه للشركات وليس للأطفال، ولا نجمع عمداً بيانات من الأطفال.</p>
<h2>الأمان</h2>
<p>يُقدَّم الموقع عبر HTTPS، والنماذج محمية من الرسائل المزعجة وإساءة الاستخدام، ونحدّ ممن يمكنه قراءة الرسائل التي ترسلها. لا توجد وسيلة آمنة تماماً، لذا نرجو ألا ترسل كلمات مرور أو بيانات شخصية حسّاسة عبر النماذج.</p>
<h2>التغييرات</h2>
<p>قد نحدّث هذه السياسة، ويبيّن التاريخ في أعلاها آخر تعديل.</p>
<h2>التواصل</h2>
<p>للاستفسارات حول الخصوصية: {MAIL}.</p>
'''),
'terms': dict(
 title='الشروط والأحكام – AiTxSol',
 desc='شروط استخدام موقع AiTxSol على العنوان aitxsol.com.',
 h1='الشروط والأحكام',
 lede='شروط استخدام هذا الموقع. أما العمل الذي ننفّذه للعملاء فيُتفق عليه بشكل منفصل كتابةً.',
 body=f'''
<p class="upd">آخر تحديث: {UPDATED_AR}</p>
<h2>عن هذه الشروط</h2>
<p>تسري هذه الشروط على استخدامك موقع aitxsol.com الذي تديره AiTxSol في لاهور بباكستان. باستخدامك الموقع فإنك توافق عليها، وإن لم توافق فنرجو ألا تستخدم الموقع.</p>
<h2>خدماتنا</h2>
<p>يعرض الموقع خدماتنا ويتيح لك التواصل معنا. والمعلومات فيه عامة وليست عرض سعر ولا عرضاً تعاقدياً ولا عقداً. ولا يسري أي مشروع أو سعر أو ترتيب دعم إلا إذا اتفقنا عليه معك كتابةً.</p>
<h2>استخدام الموقع</h2>
<ul>
<li>استخدم الموقع ونماذجه بطريقة قانونية ولاستفسارات عمل حقيقية.</li>
<li>لا ترسل رسائل مزعجة أو شيفرات خبيثة أو أي شيء غير قانوني، ولا تحاول تعطيل الموقع أو خوادمه أو إرهاقها أو الدخول إليها دون إذن.</li>
<li>لا تستخدم أدوات آلية لسحب محتوى الموقع أو لإرسال النماذج بكميات كبيرة.</li>
</ul>
<h2>الملكية الفكرية</h2>
<p>نصوص الموقع وتصميمه وشعاره ورسومه وشيفرته مملوكة لـAiTxSol أو مستخدمة بإذن. يمكنك تصفح الموقع ومشاركة روابطه. ونرجو ألا تنسخ محتوانا أو علامتنا التجارية أو تعيد استخدامهما دون إذن كتابي. أما أسماء الأطراف الثالثة وشعاراتها فهي لأصحابها.</p>
<h2>محتوى الأطراف الثالثة وروابطها</h2>
<p>يتضمن الموقع روابط إلى مواقع أخرى ويعرض منشورات من لينكدإن. ولا نتحكم بها ولا نتحمل مسؤولية محتواها أو ممارساتها.</p>
<h2>عدم تقديم ضمانات</h2>
<p>نعمل على إبقاء الموقع دقيقاً ومتاحاً، لكنه يُقدَّم «كما هو» دون وعد بأن يكون خالياً من الأخطاء أو متاحاً دائماً أو محدّثاً.</p>
<h2>حدود المسؤولية</h2>
<p>إلى الحد الذي يسمح به القانون، لا تتحمل AiTxSol مسؤولية الخسائر غير المباشرة أو التبعية الناتجة عن استخدامك الموقع. ولا تقيّد هذه الشروط أي مسؤولية لا يجوز تقييدها قانوناً.</p>
<h2>الخصوصية وملفات تعريف الارتباط</h2>
<p>تجد كيفية تعاملنا مع البيانات الشخصية في <a href="/privacy/">سياسة الخصوصية</a> و<a href="/cookies/">سياسة ملفات تعريف الارتباط</a>.</p>
<h2>التغييرات</h2>
<p>قد نغيّر هذه الشروط، وتسري النسخة المحدّثة من التاريخ المبيّن في أعلاها.</p>
<h2>القانون الواجب التطبيق</h2>
<p>تخضع هذه الشروط لقوانين باكستان، وتختص بها محاكم لاهور، ما لم يمنحك قانون بلدك حقوقاً إلزامية تقضي بخلاف ذلك.</p>
<h2>التواصل</h2>
<p>للاستفسارات حول هذه الشروط: {MAIL}.</p>
'''),
'cookies': dict(
 title='سياسة ملفات تعريف الارتباط – AiTxSol',
 desc='ملفات تعريف الارتباط والتخزين في المتصفح التي يستخدمها aitxsol.com، وكيفية اختيار الموافقة أو سحبها.',
 h1='سياسة ملفات تعريف الارتباط',
 lede='ما الذي يخزّنه هذا الموقع في متصفحك، وكيف تغيّر اختيارك.',
 body=f'''
<p class="upd">آخر تحديث: {UPDATED_AR}</p>
<h2>باختصار</h2>
<p>لا نستخدم ملفات تعريف ارتباط للإعلانات أو التتبّع. وهناك ميزتان اختياريتان تتضمنان أطرافاً ثالثة، وتبقيان متوقفتين حتى تختار تشغيلهما: Google reCAPTCHA في نماذجنا، ومنشورات لينكدإن في صفحة Golden Jellies.</p>
<h2>ما الذي نستخدمه</h2>
<table class="ct">
<thead><tr><th>الاسم</th><th>الجهة التي تضبطه</th><th>الغرض</th><th>متى</th></tr></thead>
<tbody>
<tr><td dir="ltr">aitx_recaptcha</td><td>AiTxSol (تخزين المتصفح)</td><td>يتذكّر أنك سمحت بتشغيل Google reCAPTCHA في نماذجنا.</td><td>فقط بعد وضع علامة على الخانة في أحد النماذج.</td></tr>
<tr><td dir="ltr">aitx_linkedin</td><td>AiTxSol (تخزين المتصفح)</td><td>يتذكّر أنك اخترت عرض منشورات لينكدإن.</td><td>فقط بعد اختيار «عرض كل منشورات لينكدإن».</td></tr>
<tr><td>ملفات reCAPTCHA مثل <span dir="ltr">_GRECAPTCHA</span></td><td>Google</td><td>للتمييز بين الأشخاص والبرامج الآلية في نماذجنا. وتتلقى Google أيضاً بيانات تقنية من متصفحك.</td><td>فقط بعد وضع علامة على خانة reCAPTCHA في أحد النماذج.</td></tr>
<tr><td>ملفات لينكدإن</td><td>لينكدإن</td><td>تضبطها لينكدإن عند تحميل منشور مضمّن، ولا نتحكم بها.</td><td>فقط بعد اختيارك عرض منشور.</td></tr>
<tr><td>لا شيء (الإحصاءات)</td><td>Cloudflare Web Analytics</td><td>تُحصي الزيارات ومشاهدات الصفحات دون ملفات تعريف ارتباط.</td><td>عند زيارة الموقع.</td></tr>
<tr><td>ملفات الأمان</td><td>Cloudflare</td><td>قد تضبط Cloudflare ملفات ضرورية تماماً تساعدها على التمييز بين الأشخاص والبرامج الآلية وتأمين الموقع.</td><td>عند زيارة الموقع.</td></tr>
</tbody></table>
<p>العنصران الخاصان بنا ليسا ملفات تعريف ارتباط، بل عنصران صغيران في التخزين المحلي لمتصفحك لا يغادران جهازك، ووظيفتهما تذكّر اختياراتك فقط.</p>
<h2>هل عليك قبول شيء؟</h2>
<p>لا يلزم أي شريط موافقة للتصفح، ويعمل الموقع بالكامل دون الميزات الاختيارية. وإن لم تضع علامة على خانة reCAPTCHA فما زال بإمكانك مراسلتنا على {MAIL} أو واتساب أو لينكدإن. وإن لم تعرض منشورات لينكدإن فيمكنك فتح كل منها على لينكدإن عبر رابطه.</p>
<h2>غيّر اختيارك أو اسحبه</h2>
<p>يمكنك إعادة ضبط اختياراتك هنا في أي وقت، وهذا يمسح ما تذكّرناه على هذا الجهاز. أما الملفات التي ضبطتها Google أو لينكدإن فيمكن حذفها من إعدادات متصفحك.</p>
<p><button type="button" class="btn btn-navy" id="reset-choices">إعادة ضبط اختياراتي</button> <span id="reset-status" role="status" aria-live="polite"></span></p>
<h2>مزيد من المعلومات</h2>
<p>راجع <a href="/privacy/">سياسة الخصوصية</a> لمعرفة كيفية التعامل مع البيانات الشخصية. للاستفسارات: {MAIL}.</p>
'''),
}

CSS = """
.lp-hero{background:var(--navy);color:var(--white);padding:84px 0 64px}
.lp-hero h1{font-size:clamp(2.1rem,4.6vw,3.4rem);font-weight:700;max-width:16em}
.lp-hero p{margin-top:18px;color:#D3D6DB;font-size:1.15rem;max-width:36em}
.lp{padding:56px 0 96px}
.lp .wrap{max-width:820px}
.lp h2{margin:38px 0 10px;font-size:1.3rem;line-height:1.3}
.lp p,.lp li{line-height:1.7;max-width:none}
.lp ul{padding-inline-start:1.3em;margin:10px 0}
.lp li{margin:6px 0}
.lp .upd{color:var(--steel);font-size:.95rem;margin:0}
.lp a{color:var(--navy);text-decoration:underline;text-underline-offset:3px}
.lp a.btn{text-decoration:none}
.lp .ct{width:100%;border-collapse:collapse;font-size:.93rem;margin:14px 0}
.lp .ct th,.lp .ct td{border:1px solid var(--line);padding:10px 12px;text-align:start;vertical-align:top}
.lp .ct th{background:var(--mist);font-weight:600}
@media (max-width:640px){.lp .ct,.lp .ct tbody,.lp .ct tr,.lp .ct td{display:block;width:100%}.lp .ct thead{position:absolute;left:-9999px}.lp .ct tr{border:1px solid var(--line);border-radius:8px;margin:0 0 12px}.lp .ct td{border:0;border-bottom:1px solid var(--line)}.lp .ct td:last-child{border-bottom:0}}
"""

def main_html(slug, lang):
    d = (AR if lang == 'ar' else EN)[slug]
    return (f'<main id="legal-view" class="view-legal">\n<section class="lp-hero"><div class="wrap"><h1>{d["h1"]}</h1><p>{d["lede"]}</p></div></section>\n'
            f'<section class="lp"><div class="wrap">{d["body"]}</div></section>\n</main>')

RESET_JS = {
 'en': "document.getElementById('reset-choices').addEventListener('click',function(){try{localStorage.removeItem('aitx_recaptcha');localStorage.removeItem('aitx_linkedin')}catch(e){}document.getElementById('reset-status').textContent=' Your choices were cleared on this device.'});",
 'ar': "document.getElementById('reset-choices').addEventListener('click',function(){try{localStorage.removeItem('aitx_recaptcha');localStorage.removeItem('aitx_linkedin')}catch(e){}document.getElementById('reset-status').textContent=' تم مسح اختياراتك على هذا الجهاز.'});",
}
