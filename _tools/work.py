"""
Case studies, built by blog.py into /work/<slug>.

Each entry needs: slug, client, title, seo_title (60 chars or fewer), description (140 to 160 chars),
service (a key of SERVICES), date, updated, image (an images/*-card.webp with a matching -share.jpg),
image_alt, live_url and live_label (optional: the client's live site), before/after (optional paths for the slider; the slider only shows
when both files exist), videos, and body (HTML). Never invent results, numbers or quotes.
Hero (required for new case studies): hero=dict(img=..., video=optional short muted loop, pos=optional object-position):
a full-bleed, dynamic shot or loop from the project behind the title, under the DYAD gradient overlay.
Optional: mockup (multi-device render shown overlapping the hero) and screens (desktop and mobile
screenshot strips, stacked top to bottom; size the columns so both strips end at about the same height),
gallery (photos with captions). Video kinds: desktop (browser frame), phone (phone frame), film (plain rounded
frame; wide=True spans the full row) and tall (vertical rounded frame).
The newest case study goes first; /work lists them in this order.
"""

WORK = [
dict(
    slug="dsi-linkedin",
    hero=dict(img="images/work/hero/dsi-linkedin.webp", video="videos/hero/dsi-linkedin.mp4", pos="50% 45%"),
    client="DSI on LinkedIn",
    title='DSI on LinkedIn: over 3K followers who <span class="script">matter</span>',
    plain_title="DSI on LinkedIn: over 3K followers who matter",
    seo_title="B2B LinkedIn Growth Case Study | DSI Document Solutions",
    description="As DSI's Marketing Manager, Vince grew its LinkedIn page from under 200 to over 3K followers in three years, with no paid ads, reaching real decision makers.",
    service="social-media-marketing",
    date="2027-01-01",
    updated="2027-01-01",
    image="images/dsi-linkedin-card.webp",
    image_alt="DSI's LinkedIn company page showing 3K followers, over a photo of a DSI ribbon cutting with a proclamation",
    tags=["LinkedIn", "B2B Social", "Audience Growth", "Content"],
    videos=[],
    gallery_kicker="Real people, real wins",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/dsi-linkedin/page-header.webp", w=823, h=472, alt="DSI, Document Solutions Inc. LinkedIn company page header with 3K followers highlighted",
             caption="DSI's LinkedIn page the day it passed 3,000 followers."),
        dict(src="images/work/dsi-linkedin/posts.webp", w=858, h=509, alt="Three recent posts on DSI's LinkedIn page, including an LED poster at an outdoor event and DSI's service vans then and now",
             caption="Recent posts on DSI's page."),
        dict(src="images/work/dsi-linkedin/ribbon-cutting.webp", w=1600, h=1067, alt="DSI team members and chamber ambassadors at a ribbon cutting, one holding a proclamation",
             caption="A DSI ribbon cutting, proclamation in hand."),
        dict(src="images/work/dsi-linkedin/christmas-team.webp", w=1600, h=1280, alt="The DSI team posing under a Christmas balloon arch in front of a wall of DSI logos",
             caption="The DSI team under a wall of DSI logos."),
        dict(src="images/work/dsi-linkedin/showroom-mixer.webp", w=1600, h=1066, alt="Guests at high top tables during an NM Spring Budget Workshop mixer in DSI's showroom",
             caption="An NM Spring Budget Workshop mixer in DSI's showroom."),
        dict(src="images/work/dsi-linkedin/showroom-overhead.webp", w=1200, h=800, alt="Overhead view of a crowded event in DSI's showroom, with printers and screens on display",
             caption="A packed event in DSI's showroom, seen from above."),
        dict(src="images/work/dsi-linkedin/street-food-institute.webp", w=1600, h=1200, alt="DSI team members in March to the Madness shirts posing with the Street Food Institute food truck crew",
             caption="DSI's team with the Street Food Institute food truck, in March to the Madness shirts."),
        dict(src="images/work/dsi-linkedin/game-night-mixer.webp", w=1600, h=1066, alt="Guests talking at tables during a crowded networking night",
             caption="A packed networking night."),
    ],
    summary=[
        "As DSI's Marketing Manager, Vince grew DSI's LinkedIn company page from under 200 followers to over 3K in three years, with no paid ads.",
        "These aren't just any followers. They're decision makers in DSI's target industries, the people who have a say in buying its products.",
        "Vince built the audience by hand with an outreach process he developed, and gave new followers a curated feed of real DSI people, customers and wins to land on.",
    ],
    body="""
<h2>The starting point</h2>
<p>When Vince took on <a href="https://www.dsinm.com" target="_blank" rel="noopener">DSI</a>'s LinkedIn as its Marketing Manager, the company page had under 200 followers. For a B2B office technology company, LinkedIn is where the buyers are, so a quiet page was a missed chance every day.</p>
<p>Three years later, <a href="https://www.linkedin.com/company/dsinm" target="_blank" rel="noopener">DSI's LinkedIn page</a> has over 3K followers. There were no paid ads behind it.</p>

<h2>Followers who matter</h2>
<p>A big number means little if the wrong people are behind it. The goal was never followers for their own sake. It was intentional followers: decision makers in DSI's target markets and industries, the people who have a real say in purchasing DSI's products.</p>
<p>That's the difference between an audience and a crowd. When DSI posts, it's landing in front of the people it actually wants to reach.</p>

<h2>How it grew</h2>
<p>Vince started by learning how LinkedIn really works: how the platform decides what people see, what earns engagement, how people interact there and what establishes credibility. Every platform has its own rules, and understanding them is half the work.</p>
<p>Then he built DSI's audience by hand, with a hands on outreach process he developed to reach the right people one at a time. It's slow, deliberate work, and it's the reason the followers are the right ones. The specifics stay in house.</p>

<h2>A place worth landing</h2>
<p>Growth only sticks if there's something worth following. Vince created posts that give new followers a curated, relevant space to land: DSI's story told through its real people, customers and wins, from ribbon cuttings and showroom events to the team itself.</p>
<p>Each post reaches beyond existing customers and shows who DSI is, how it serves and what it feels like to partner with it.</p>

<h2>Why it matters</h2>
<ul>
  <li><strong>Credibility.</strong> When prospects, partners or potential hires look DSI up, they find an active, authentic, values driven company.</li>
  <li><strong>Top of funnel.</strong> Every follower in a target industry is someone who knows DSI's name before a sales call ever happens.</li>
  <li><strong>Recruiting.</strong> A living page helps the right people picture themselves on the team.</li>
</ul>
<p>Building brand recognition is a long game. Three years of steady work turned a page with under 200 followers into a key channel for DSI.</p>
<p>Want a following built on the right people? <a href="/social-media-marketing">See our social media and content marketing services</a> or book a call below.</p>
""",
),
dict(
    slug="dsi-ai-lunch-learn",
    hero=dict(img="images/work/hero/dsi-ai-lunch-learn.webp", video="videos/hero/dsi-ai-lunch-learn.mp4"),
    client="DSI AI Lunch & Learn",
    title='DSI&rsquo;s AI Lunch &amp; Learn: a full room, <span class="script">no pitch</span>',
    plain_title="DSI's AI Lunch & Learn: a full room, no pitch",
    seo_title="B2B Lead Generation Event Case Study | DSI AI Lunch & Learn",
    description="How Vince filled DSI's showroom with about 50 Albuquerque business leaders by pairing a free AI Lunch & Learn with DSI's partner Christmas party.",
    service="social-media-marketing",
    date="2026-12-24",
    updated="2026-12-24",
    image="images/dsi-ai-lunch-learn-card.webp",
    image_alt="A packed DSI showroom watching an AI Lunch and Learn presentation on a big screen, beside DSI's Christmas Soirée and Mixer invite email",
    tags=["Lead Generation", "Event Strategy", "Email Marketing", "Partnerships", "PR"],
    videos=[],
    gallery_kicker="The day, start to finish",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/dsi-ai-lunch-learn/showroom-overhead.webp", w=1600, h=1200, alt="Overhead view of DSI's showroom filled with attendees at tables during the AI Lunch and Learn",
             caption="The showroom, booked to capacity for the AI Lunch & Learn."),
        dict(src="images/work/dsi-ai-lunch-learn/session-in-progress.webp", w=1600, h=1200, alt="Attendees watching the AI Lunch and Learn presentation on a large screen at the front of DSI's showroom",
             caption="The session in progress on DSI's own screens."),
        dict(src="images/work/dsi-ai-lunch-learn/christmas-soiree-mixer.webp", w=1000, h=1334, alt="Guests mingling under the Christmas Soirée graphic on a video wall at DSI's partner Christmas party",
             caption="The Christmas Soirée & Mixer that followed."),
        dict(src="images/work/dsi-ai-lunch-learn/raffle-printer-winner.webp", w=1000, h=1334, alt="Vince King with a raffle winner holding an Epson printer in front of a video wall",
             caption="Vince with a raffle winner and an Epson printer."),
    ],
    summary=[
        "As DSI's Marketing Manager, Vince brought WSI Web Enhancers' free monthly AI Lunch & Learn into DSI's showroom and timed it to lead straight into DSI's invite only partner Christmas party.",
        "Personalized email blasts from DSI's CRM, sent to its book of business and contacts from past events like NMTIE, booked the session to capacity with about 50 local business owners and managers.",
        "The goal was pressure free lead generation: new prospects in a room with DSI's team and its already happy customers. WSI's press release about the day was picked up by KRQE, AP News and many more outlets.",
    ],
    body="""
<h2>The idea</h2>
<p><a href="https://www.wsiwebenhancers.com/" target="_blank" rel="noopener">WSI Web Enhancers</a>, owned by Jukka Jumisko, hosts a free AI Lunch &amp; Learn every month. As <a href="https://www.dsinm.com" target="_blank" rel="noopener">DSI</a>'s Marketing Manager, Vince saw a chance to do more than host a room. He brought December's session to DSI's showroom in Albuquerque on December 9, 2026, and timed it to lead right into DSI's annual partner appreciation Christmas party, a VIP, invite only evening. Anyone who came to learn could stay and celebrate with DSI's employees and its current customers.</p>
<blockquote><p>"This is an example of how my DYAD mind works: facilitating organic, memorable interactions for symbiotic growth."</p><cite>Vince King</cite></blockquote>
<p>That's the DYAD approach in one event. Strategy and the human side aren't separate jobs. The fun was real, but it was also the plan.</p>

<h2>Lead generation without a pitch</h2>
<p>Vince's goal was pressure free lead generation for DSI's sales team, and positioning DSI as a credible technology expert in the Southwest. The strategy wasn't the party on its own. It was who ended up in the room together: new prospects, DSI's team and satisfied customers with raving reviews. In a room like that, conversations about products and services happen casually, and nobody has to be sold to.</p>
<p>The event ran on DSI's own technology, too. DSI's A/V video walls and interactive whiteboard screens were on display and used to run the session, so guests saw the products working instead of hearing about them.</p>

<h2>Filling the room</h2>
<figure class="inline-img"><video style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;border-radius:14px;background:#0a0a0a" controls muted playsinline preload="none" poster="/images/blog/email-marketing-dsi-invite-poster.webp" width="850" height="826" aria-label="Scrolling through DSI's invite email for its Christmas Soirée and Mixer and AI Lunch and Learn, from the header to the footer"><source src="/videos/blog/email-marketing-dsi-invite-scroll.mp4" type="video/mp4"></video><figcaption>The invite email, start to finish: the Christmas Soirée header, the RSVP and event details, then the AI Lunch &amp; Learn section.</figcaption></figure>
<p>Vince promoted the day with personalized email blasts from DSI's CRM, sent to DSI's book of business and to contacts gathered at past events such as NMTIE, on top of WSI's regular attendees. One email carried both invitations: the Christmas Soirée &amp; Mixer up top, with the RSVP button and event details close behind, and the Lunch &amp; Learn in its own section with the time, place and free admission typed out as text.</p>
<p>The greeting matched the reader. Partners were welcomed as partners, and education leaders who had stopped by DSI's booth at NMTIE 2026 were thanked for the visit.</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:28px 0 30px">
<figure style="margin:0"><img src="/images/work/dsi-ai-lunch-learn/email-invite-top.webp" alt="The top of the invite version for education leaders, thanking them for stopping by DSI's booth at NMTIE 2026" width="546" height="906" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 16px 40px rgba(0,0,0,.14)"><figcaption>The version for education leaders met at NMTIE.</figcaption></figure>
<figure style="margin:0"><img src="/images/work/dsi-ai-lunch-learn/email-lunch-learn.webp" alt="The AI Lunch and Learn section of the invite email, with event details, a Reserve My Seat button and a photo from a past session" width="546" height="906" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 16px 40px rgba(0,0,0,.14)"><figcaption>The AI Lunch &amp; Learn section.</figcaption></figure>
</div>
<p>The session booked to capacity, with about 50 local business owners and managers in DSI's showroom.</p>
<p>Want the playbook behind the email? Our post on <a href="/blog/email-marketing-basics-local-business">email marketing basics for local businesses</a> walks through it, and <a href="/blog/lead-generation-event-lessons">lead generation event lessons</a> covers the event side.</p>

<h2>The coverage</h2>
<p>WSI's outreach turned the day into a press release on EIN Presswire, "50 Albuquerque Business Leaders Pack DSI Showroom to See How Local Companies Use AI," published December 18, 2026. It ran on <a href="https://www.krqe.com/business/press-releases/ein-presswire/963510546/50-albuquerque-business-leaders-pack-dsi-showroom-to-see-how-local-companies-use-ai" target="_blank" rel="noopener">KRQE</a>, KTSM, <a href="https://apnews.com/press-release/ein-presswire-newsmatics/press-release-2f4a345c2502cdcc5f3df9d729130ecd" target="_blank" rel="noopener">AP News</a>, <a href="https://natlawreview.com/press-releases/50-albuquerque-business-leaders-pack-dsi-showroom-see-how-local-companies" target="_blank" rel="noopener">National Law Review</a>, The Albuquerque Times, The Santa Fe Tribune, New Mexico Ledger and more. Vince says 261 other outlets nationwide carried it too.</p>
<blockquote><p>"No hype. No 'someday.' Real businesses showing how AI is already saving them hours."</p><cite>Vince King, quoted in the release</cite></blockquote>

<h2>Why it worked</h2>
<ul>
  <li><strong>Collaboration over competition.</strong> WSI brought the content and its audience. DSI brought the room, the screens and its customers. Each side brought what the other needed.</li>
  <li><strong>Intentional timing.</strong> Ending the session as the party began gave people a reason to stay and keep talking.</li>
  <li><strong>The right people in one room.</strong> Prospects heard about DSI from its own happy customers, not from a sales deck.</li>
  <li><strong>A list built with permission.</strong> Contacts gathered from DSI's customers and past events meant one personalized email could reach the right people.</li>
</ul>
""",
),
dict(
    slug="southwest-llama-rescue",
    hero=dict(img="images/work/hero/southwest-llama-rescue.webp", video="videos/hero/southwest-llama-rescue.mp4", pos="70% 50%"),
    client="Southwest Llama Rescue",
    title='Southwest Llama Rescue: a hand drawn heart, <span class="script">kept</span>',
    plain_title="Southwest Llama Rescue: a hand drawn heart, kept",
    seo_title="Nonprofit Logo Design Case Study | Southwest Llama Rescue",
    description="How DYAD turned Southwest Llama Rescue's hand drawn llama sketch into a finished logo system: two layouts, three colorways, social icons and a use guide.",
    service="branding-logo-design",
    date="2026-12-24",
    updated="2026-12-24",
    image="images/southwest-llama-rescue-card.webp",
    image_alt="The rescue's original red pen sketch of two llamas inside a heart, beside the finished Southwest Llama Rescue logo in brown, teal and marigold",
    tags=["Logo Design", "Nonprofit", "Brand Identity", "Logo Use Guide"],
    before="images/work/southwest-llama-rescue/before-sketch.webp",
    before_label="The original sketch",
    after="images/work/southwest-llama-rescue/after-logo.webp",
    after_label="The finished logo",
    compare_alt="Southwest Llama Rescue llamas inside a heart",
    videos=[],
    gallery_kicker="Concept mockups from the proposal",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/southwest-llama-rescue/mockup-volunteer-shirt.webp", w=1275, h=1066, alt="Concept mockup of the Southwest Llama Rescue logo embroidered on the left chest of a tan work shirt",
             caption="Concept mockup: left chest embroidery on a volunteer work shirt."),
        dict(src="images/work/southwest-llama-rescue/mockup-ranch-gate.webp", w=1600, h=641, alt="Concept mockup of a deep teal Southwest Llama Rescue sign hung on a wooden ranch gate",
             caption="Concept mockup: a ranch gate sign."),
        dict(src="images/work/southwest-llama-rescue/mockup-pledge-gifts.webp", w=1206, h=830, alt="Concept mockup of a canvas tote, camp mug and sticker with the Southwest Llama Rescue logo",
             caption="Concept mockup: pledge drive gifts."),
        dict(src="images/work/southwest-llama-rescue/mockup-website-header.webp", w=1600, h=648, alt="Concept mockup of a website header with the longform Southwest Llama Rescue logo and the line Give a rescued llama a place to call home",
             caption="Concept mockup: a website header with the longform logo."),
        dict(src="images/work/southwest-llama-rescue/mockup-social-profile.webp", w=962, h=861, alt="Concept mockup of a social media profile using the marigold Southwest Llama Rescue profile picture",
             caption="Concept mockup: a social profile with the marigold profile picture."),
        dict(src="images/work/southwest-llama-rescue/mockup-business-cards.webp", w=1185, h=843, alt="Concept mockup of Southwest Llama Rescue business cards on a sandy background",
             caption="Concept mockup: business cards, shown with an earlier version of the type."),
    ],
    summary=[
        "Southwest Llama Rescue, a New Mexico based nonprofit, came to DYAD through Market Max Ventures with a hand drawn logo its team already loved.",
        "Vince kept the drawing's heart and the details the team cared about, and built a finished system around it: stacked and longform layouts in full color, Adobe brown and cream.",
        "The handoff included two circle safe social profile pictures and a one page use guide volunteers can follow on their own.",
    ],
    body="""
<h2>The ask</h2>
<p><a href="https://www.marketmaxventures.com/" target="_blank" rel="noopener">Market Max Ventures</a> brought Vince in to design a logo for one of its clients, <a href="https://www.southwestllamarescue.net/" target="_blank" rel="noopener">Southwest Llama Rescue</a>. The brief described a New Mexico based nonprofit whose volunteers help owners who need to surrender llamas or alpacas, arrange foster care and transport, and find the animals good homes. Some need lifelong care.</p>
<p>The rescue already had a logo someone had drawn by hand: a standing llama reaching for a sprig while a younger llama rests beside it, with three pen lines wrapped around them in the shape of a heart. They didn't want it replaced. They wanted people to recognize that same drawing on a ranch gate or next to a comment on their phone. For a group that runs on volunteers, a logo the volunteers can use themselves mattered as much as the artwork.</p>

<h2>Keeping what the team loved</h2>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/sketch-and-tail.webp" alt="The rescue's original red pen sketch of two llamas inside a heart, beside a close up of the adult llama's tail with its outline traced in green" width="1600" height="800" loading="lazy" decoding="async"><figcaption>The original sketch, and the close up the team sent with the tail outlined.</figcaption></figure>
<p>The rescue cared about the small marks in the llamas' fleece and the way the adult's tail curved against its body. The team even sent a close up with the tail traced. Vince treated that outline as an anatomy note, the kind of detail that disappears easily when a sketch gets cleaned up, and carried the gesture of the original pen strokes into the finished mark.</p>

<h2>Finding a layout for the drawing</h2>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/name-studies.webp" alt="Two early studies: the rescue name arched over the heart, and the name split around it like a seal" width="1600" height="800" loading="lazy" decoding="async"><figcaption>Early studies: the name arched over the heart, and split around it like a seal.</figcaption></figure>
<p>Vince explored the full name arched over the heart, divided around it like a seal, and placed beside or beneath the illustration. He also tried the opposite approach to scale: a close up of the adult touching its nose to the young llama's forehead, with the open space between their necks forming a heart. That study showed how far the symbol could be simplified. The final files kept the full body pair and their hand drawn heart.</p>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/nuzzle-study.webp" alt="Alternate concept page titled The heart in your original sketch, with the adult llama nuzzling the young llama so the space between their necks forms a heart" width="1600" height="1236" loading="lazy" decoding="async"><figcaption>An alternate concept study: the nuzzle, simplified down to a one ink emblem.</figcaption></figure>

<h2>Two layouts, one drawing</h2>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/final-logos.webp" alt="The finished stacked Southwest Llama Rescue logo and the longform logo, both in full color" width="1600" height="800" loading="lazy" decoding="async"><figcaption>The finished stacked and longform logos in full color.</figcaption></figure>
<p>In the longform logo, the illustration sits beside the name, giving the script "Southwest" room to stretch across a letterhead or an email signature. In the stacked logo, the name sits beneath the animals, with "LLAMA RESCUE" following a shallow curve at the base. Gresley Script and Marcellus were the type references: the script brings the personality, and the measured capitals say clearly what the organization is.</p>

<h2>Color, contrast and the circle crop</h2>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/color-explorations.webp" alt="Color studies of the Southwest Llama Rescue logo in six colorways, including Adobe and Turquoise, River Turquoise, Mesa Earth, Juniper and Stone, Marigold on Adobe and Moonrise on Teal" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Color studies built from the rescue's own palette.</figcaption></figure>
<p>Adobe brown holds the fine marks in the fleece. Deep teal carries the script, and marigold picks out the sprig and the rescue name. Alongside the full color artwork, Vince prepared single color Adobe and Cream versions so the team can choose the right one for light or dark surfaces.</p>
<p>Social profile pictures get cropped into a circle, so the stacked logo was centered in its own square with room to spare. Vince recommended the marigold background as a consistent cue supporters can spot in a feed.</p>
<figure class="inline-img"><img src="/images/work/southwest-llama-rescue/social-profiles.webp" alt="Two square social profile pictures: the stacked logo on marigold, and the full color logo on white" width="1600" height="800" loading="lazy" decoding="async"><figcaption>The two ready to upload profile pictures. Marigold is the recommended one.</figcaption></figure>

<h2>A handoff volunteers can actually use</h2>
<p>The final set included two logo layouts, three color treatments for each, and two ready framed social profile pictures. A one page guide shows volunteers which file to choose, when to send vector artwork to a vendor, and how to match the brand colors, so nobody has to email a designer to make a flyer.</p>
<figure class="inline-img tall"><img src="/images/work/southwest-llama-rescue/logo-use-guide.webp" alt="The one page Southwest Llama Rescue logo use guide covering logo layouts, social profile pictures, PNG versus SVG files and brand colors" width="1236" height="1600" loading="lazy" decoding="async"><figcaption>The one page logo use guide.</figcaption></figure>
<p>Project records show the design work, from the first look at the sketch to the final use guide, across four days in December 2026. The proposal also showed how the identity could look on a volunteer shirt, pledge drive gifts, a ranch gate sign, a website, business cards and an email signature. Those are concept mockups, shown below and labeled as such.</p>

<h2>What the client said</h2>
<blockquote><p>"We commissioned Vincent for a logo design on a project, and he really delivered. Not only was he able to get us what we asked for in a very short timeframe but the work was outstanding. He truly went above and beyond for us!"</p><cite>Andrew Whitehurst, Co-Founder, Market Max Ventures</cite></blockquote>
<p>For Vince, the detail that best sums up the project is still the adult llama's tail. The rescue knew exactly how it should look, and the finished identity gives that same drawing a home on everything from a profile picture to a gate sign.</p>
""",
),
dict(
    slug="alpha-primate",
    hero=dict(img="images/work/hero/alpha-primate.webp", video="videos/hero/alpha-primate.mp4", pos="60% 40%"),
    client="Alpha Primate Ent.",
    title='Alpha Primate Ent.: album art that <span class="script">keeps giving</span>',
    plain_title="Alpha Primate Ent.: album art that keeps giving",
    seo_title="Album Cover Art & 3D Characters Case Study | Alpha Primate",
    description="How DYAD turned four Albuquerque hip hop artists into rigged 3D characters for Alpha Primate Ent.'s album covers, stage visuals and social content.",
    service="video-photo-production",
    date="2026-12-24",
    updated="2026-12-24",
    image="images/alpha-primate-card.webp",
    image_alt="The Risk and B+ Life album covers for Alpha Primate Ent. side by side, featuring 3D characters of the label's artists",
    tags=["Album Art", "3D Characters", "Motion Graphics", "Stage Visuals"],
    videos=[
        dict(kind="film", src="videos/alpha-primate-live-logo.mp4", poster="images/work/alpha-primate/live-logo-poster.webp", w=720, h=404,
             label="The Alpha Primate 3D logo projected on the stage screens during a live show"),
        dict(kind="tall", src="videos/alpha-primate-truth-visualizer.mp4", poster="images/work/alpha-primate/truth-visualizer-poster.webp", w=720, h=1280,
             label="The T.R.U.T.H. looping visualizer, built around a 3D model of TRUTH's necklace"),
    ],
    gallery_kicker="From real life to 3D",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/alpha-primate/ciryus-photo-to-3d.webp", w=1288, h=800, alt="Reference photo of Ciryus The Modern Marvel in face paint and a red hat beside his 3D character",
             caption="Ciryus The Modern Marvel: reference photo and 3D character."),
        dict(src="images/work/alpha-primate/jdot-photo-to-3d.webp", w=1288, h=800, alt="Reference photo of J-Dot in a Spurs jersey on stage beside his 3D character",
             caption="J-Dot: reference photo and 3D character."),
        dict(src="images/work/alpha-primate/semaj-photo-to-3d.webp", w=1288, h=800, alt="Reference photo of Semaj The Monsta beside his 3D character",
             caption="Semaj The Monsta: reference photo and 3D character."),
        dict(src="images/work/alpha-primate/truth-photo-to-3d.webp", w=1288, h=800, alt="Reference photo of TRUTH in a green hoodie and sunglasses beside his seated 3D character",
             caption="TRUTH: reference photo and 3D character."),
        dict(src="images/work/alpha-primate/paper-photo-to-cover.webp", w=1288, h=800, alt="A crumpled sheet of notebook paper on a wood floor beside the wrinkled red paper texture of the B+ Life background",
             caption="The crumpled notebook paper Vince photographed, and the wrinkled texture it gave the B+ Life background."),
        dict(src="images/work/alpha-primate/pendant-photo-to-cover.webp", w=1288, h=800, alt="The Alpha Primate Entertainment pendant on a chain beside the gorilla's matching medallion on the B+ Life cover",
             caption="The Alpha Primate pendant, and the gorilla's medallion on the B+ Life cover."),
    ],
    summary=[
        "Two album covers for Albuquerque hip hop label Alpha Primate Ent.: \"B+ Life\" and \"Risk\".",
        "Vince photographed the artists and turned them into rigged 3D characters he can pose for covers and animate for social media, YouTube and the stage.",
        "The label's rotating 3D logo, now projected at their shows, was turned around in minutes.",
    ],
    body="""
<h2>The ask</h2>
<p>Eduardo "Eddie" Carreon owns <a href="https://alphaprimateent.com/alpha-primate-ent" target="_blank" rel="noopener">Alpha Primate Ent.</a>, a hip hop record label in Albuquerque. He reached out to DYAD for graphic design: covers for two of the label's latest album releases, "B+ Life" and "Risk".</p>
<p>A lot of the label's peers and competition use AI prompts for their record designs. Alpha Primate's covers went a different way: built around the real artists, by a local artist and graphic designer.</p>

<h2>Starting with the real artists</h2>
<p>Vince went to one of the label's shows with his camera to catch the artists in action, and photographed each of them live. Those photos became rigged 3D characters of Ciryus The Modern Marvel, J-Dot, Semaj The Monsta and TRUTH.</p>
<p>A rigged character is a 3D model with a skeleton inside, so it can be posed and animated like a digital puppet. That's what made the covers possible, and it's why the project keeps paying off long after release day.</p>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:28px 0 30px">
<figure style="margin:0"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/ciryus-3d-poster.webp" width="640" height="800" aria-label="Ciryus The Modern Marvel's 3D character in motion" style="display:block;width:100%;height:auto;border-radius:14px;background:#0a0a0a"><source src="/videos/alpha-primate-ciryus-3d.mp4" type="video/mp4"></video><figcaption>Ciryus The Modern Marvel</figcaption></figure>
<figure style="margin:0"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/jdot-3d-poster.webp" width="640" height="800" aria-label="J-Dot's 3D character in motion" style="display:block;width:100%;height:auto;border-radius:14px;background:#0a0a0a"><source src="/videos/alpha-primate-jdot-3d.mp4" type="video/mp4"></video><figcaption>J-Dot</figcaption></figure>
<figure style="margin:0"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/truth-3d-poster.webp" width="640" height="800" aria-label="TRUTH's 3D character posed seated" style="display:block;width:100%;height:auto;border-radius:14px;background:#0a0a0a"><source src="/videos/alpha-primate-truth-3d.mp4" type="video/mp4"></video><figcaption>TRUTH</figcaption></figure>
</div>

<h2>Building the covers</h2>
<p>With the characters rigged, Vince posed each artist for the scene and built the rest in 3D: a model of the label's mascot, a gorilla wearing the Alpha Primate chain, plus additional 3D assets to fill out each scene. Then he brought everything into Photoshop to finish it by hand, with alpha channels, shadows, placed objects, type and graphic assets.</p>

<figure class="inline-img"><img src="/images/work/alpha-primate/covers.webp" alt="The Risk album cover with Ciryus on a tightrope over a downtown street, next to the B+ Life cover with three artists around a gorilla in an Alpha Primate chain" width="1600" height="800" loading="lazy" decoding="async"><figcaption>"Risk" (left) and "B+ Life" (right).</figcaption></figure>

<h2>The thinking behind the covers</h2>
<p>Professional album art is more than placing objects, or a literal picture of the title. Every choice on these two covers carries meaning.</p>
<h3>B+ Life</h3>
<p>Discarded youth are always told they're not enough: a B+, even when they try their hardest. Alpha Primate resonates with that feeling, but there's a deeper knowing beneath the public scrutiny. You are enough. B+ Life is a movement of misfits who wear that grade with pride, with no interest in chasing society's A+.</p>
<p>Take the failing grade, the F, out of LIFE and you're left with LI*E. Society's grade is a lie. We all exist within a spectrum of made up societal expectations, a made up simulation, like a video game. That's why the artists appear as 3D characters, built from photos shot live at one of their shows. Ciryus, Jdot Da Maniac and Semaj The Monsta gather around the gorilla.</p>
<p>Even the background carries the idea. Its wrinkled texture came from a sheet of paper Vince crumpled up and photographed. Crumpled paper stands for the discarded and the counted out: the ideas tossed away during homework assignments because they didn't seem good enough for the mold of the classroom or the assignment.</p>
<h3>Risk</h3>
<p>A thinly strung tightrope emerges from the cityscape of downtown Albuquerque, and Ciryus The Modern Marvel balances along it into a blank abyss, with J-Dot crouched behind him.</p>
<p>The cityscape is monotone, a nod to the known parts of our lives and the monotony of the routine we find ourselves in if we don't risk the leap into the unknown: growth, development, vulnerability and evolution. On the abyss side, the cover is half light and half dark, for the uncertainty, the positive and the negative, of bravely taking a leap of faith into the unknown.</p>

<h2>A gift that keeps giving</h2>
<p>Because the characters are rigged, they don't stop at the cover. The same models power animations for the label's social media and YouTube, projected visualizer loops for their live performances, and new social animations whenever the label needs them. Vince calls it a gift that keeps giving: it lets Alpha Primate build well beyond the record cover.</p>
<p>The vertical T.R.U.T.H. loop at the top of this page is one of them, a visualizer built around a 3D model of TRUTH's necklace.</p>

<h2>A 3D logo for the stage</h2>
<p>Vince also turned the Alpha Primate logo into a rotating 3D animation, with a turnaround of minutes. The label now projects it on the stage screens in front of their audience during their hip hop performances.</p>
<figure style="margin:26px auto 30px;max-width:320px"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/3d-logo-poster.webp" width="440" height="440" aria-label="The rotating 3D Alpha Primate logo" style="display:block;width:100%;height:auto;border-radius:14px;background:#fff;box-shadow:0 16px 40px rgba(0,0,0,.14)"><source src="/videos/alpha-primate-3d-logo.mp4" type="video/mp4"></video><figcaption style="text-align:center">The rotating 3D logo.</figcaption></figure>

<h2>Why a local artist instead of a prompt</h2>
<ul>
<li><strong>It's really them.</strong> The covers start from photos of the actual artists, not a prompted look-alike.</li>
<li><strong>The work keeps working.</strong> The same characters, mascot and scenes are ready for social posts, YouTube and the stage.</li>
<li><strong>Someone who was in the room.</strong> The art comes from a local designer who watched them perform.</li>
</ul>

<h2>Desert Mirage Textile: knowing where a logo will live</h2>
<p>Eddie also owns <a href="https://www.instagram.com/desert_mirage_textile/" target="_blank" rel="noopener">Desert Mirage Textile</a>, a textile printing company. He sent Vince an AI generated logo and asked if he could animate it.</p>
<p>The animation itself was the easy part. The value was knowing where Eddie would show his logo, on social media and YouTube. Vince delivered the animated logo in a matter of minutes, in the right dimensions for each use, with instructions for when to use each version.</p>
<div style="display:grid;grid-template-columns:.8fr .5625fr;gap:14px;align-items:end;margin:28px 0 30px">
<figure style="margin:0"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/dm45-poster.webp" width="640" height="800" aria-label="The Desert Mirage Textile logo animation in a 4:5 feed format" style="display:block;width:100%;height:auto;border-radius:14px;background:#0a0a0a"><source src="/videos/desert-mirage-logo-4x5.mp4" type="video/mp4"></video><figcaption>4:5 for the feed</figcaption></figure>
<figure style="margin:0"><video muted loop playsinline preload="none" data-autoplay poster="/images/work/alpha-primate/dm916-poster.webp" width="540" height="960" aria-label="The Desert Mirage Textile logo animation in a 9:16 vertical format" style="display:block;width:100%;height:auto;border-radius:14px;background:#0a0a0a"><source src="/videos/desert-mirage-logo-9x16.mp4" type="video/mp4"></video><figcaption>9:16 for vertical video</figcaption></figure>
</div>
<p>Just as important was what Vince didn't sell. Desert Mirage does textile printing, not embroidery, so there was no pitch to vectorize the logo for embroidery he'd never use. Eddie wants to wear his logo in a way that shows customers what he can do, and the work was built around that.</p>
<p>That's the value of working with an ethical, non-pushy owner of a business: not a sales rep and not a design pusher, but a trained and tenured digital marketing professional who builds around what your business actually needs.</p>

<h2>What he said</h2>
<blockquote><p>&ldquo;Vince is amazing! I can’t tell you how much I go to this guys for graphic because he came bring ideas to life! Amazing person as well he nice and over all very pleasant ti talk to! I wouldn’t go ai anymore because this guy this already a machine and creates flawless content! Please from someone who owns two business I don’t think i will ever go back to regular designers again!&rdquo;</p><cite>Eduardo Carreon, owner of Alpha Primate Ent. and Desert Mirage Textile</cite></blockquote>
<p>Need album art, stage visuals or content that keeps working after launch? <a href="/video-photo-production">See our video and photo production services</a> or book a call below.</p>
""",
),
dict(
    slug="dsi-nmtie-2026",
    hero=dict(img="images/work/hero/dsi-nmtie-2026.webp", video="videos/hero/dsi-nmtie-2026.mp4", pos="60% 50%"),
    client="DSI at NMTIE 2026",
    title='DSI at NMTIE 2026: a high school gym you could <span class="script">walk into</span>',
    plain_title="DSI at NMTIE 2026: a high school gym you could walk into",
    seo_title="Immersive LED Trade Show Booth Case Study | DSI at NMTIE",
    description="How Vince led DSI's NMTIE 2026 booth: vendor sponsors, logistics, power planning and a walk-in LED gym built in 3 days for $15, from planning to tear down.",
    service="video-photo-production",
    date="2026-12-02",
    updated="2026-12-02",
    image="images/dsi-nmtie-card.webp",
    image_alt="Attendees at the DSI booth at NMTIE 2026, in front of a walk-in LED room showing a 3D high school gym on its walls and floor",
    tags=["Immersive Media", "3D Animation", "Event Strategy", "Digital Signage"],
    videos=[
        dict(kind="tall", inline=True, src="videos/dsi-nmtie-immersion-edit.mp4", poster="images/work/dsi-nmtie/edit-poster.webp", w=720, h=900,
             label="Immersion doesn't start with content: the DSI NMTIE 2026 booth from planning to tear down",
             caption="The whole project in 73 seconds, from the floor plan to tear down."),
        dict(kind="film", src="videos/dsi-nmtie-led-gym.mp4", poster="images/work/dsi-nmtie/led-gym-poster.webp", w=1280, h=720,
             label="The 3D gym running on the walk-in LED room at NMTIE 2026"),
        dict(kind="tall", src="videos/dsi-nmtie-mapping-test.mp4", poster="images/work/dsi-nmtie/mapping-test-poster.webp", w=540, h=960,
             label="A numbered test pattern lining up every LED panel on the walls and floor"),
        dict(kind="film", src="videos/dsi-nmtie-flythrough.mp4", poster="images/work/dsi-nmtie/flythrough-poster.webp", w=1248, h=528,
             label="The rendered gym flythrough before it was mapped onto the LED room"),
        dict(kind="tall", src="videos/dsi-nmtie-led-poster.mp4", poster="images/work/dsi-nmtie/led-poster-poster.webp", w=416, h=1248,
             label="LED poster content with 3D product models turning in front of the headline"),
    ],
    gallery_kicker="Behind the booth",
    gallery=[
        dict(src="images/work/dsi-nmtie/floor-plan.webp", w=1600, h=1106, alt="To-scale floor plan of DSI booths 55 to 57 at NMTIE 2026 with every device numbered and an electrical power key",
             caption="The to-scale floor plan: every device numbered, with its power draw in the key."),
        dict(src="images/work/dsi-nmtie/vendor-email.webp", w=700, h=980, alt="The top of DSI's NMTIE 2026 vendor email: Showcase your tech at New Mexico's biggest EdTech Expo 2026",
             caption="The vendor email that kicked off sponsorships, with event details and FAQs."),
        dict(src="images/work/dsi-nmtie/team.webp", w=1400, h=1050, alt="Three members of the build team standing inside the dark LED room before it was switched on",
             caption="The LED room built and waiting to be mapped."),
        dict(src="images/work/dsi-nmtie/printer-3d-model.webp", w=700, h=900, alt="3D model of a Konica Minolta multifunction printer made from photos of the real machine",
             caption="A 3D model made from photos of the real printer, used in the LED poster content."),
        dict(src="images/work/dsi-nmtie/gym-wide.webp", w=1400, h=1050, alt="The 3D high school gym stitched across the LED room's two walls and floor",
             caption="Two walls and a floor, one continuous gym."),
        dict(src="images/work/dsi-nmtie/printer-on-floor.webp", w=900, h=1200, alt="A Konica Minolta bizhub printer and a stand-mounted touchscreen on the LED floor",
             caption="Product demos staged right on the court."),
        dict(src="images/work/dsi-nmtie/crowd.webp", w=1400, h=1050, alt="A busy expo floor at the DSI booth with interactive whiteboards and an LED poster",
             caption="Expo day at booths 55 to 57."),
        dict(src="images/work/dsi-nmtie/opening-remarks.webp", w=900, h=1200, alt="Vince and DSI's lead sales executive delivering the DSI introduction on the NMTIE stage",
             caption="Opening the show with DSI's lead sales executive."),
    ],
    summary=[
        "As DSI's Marketing Manager, Vince led DSI's three-booth showcase at NMTIE 2026, New Mexico's largest annual EdTech expo.",
        "He funded it with trades and vendor sponsorships, planned power for every device and built a walk-in LED gym, 10 ft tall with an LED floor.",
        "He built the 3D gym content himself in 3 days for $15, using about 2 hours of hands-on time and an AI-assisted render farm.",
    ],
    body="""
<h2>The project</h2>
<p>NMTIE (New Mexico Technology in Education) brings K-12 and higher education technology leaders from across the state to Isleta Resort &amp; Casino in Albuquerque. <a href="https://www.dsinm.com" target="_blank" rel="noopener">DSI</a> (Document Solutions, Inc.) took three booths at the exhibit entry for NMTIE 2026, November 11 to 13.</p>
<p>As DSI's Marketing Manager, Vince led the whole thing: registration, funding, vendors, logistics, content, the booth build, the show itself and the breakdown. The goal was a booth built to be unlike anything else on the expo floor.</p>
[[reel]]
<h2>Immersion doesn't start with content</h2>
<p>The walk-in LED gym is what people remember. Getting there took a long list of decisions most visitors never see.</p>

<h3>Funding: trades, sponsors and exclusivity</h3>
<ul>
<li><strong>Trades.</strong> Vince traded DSI services to the conference, including digital signage and content creation, printing and printer rental on site, and reprographics before the event, in exchange for lower registration fees.</li>
<li><strong>Sponsors.</strong> He recruited manufacturers from across the country to support the product demos and sponsor part of the registration, and presented the value of joining in a branded, personalized vendor email.</li>
<li><strong>Exclusivity.</strong> Each vendor got a top-tier interactive display for their products and was the only manufacturer of its product type at the booth, so nobody was competing with the brand next to them.</li>
<li><strong>Extra value.</strong> He worked with the conference coordinators so top sponsors could host hour-long breakout workshops with attendees, and made sure every vendor got drink tickets after the show as a thank you.</li>
</ul>

<h3>Planning: a floor plan with the power math done</h3>
<p>Before anything shipped, Vince drew a to-scale floor plan of the 30 ft booth with every device numbered, from the LED room to the interactive whiteboards, printers, copiers, phones and LED posters, plus the power each one draws. That included extra outlets so every vendor could charge a laptop. He also coordinated transport for all of the hardware and supplied DSI branding and amenities for the vendors.</p>

<h3>The build: an LED room with an LED floor</h3>
<p>Working with the LED vendor, Vince planned a walk-in LED room 10 ft tall, 14 ft wide and 8 ft deep, with an 8 by 14 ft LED video floor. He led the DSI team through the build, then planned product placement and the content on every screen in the booth: LED posters, mobile tablet displays and interactive whiteboards. He came early and stayed late on all three days of build, expo and breakdown.</p>

<h2>The content: a 3D gym you could walk into</h2>
<p>For the LED room, Vince built an immersive 3D high school gym and pre-mapped it to that exact rig. The perspective is warped separately for each wall and the floor, and the three views are stitched together so someone standing inside feels like they're flying through the gym. Numbered test patterns lined up every panel before the real content went on.</p>
<p>Vince estimates custom immersive content like this usually runs thousands of dollars and takes about a month. He built it in 3 days for $15, drawing on his background in immersive media, 3D animation and AI tools. He spent about 2 hours setting up the scene and the camera path, then set up an AI-assisted render farm with a progress bar that worked through the weekend while the team was home with their families.</p>

<h3>LED posters with products that pop off the screen</h3>
<p>The LED posters ran anamorphic content: 3D renders of the vendors' products floating and spinning in front of the text. Many manufacturers don't give dealers 3D models of their products, so Vince walked down to DSI's warehouse, photographed the real machines and turned the photos into 3D models in minutes.</p>

<h2>At the show</h2>
<p>Vince stood with DSI's lead sales executive to deliver DSI's introduction at the opening ceremony. He came up with the breakout workshop topics and how to deliver them, then sat in on the workshops to keep the conversation moving, asking questions and answering some of the audience's.</p>
<p>Immersive experiences take more than great content. They take planning, funding, communication, logistics, setup, facilitation, tear down and everything in between. We shared the full checklist in <a href="/blog/plan-immersive-booth-experience">how to plan an immersive booth experience</a>.</p>
<p>Want an experience people step into, not just walk past? <a href="/video-photo-production">See our video and immersive production services</a> or book a call below.</p>
""",
),
dict(
    slug="gorman-industries",
    hero=dict(img="images/work/hero/gorman-industries.webp", video="videos/hero/gorman-industries.mp4"),
    client="Gorman Industries",
    title='Gorman Industries: 75 years, <span class="script">realigned</span>',
    plain_title="Gorman Industries: 75 years, realigned",
    seo_title="Gorman Industries Rebrand Case Study | DYAD Marketects",
    description="How DYAD Marketects realigned Gorman Industries, an Albuquerque HVAC supplier since 1950, with a refined logo, brand standards guide and a new website design.",
    service="branding-logo-design",
    date="2026-11-02",
    updated="2026-12-03",
    image="images/gorman-website-card.webp",
    image_alt="The refined Gorman Industries logo and website design for the Albuquerque HVAC supplier",
    tags=["Rebrand", "Logo Refinement", "Brand Standards", "Website Design"],
    before="images/work/gorman/before-logo.webp",
    before_label="The original logo",
    after="images/work/gorman/after-logo.webp",
    after_label="The realigned logo",
    compare_alt="Gorman Industries logo",
    videos=[],
    gallery_kicker="Before DYAD, then the brand standards",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/gorman/before-website-footer.webp", w=1600, h=900, alt="The lower half of Gorman Industries' old homepage, with rebate notices, a blue attention contractors box and a Like Us on Facebook banner",
             caption="Before: the bottom of the old homepage, packed with notices, links and banners."),
        dict(src="images/work/gorman/before-sheet-metal.webp", w=1600, h=900, alt="Gorman Industries' old sheet metal page with the chrome logo, tab navigation and side by side ductwork photos",
             caption="Before: the old sheet metal page, with the chrome logo and tab navigation used across the site."),
        dict(src="images/work/gorman/concept.webp", w=1600, h=900, alt="Gorman Industries logo concept board showing the G.I. ductwork mark, the sun for heating, the mountain line for cooling and the italic wordmark",
             caption="The concept: an italic wordmark for airflow, a G.I. mark built like ductwork, the sun for heating and the mountains for cooling."),
        dict(src="images/work/gorman/palette.webp", w=1600, h=900, alt="Gorman Industries color palette: Heated red, Cooled cyan, Trusted navy, Clean white and Equipped amber",
             caption="Five colors, each named for what Gorman stands for: Heated, Cooled, Trusted, Clean and Equipped."),
        dict(src="images/work/gorman/business-cards.webp", w=1600, h=900, alt="Gorman Industries business cards with the new logo",
             caption="Business cards from the applications section of the standards."),
        dict(src="images/work/gorman/apparel.webp", w=1600, h=900, alt="Gorman Industries email signature, cap and polo shirt with the new logo",
             caption="Email signature, cap and polo, so the brand looks the same in the inbox and at the counter."),
        dict(src="images/work/gorman/signage.webp", w=1600, h=900, alt="Gorman Industries building sign, wall logo, truck door and wayfinding signs with the new logo",
             caption="Signage, wayfinding and vehicle applications."),
        dict(src="images/work/gorman/website.webp", w=1600, h=900, alt="The top of the new Gorman Industries homepage design: locally owned HVAC supplier for 75 years",
             caption="The homepage design, built for ease of use and new business."),
    ],
    summary=[
        "Gorman Industries has supplied New Mexico HVAC professionals since 1950. The goal was realignment, not reinvention.",
        "DYAD ran a brand and competitor assessment, refined the logo and documented everything in a brand standards guide.",
        "The new website design was planned around two goals: ease of use and driving new business.",
    ],
    body="""
<h2>The client</h2>
<p><a href="https://www.gormanindustries.com" target="_blank" rel="noopener">Gorman Industries</a> is an HVAC supplier in Albuquerque, New Mexico. Since 1950 it has built a trusted reputation through knowledgeable service, strong relationships and dependable support for the state's HVAC professionals.</p>
<p>That trust was the asset to protect. Customers already knew Gorman. The brand just didn't look as professional and consistent as the company actually is.</p>

<h2>Where Gorman started</h2>
<p>Before DYAD came in, Gorman's website was a narrow, fixed-width page with a chrome-effect logo, a row of small tab buttons and a homepage stacked with sale notices, rebate links and announcements, some dating back to 2018. Everything a contractor needed was in there somewhere. It just took digging, and none of it looked like a supplier with 75 years of know-how.</p>

<h2>Realign, not rebrand</h2>
<p>We started with a brand and competitor assessment to see what was working, what was holding the brand back and how it compared to the market. The answer wasn't a new company identity. It was an optimization of the one Gorman already had, so its digital and physical presence could keep up with the next generation of growth while staying true to 75 years of history.</p>
<p>If you're weighing the same decision, we wrote a whole post on it: <a href="/blog/rebrand-or-refresh-logo-albuquerque">should you rebrand or refresh your logo</a>.</p>

<h2>A logo with HVAC built in</h2>
<p>Every part of the refined logo means something to the people who buy from Gorman:</p>
<ul>
<li><strong>Italic type and angles</strong> suggest airflow and movement.</li>
<li><strong>The G.I. mark</strong> is drawn like ductwork.</li>
<li><strong>The sun</strong> stands for heating, and it ties the brand to New Mexico.</li>
<li><strong>The mountain line</strong> stands for cooling and elevation.</li>
<li><strong>Est. 1950</strong> keeps the legacy front and center.</li>
</ul>
<p>The system comes in a full logo, a submark, a longform version, a stacked version and a watermark, so it works everywhere from a truck door to a favicon.</p>

<h2>Brand standards the whole team can use</h2>
<p>We documented it all in a brand standards guide. It covers the typography (Franklin Gothic, chosen for its dependable, hardworking character), a five color palette named Heated, Cooled, Trusted, Clean and Equipped, and real applications: email signatures, apparel, invoices and stationery, business cards, signage and vehicles. <a href="/immerse/gorman-rebrand-standards.pdf" target="_blank" rel="noopener">See the full brand standards guide</a>.</p>

<h2>A website built to work</h2>
<p>The website strategy came down to two words: ease of use, and new business. The homepage design leads with Gorman's story as a locally owned HVAC supplier, then gets contractors straight to what they need, from equipment categories to quotes and contact.</p>
[[compare before="images/work/gorman/before-website.webp" after="images/work/gorman/website.webp" alt="The top of the Gorman Industries homepage" caption="The Gorman Industries homepage before DYAD, and the new homepage design. Drag to compare." before_label="Before DYAD" after_label="New design"]]

<h2>What they said</h2>
<blockquote><p>&ldquo;The rollout of the new logo to our employees went really well. Everyone loves it!!&rdquo;</p><cite>Gorman Industries, Albuquerque, NM</cite></blockquote>
<p>Have a brand with real history that needs to look as good as it is? <a href="/branding-logo-design">See our branding and logo design services</a> or book a call below.</p>
""",
),
dict(
    slug="chesterton-academy",
    hero=dict(img="images/work/hero/chesterton-academy.webp", video="videos/hero/chesterton-academy.mp4", pos="60% 45%"),
    client="Chesterton Academy of Albuquerque",
    title='Chesterton Academy: a brand film in <span class="script">two weeks</span>',
    plain_title="Chesterton Academy: a brand film in two weeks",
    seo_title="Chesterton Academy Brand Film Case Study | DYAD Marketects",
    description="How DYAD Marketects produced a five minute brand film for Chesterton Academy of Albuquerque in two weeks, built for fundraising, social, web and onboarding.",
    service="video-photo-production",
    date="2026-11-02",
    updated="2026-11-02",
    image="images/chesterton-card.webp",
    image_alt="Behind the scenes still from the Chesterton Academy of Albuquerque brand film shoot: students in uniform singing in a choir room",
    tags=["Brand Film", "Video Production", "Post-Production"],
    videos=[
        dict(kind="tall", src="immerse/chesterton-brand-film.mp4", poster="images/work/chesterton/film-poster.webp", w=720, h=900,
             label="A short highlight from the Chesterton Academy of Albuquerque brand film"),
    ],
    gallery_kicker="On set",
    gallery=[
        dict(src="images/work/chesterton/shoot.webp", w=700, h=875, alt="Students in uniform singing in a choir room during the Chesterton Academy brand film shoot",
             caption="Behind the scenes on the shoot."),
    ],
    summary=[
        "One five minute brand film for Chesterton Academy of Albuquerque, produced in two weeks.",
        "It was built from the start for reuse across fundraising, social media, the website and onboarding.",
        "No in-house marketing team required.",
    ],
    body="""
<h2>The client</h2>
<p><a href="https://www.chestertonabq.com/" target="_blank" rel="noopener">Chesterton Academy of Albuquerque</a> is a school in Albuquerque, New Mexico. Like a lot of schools and nonprofits, it has a great story to tell and no in-house marketing team to tell it.</p>

<h2>The ask</h2>
<p>One film that could do a lot of jobs. It needed to work at a fundraising event, on social media, on the website and in onboarding for new families, without making a separate video for each.</p>

<h2>What we made</h2>
<p>DYAD produced a five minute brand film in two weeks. The full length carries the whole story for events and the website, and it was planned from the start so shorter pieces could be pulled out for social media and other channels. The highlight above is one of those shorter cuts.</p>
<p>The film lets the school speak for itself: the people, the students, the building and the art inside it, set against Albuquerque itself.</p>

<h2>Why one film works harder than five</h2>
<p>A single well planned film gives a small team one shoot, one edit and one story that stays consistent everywhere it shows up. We wrote about how to plan for that in <a href="/blog/brand-film-fundraising-social-onboarding">one brand film for fundraising, social and onboarding</a>.</p>
<p>Need a film that does more than one job? <a href="/video-photo-production">See our video production services</a> or book a call below.</p>
""",
),
dict(
    slug="valley-of-the-mills",
    hero=dict(img="images/work/hero/valley-of-the-mills.webp", video="videos/hero/valley-of-the-mills.mp4", pos="65% 40%"),
    client="Valley of the Mills Association",
    title='Valley of the Mills: a tour becomes a <span class="script">movement</span>',
    plain_title="Valley of the Mills: a tour becomes a movement",
    seo_title="Valley of the Mills PR Campaign Case Study | DYAD Marketects",
    description="How media pitches, event branding and a custom visitor app turned a two day Valley of the Mills tour in Mora, NM into statewide news and a sold-out event.",
    service="social-media-marketing",
    date="2026-11-02",
    updated="2026-11-02",
    image="images/valley-of-mills-card.webp",
    image_alt="Press and event coverage from the Valley of the Mills Association tour campaign in Mora, New Mexico",
    tags=["PR", "Event Branding", "Media Pitches", "Visitor App"],
    videos=[
        dict(kind="film", wide=True, src="immerse/valley-of-mills-tv-segment.mp4", poster="images/work/valley-of-mills/krqe-poster.webp", w=854, h=480,
             label="The KRQE New Mexico Living segment featuring the Valley of the Mills tour", controls=True),
    ],
    gallery_kicker="The coverage",
    gallery_wide=True,
    gallery=[
        dict(src="images/work/valley-of-mills/coverage.webp", w=900, h=506, alt="Press and event coverage from the Valley of the Mills Association tour campaign",
             caption="Press and event coverage from the campaign."),
    ],
    summary=[
        "The Valley of the Mills Association in Mora, New Mexico, hosts a two day tour.",
        "Media pitches, event branding and a custom visitor app turned it into statewide coverage, including a KRQE feature.",
        "The event sold out, and the buzz outlasted it.",
    ],
    body="""
<h2>The client</h2>
<p>The Valley of the Mills Association is based in Mora, in northern New Mexico. Its tour is a two day event, and the goal was to get it in front of people well beyond the valley.</p>

<h2>What we did</h2>
<ul>
<li><strong>Media pitches.</strong> We pitched the story to news outlets around the state.</li>
<li><strong>Event branding.</strong> A consistent look for the tour, so every flyer, post and sign felt like the same event.</li>
<li><strong>A custom visitor app.</strong> A simple way for visitors to find their way around the tour.</li>
</ul>

<h2>The result</h2>
<p>The two day tour became statewide coverage, including a feature on KRQE's New Mexico Living, which you can watch above. The event sold out, and the buzz outlasted it.</p>
<p>Want to try the same approach for your own event? We broke down how to <a href="/blog/get-event-covered-local-news-new-mexico">get your event covered by local news in New Mexico</a>.</p>

<h2>What they said</h2>
<blockquote><p>&ldquo;I'm learning social media marketing from the best! You have made a big difference and are a great mentor&rdquo;</p><cite>Valley of the Mills Association, Mora, NM</cite></blockquote>
<p>Have an event that deserves a bigger audience? <a href="/social-media-marketing">See our social media, PR and content marketing services</a> or book a call below.</p>
""",
),
dict(
    slug="houser-raspberry-ranch",
    hero=dict(img="images/work/hero/houser-raspberry-ranch.webp", video="videos/hero/houser-raspberry-ranch.mp4"),
    client="Houser Raspberry Ranch",
    title='Houser Raspberry Ranch: a Mora Valley <span class="script">landmark</span>, rebuilt',
    plain_title="Houser Raspberry Ranch: a Mora Valley landmark, rebuilt",
    seo_title="Houser Raspberry Ranch Branding and Social Case Study",
    description="A full identity, a print system and two years of consistent social content for Houser Raspberry Ranch in the Mora Valley: 0 to 2.7K Facebook followers.",
    service="social-media-marketing",
    date="2026-11-02",
    updated="2026-11-04",
    image="images/houser-instagram-card.webp",
    image_alt="Instagram content grid for Houser Raspberry Ranch in the Mora Valley, New Mexico",
    tags=["Brand Identity", "Print", "Social Media", "Content"],
    videos=[
        dict(kind="tall", src="immerse/houser-social-reel.mp4", poster="images/work/houser/reel-poster.webp", w=720, h=1280,
             label="A scroll through the Houser Raspberry Ranch Instagram profile"),
    ],
    gallery_kicker="On and off screen",
    gallery=[
        dict(src="images/work/houser/print-system.webp", w=900, h=1146, alt="Houser Raspberry Ranch business cards and stationery system",
             caption="The print system: cards, signage and brand marks that hold up on and off screen."),
        dict(src="images/work/houser/business-cards.webp", w=552, h=703, alt="Houser Raspberry Ranch business cards",
             caption="Business cards for a historic property."),
        dict(src="images/work/houser/instagram.webp", w=700, h=1244, alt="The Houser Raspberry Ranch Instagram grid",
             caption="The Instagram grid, built post by post."),
    ],
    summary=[
        "A full identity and print system for a historic Mora Valley property: cards, signage and brand marks.",
        "Two years of consistent, on brand social content took a blank Facebook page from 0 to 2.7K followers.",
        "Vince has led Houser's marketing since 2024, from PR and social to email, web, branding and events.",
    ],
    body="""
<h2>The client</h2>
<p><a href="https://www.houser-rr.com" target="_blank" rel="noopener">Houser Raspberry Ranch</a> is a beloved landmark in the Mora Valley of northern New Mexico. It's a family legacy, and it needed a brand that could carry that history into everything from a business card to an Instagram post.</p>
<p>Vincent King, DYAD's founder, has been Houser's Marketing Specialist since 2024, leading PR, social media, email, web, branding and event planning.</p>

<h2>A full identity and print system</h2>
<p>We built the ranch's identity and print system: business cards, signage and brand marks that hold up on and off screen. The same look carries from the sign at the road to the cards at the counter.</p>
<p>That work also included the ranch's Rusty Nail Saloon, where an AI generated logo concept was rebuilt by hand in Illustrator so it's scalable, embroidery ready and actually usable.</p>

<h2>Painting an empty canvas</h2>
<p>The ranch's Facebook page started blank. Two years of consistent, on brand content took it from 0 to 2.7K followers, a following that actually shows up. There was no shortcut. It came from showing up week after week with real photos of the ranch, the food, the events and the people.</p>
<p>We shared what worked, and how long it really takes, in <a href="/blog/grow-instagram-local-business">how to grow a local business on Facebook and Instagram</a>.</p>

<h2>What they said</h2>
<blockquote><p>&ldquo;Vince, we are growing this movement and the results were outstanding!! Thank you for all you do!!&rdquo;</p><cite>Houser Raspberry Ranch, Mora, NM</cite></blockquote>
<p>Ready for content that builds a following that shows up? <a href="/social-media-marketing">See our social media and content marketing services</a> or book a call below.</p>
""",
),
dict(
    slug="jerky-fixx",
    hero=dict(img="images/work/jerky-fixx/final-hero.webp", pos="75% 50%"),
    client="Jerky Fixx",
    title='Jerky Fixx: a jerky website that <span class="script">erupts</span>',
    plain_title="Jerky Fixx: a jerky website that erupts",
    seo_title="Jerky Fixx Website Design Case Study | DYAD Marketects",
    description="How DYAD Marketects replaced an AI-only first draft with a custom, immersive website for Albuquerque's Jerky Fixx, with every 3D model built by DYAD.",
    service="web-design",
    date="2026-10-29",
    updated="2026-12-10",
    image="images/jerky-fixx-card.webp",
    image_alt="The Jerky Fixx homepage hero with a lime Cure the Craving headline, yellow warning tape and floating 3D jerky on a magenta background",
    tags=["Website", "3D Models", "Scroll Motion", "Local SEO"],
    live_url="https://jerkyfixx.com/",
    live_label="Visit jerkyfixx.com",
    logo="images/work/jerky-fixx-mark.webp",
    top_cta="View the award winning jerky website",
    screens=dict(folder="images/work/jerky-fixx-screens",
                 desktop=[['desktop-01.webp', 1440, 900], ['desktop-02.webp', 1440, 900], ['desktop-03.webp', 1440, 900], ['desktop-04.webp', 1440, 900], ['desktop-05.webp', 1440, 900], ['desktop-06.webp', 1440, 900], ['desktop-07.webp', 1440, 900], ['desktop-08.webp', 1440, 900], ['desktop-09.webp', 1440, 900]],
                 mobile=[['mobile-01.webp', 780, 1688], ['mobile-02.webp', 780, 1688], ['mobile-03.webp', 780, 1688], ['mobile-04.webp', 780, 1688], ['mobile-05.webp', 780, 1688], ['mobile-06.webp', 780, 1688], ['mobile-07.webp', 780, 1688]],
                 lead="The Jerky Fixx homepage from the hero to the family photos, plus the cart page. Each layout was designed for its screen, not just shrunk to fit."),
    fx="jerky",   # co-branded Jerky Fixx x DYAD intro + 3D carne seca viewer (assets/jerky-fixx/)
    before="images/work/jerky-fixx/first-draft-hero.webp",
    before_label="The AI-only first draft",
    after="images/work/jerky-fixx/final-hero.webp",
    after_label="The final site",
    compare_alt="Jerky Fixx homepage hero",
    videos=[],
    summary=[
        "Jerky Fixx's first draft was an AI-only site. DYAD replaced it with a custom, human-directed design.",
        "The homepage uses 3D models Vince built for the site, optimized into lightweight web models: jerky and ingredients that erupt, hover and orbit as you scroll.",
        "It also covers ordering (a multi-flavor form with door drop off delivery), local SEO and a blog the owners' daughter, Aaliyah, runs.",
    ],
    body="""
<h2>The client</h2>
<p>Jerky Fixx is a family run, small batch beef jerky and carne seca business in Albuquerque, New Mexico, owned by Joseph Garduno and Sabrina Penn Garduno. There are 25 flavors, sold in a Small bag for $7 or a Large for $20. The brand has won Most Exotic Flavor and Best Booth at New Mexico Jerky Fest, and they're vendors at the New Mexico Jerky Fest Halloween Edition on Saturday, October 31, 2026 at Isleta Resort &amp; Casino.</p>
<p>The new website launched on <a href="https://jerkyfixx.com/" target="_blank" rel="noopener">jerkyfixx.com</a> in late October 2026. Their daughter, Aaliyah Penn, who is studying web design, manages and maintains it, so it was built for her to run.</p>

<h2>Where it started: an AI-only first draft</h2>
<p>The family's first draft of a website had been made with AI only. Here's a scroll through it on a computer and on a phone. It's tidy and readable, with a retro sunset graphic, a neon grid and a card grid of flavors. It also looks like it could belong to any snack brand. There are no photos of the family, the booth or the jerky, and nothing in it says why Jerky Fixx is different.</p>
<div class="cs-show" style="margin:28px 0"><figure class="cs-browser"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div><video muted loop playsinline preload="none" poster="/images/work/jerky-fixx/first-draft-desktop-poster.webp" width="1270" height="690" data-autoplay aria-label="Desktop scroll-through of the AI-only first draft of the Jerky Fixx website"><source src="/videos/jerky-fixx-first-draft-desktop.mp4" type="video/mp4"></video></figure><figure class="cs-phone"><video muted loop playsinline preload="none" poster="/images/work/jerky-fixx/first-draft-phone-poster.webp" width="540" height="984" data-autoplay aria-label="Phone scroll-through of the AI-only first draft of the Jerky Fixx website"><source src="/videos/jerky-fixx-first-draft-phone.mp4" type="video/mp4"></video></figure></div>
<p>We replaced it with a custom design directed by a human, built around the brand's own ideas and the family's own assets. If you're weighing the two approaches yourself, we wrote up <a href="/blog/ai-generated-website-vs-custom-design">why AI-only websites all look the same</a>.</p>

<h2>What we built</h2>
<ul>
<li><strong>An immersive, scroll-driven homepage.</strong> Vince built every 3D model of the jerky and ingredients, then optimized them into lightweight web models so they run on a phone. They erupt, hover and orbit as you scroll.</li>
<li><strong>The lime takeover.</strong> A lime fills the whole screen and carries you into the next section.</li>
<li><strong>Warning tape and lightning.</strong> A "Flavors may cause addiction" tape motif and lightning give the whole site its attitude.</li>
<li><strong>Top sellers turntable.</strong> A swipeable 3D turntable of the top sellers with a heat gauge.</li>
<li><strong>An award trophy.</strong> The trophy rises in 3D to show off the wins.</li>
<li><strong>A 25 flavor menu with a cart.</strong> Tap a flavor, pick a size and add it to the cart, with a dedicated cart page.</li>
<li><strong>The family story.</strong> A roadrunner video that reveals the logo, a family photo carousel, and a lab video with chapters.</li>
<li><strong>Finding and joining.</strong> A custom dealer map and a FIXX Fiends VIP Club waitlist.</li>
<li><strong>Ordering.</strong> A multi-flavor order form with door drop off delivery that feeds a Google Sheet and sends email notifications.</li>
<li><strong>Phone first details.</strong> A bottom tab bar on phones and bold legal pages in the brand's style.</li>
<li><strong>A branded loading screen.</strong> It sets the tone before the page appears.</li>
</ul>

<h2>Built to be found</h2>
<p>The site is built with local search in mind: structured data, an llms.txt file, a sitemap, Google Search Console and IndexNow. There's also an SEO blog written by Aaliyah that publishes twice a week automatically. For what goes into that kind of work, see our <a href="/blog/website-redesign-checklist-new-mexico">website redesign checklist</a>.</p>

<h2>Why it looks like nobody else</h2>
<p>Choosing a web designer is like picking your favorite artist. When you choose DYAD, you get Vincent King's bold, immersive style: premium, $10,000 level design at a cost a small business can afford, backed by SEO. No generic AI layouts. No basic templates. Just a site built around your brand and your real story.</p>
<p>If you want a website that makes people stop scrolling, <a href="/web-design">see how our web design works</a> or book a call below.</p>
""",
),
dict(
    slug="rio-rancho-events-center",
    hero=dict(img="images/work/hero/rio-rancho-events-center.webp", video="videos/hero/rio-rancho-events-center.mp4", pos="65% 50%"),
    client="Rio Rancho Events Center",
    title='Rio Rancho Events Center: show graphics for the <span class="script">big</span> screens',
    plain_title="Rio Rancho Events Center: show graphics for the big screens",
    seo_title="Arena Video Board Graphics Case Study | DYAD Marketects",
    description="How DYAD designed 11 video board and ribbon board graphics for Rio Rancho Events Center shows, delivered within a week alongside the venue's marketing team.",
    service="video-photo-production",
    date="2026-10-21",
    updated="2026-10-21",
    image="images/rrec-card.webp",
    image_alt="Rio Rancho Events Center's hanging in-bowl video board showing the Be Like Blippi Tour graphic in a 3D arena render",
    tags=["Video Board", "Ribbon Board", "Graphic Design", "Video Editing"],
    videos=[
        dict(kind="film", src="videos/rrec-video-board.mp4", poster="images/work/rrec/video-board-poster.webp", w=1280, h=720,
             label="3D render of the in-bowl video board cycling through the show graphics"),
        dict(kind="tall", src="videos/rrec-video-board-tall.mp4", poster="images/work/rrec/video-board-tall-poster.webp", w=540, h=960,
             label="Vertical cut of the video board render"),
        dict(kind="film", wide=True, src="videos/rrec-ribbon-board.mp4", poster="images/work/rrec/ribbon-board-poster.webp", w=1280, h=720,
             label="3D render of the ribbon board cycling through the show graphics"),
    ],
    gallery=[
        dict(src="images/work/rrec/blippi-ribbon.webp", w=676, h=840, alt="The Be Like Blippi Tour graphic on the arena video board with Harlem Globetrotters graphics on the ribbon board below",
             caption="Live in the arena: Blippi on the video board, the Harlem Globetrotters on the ribbon board."),
        dict(src="images/work/rrec/fantexter-jokoy.webp", w=715, h=840, alt="The FanTexter graphic on the arena video board above the Jo Koy ribbon board graphic",
             caption="The FanTexter graphic up top, Jo Koy on the ribbon board."),
        dict(src="images/work/rrec/ribbon-side.webp", w=900, h=1200, alt="The ribbon board glowing along the upper level of the Rio Rancho Events Center",
             caption="The ribbon board wraps the arena's upper level."),
        dict(src="images/work/rrec/control-room.webp", w=900, h=1200, alt="The arena's video production switcher and control screen",
             caption="The control room that runs the boards."),
    ],
    summary=[
        "11 graphics for the arena's in-bowl video board (1920 x 1080) and ribbon board (2512 x 24).",
        "Five touring shows plus a FanTexter promo, all delivered within a week of kickoff.",
        "DYAD worked alongside the venue's marketing coordinator, Crystal Hostler, to keep everything on schedule.",
    ],
    body="""
<h2>The ask</h2>
<p><a href="https://www.rioranchoeventscenter.com/" target="_blank" rel="noopener">Rio Rancho Events Center</a> reached out with a quick question: did DYAD take on freelance graphic design, and was there time free the following week? A lineup of upcoming shows needed graphics for the arena's two biggest screens, the in-bowl video board and the stadium ribbon board.</p>
<p>Their marketing coordinator, Crystal Hostler, had a lot on her plate. So DYAD stepped in to work right alongside her and keep the whole run on schedule, with every graphic due within a week of kickoff.</p>

<h2>What we made</h2>
<ul>
<li><strong>In-bowl video board, 1920 x 1080.</strong> One graphic each for Hudson Westbrook, Sesame Street, Jo Koy, Blippi and the Harlem Globetrotters, plus a FanTexter graphic inviting fans to text in for discount codes.</li>
<li><strong>Ribbon board, 2512 x 24 pixels.</strong> One graphic each for the five shows.</li>
</ul>
<p>That's eleven pieces in all, combining graphic design and video editing so each one feels alive on the board.</p>

<h2>Designing for a screen that's 2512 pixels wide and 24 pixels tall</h2>
<p>The ribbon board is more than 100 times wider than it is tall. At that size every letter has to earn its place. Names need to read from across the arena in a split second, artwork has to repeat cleanly along the length of the board, and nothing important can hide where half the crowd can't see it.</p>
<p>The video board is the opposite challenge: big, bright and seen by everyone at once. Each graphic leads with what fans need to know, in type that holds up all the way to the top rows.</p>

<h2>Working in tandem with an in-house team</h2>
<p>Not every project needs an outside agency to take over. Sometimes a great in-house team just needs another set of hands for a busy stretch. DYAD can plug into your existing marketing team, match your brand and your process, and deliver on your timeline.</p>

<h2>What they said</h2>
<blockquote><p>&ldquo;Exceptional service, style and quality! We highly recommend DYAD for all your needs. We will use these services again and again!&rdquo;</p><cite>Rio Rancho Events Center, Google review</cite></blockquote>
<blockquote><p>&ldquo;Love it! Love it! Love it!!! Shout-out Vincent King 🚀 for the help with this INCREDIBLE show graphics for our in-house video boards. Vincent went above and beyond for us at the Rio Rancho Events Center. We are so happy with the final product!!&rdquo;</p><cite>Rio Rancho Events Center</cite></blockquote>
<p>Need graphics for a screen, a stage or a whole season of events? <a href="/video-photo-production">See our video and photo production services</a> or book a call below.</p>
""",
),
dict(
    slug="lumanta",
    hero=dict(img="images/work/hero/lumanta.webp", video="videos/hero/lumanta.mp4", pos="60% 50%"),
    client="Lumanta",
    title='Lumanta: an immersive website for a <span class="script">mindful</span> app',
    plain_title="Lumanta: an immersive website for a mindful app",
    seo_title="Lumanta Website Design Case Study | DYAD Marketects",
    description="How DYAD Marketects took Lumanta from a BRAND$TORM to a logo refresh and a custom, immersive website with 3D particle motion on desktop and phone.",
    service="web-design",
    date="2026-10-20",
    updated="2026-11-02",
    image="images/lumanta-card.webp",
    image_alt="New Lumanta homepage with the Rise Above the Static headline, a gradient logomark and a woman with arms open on a beach",
    tags=["Website", "Logo Refresh", "BRAND$TORM", "3D Motion", "Human Touch", "SEO"],
    live_url="https://lumanta.co/",
    live_label="Visit lumanta.co",
    logo="images/work/lumanta-mark.webp",
    top_cta="View the luxury design website",
    mockup=dict(src="images/work/lumanta-devices.webp", src_small="images/work/lumanta-devices-1000.webp", w=2000, h=1303,
                alt="The new Lumanta website on a desktop monitor, a tablet and a phone"),
    screens=dict(folder="images/work/lumanta-screens",
                 desktop=[["desktop-01.webp", 1440, 900], ["desktop-02.webp", 1440, 812], ["desktop-03.webp", 1440, 812], ["desktop-04.webp", 1440, 812], ["desktop-05.webp", 1440, 812], ["desktop-06.webp", 1440, 812], ["desktop-07.webp", 1440, 812], ["desktop-08.webp", 1440, 812], ["desktop-09.webp", 1440, 812], ["desktop-10.webp", 1440, 812], ["desktop-11.webp", 1440, 812], ["desktop-12.webp", 1440, 812], ["desktop-13.webp", 1440, 812], ["desktop-14.webp", 1440, 812], ["desktop-15.webp", 1440, 812], ["desktop-16.webp", 1440, 812], ["desktop-17.webp", 1440, 812], ["desktop-18.webp", 1440, 812]],
                 mobile=[["mobile-01.webp", 780, 1328], ["mobile-02.webp", 780, 1328], ["mobile-03.webp", 780, 1328], ["mobile-04.webp", 780, 1328], ["mobile-05.webp", 780, 1328], ["mobile-06.webp", 780, 1328], ["mobile-07.webp", 780, 1328], ["mobile-08.webp", 780, 1328], ["mobile-09.webp", 780, 1328], ["mobile-10.webp", 780, 1328], ["mobile-11.webp", 780, 1328], ["mobile-12.webp", 780, 1328]],
                 lead="The Lumanta homepage plus the Catch, Shift and Rise pages, top to bottom. Each layout was designed for its screen, not just shrunk to fit."),
    fx=True,   # co-branded Lumanta x DYAD particle intro + hover particle simulator (assets/lumanta/)
    before="images/work/lumanta-before.webp",
    before_label="The old lumanta.co",
    after="images/work/lumanta-after.webp",
    after_label="The new site",
    compare_alt="Lumanta homepage",
    videos=[
        dict(kind="desktop", src="videos/lumanta-desktop.mp4", poster="images/work/lumanta-desktop-poster.webp", w=1280, h=720,
             label="Desktop scroll-through of the new Lumanta website"),
        dict(kind="phone", src="videos/lumanta-phone.mp4", poster="images/work/lumanta-phone-poster.webp", w=540, h=1202,
             label="Phone scroll-through of the new Lumanta website"),
        dict(kind="reel", inline=True, src="videos/lumanta-human-touch-reel.mp4", poster="images/work/lumanta-human-touch-poster.webp", w=720, h=1280,
             label="The DYAD Human Touch process: how DYAD Marketects rebuilt Lumanta's brand and website by hand",
             caption="The whole Lumanta project in about a minute: assessment, research, brand revamp and website design."),
    ],
    summary=[
        "Started with a BRAND$TORM with founder Julie McCord, then research, a hand-built logo refresh and a fully custom website.",
        "Her original logo was AI generated. We rebuilt it by hand as a clean vector, then made 3D and particle versions of it. AI helped us move faster, but every design decision was made by a person.",
        "The site is hand built, with no templates: a 72,000 particle logo intro, scroll-driven 3D motion and touch interaction on phones.",
        "It's built with search in mind, from titles and share cards to three new pages, Catch, Shift and Rise, written for people searching how to let go of negative thoughts.",
    ],
    body="""
<h2>The client</h2>
<p>Lumanta is a thought-awareness app from founder Julie McCord, built around three simple steps: Catch, Shift and Rise. You catch a negative, fearful or judgmental thought with a single tap, notice it without judgment and let it go. No journaling, no analyzing, no judging yourself. Its tagline says it best: rise above the static.</p>
<p>The new website is now live at <a href="https://lumanta.co/" target="_blank" rel="noopener">lumanta.co</a>, with the app coming soon. Julie needed a brand and a website that feel as calm, clear and uplifting as the experience itself.</p>

<h2>The DYAD Human Touch, step by step</h2>
<p>People often ask what we mean by the DYAD Human Touch. Here's the short answer: AI is a tool we use to move faster, never a replacement for real design, immersive storytelling and actually understanding the people a brand is for. This reel shows the whole Lumanta project, start to finish.</p>
[[reel]]

<h2>Step one: assessment with a BRAND$TORM</h2>
<p>Every DYAD project starts with a BRAND$TORM, our discovery consultation and brand questionnaire. We sat down with Julie to get to the heart of Lumanta: who it's for, how it should feel, and what makes it different from every other wellness app on the shelf. That conversation shaped every decision that came after it, from the colors to the way the site moves.</p>

<h2>Step two: research</h2>
<p>Next we studied where the brand stood. We looked closely at the old lumanta.co and its branding to find its strengths, its gaps and its room to grow. Then we looked outward, studying award-winning custom websites in the $10,000 and up range for ideas on motion, storytelling and how a product site can feel premium without feeling cold.</p>

<h2>Step three: a brand revamp, rebuilt by hand</h2>
<p>Julie's original logo was made with AI. It had a great idea at its heart, but it wasn't a usable, scalable mark. So we rebuilt it by hand as a clean vector in Adobe Illustrator: a glowing ring that breaks into particles at the top, like a thought lifting away. It's set in a warm to cool gradient of ember orange, glow pink, lumen blue and aurora aqua, with Dazzle Unicase lettering that feels light and modern.</p>
<p>From there we gave the mark depth with a 3D version, then brought it to life as a particle version that now powers the website's intro. One logo, built to work everywhere: print, screens, motion and the app itself.</p>

<h2>Step four: website design, desktop and mobile</h2>
<p>We designed the desktop and mobile mockups first, building the hero in Adobe Illustrator, then animated it frame by frame in Adobe After Effects before a single line of code was written. Most sites tell you what a brand is about. We wanted Lumanta's site to let you feel it. A few of the moments we built:</p>
<ul>
<li><strong>A particle intro.</strong> The logomark assembles from 72,000 particles, then the camera flies through the ring and into the site.</li>
<li><strong>A cinematic hero.</strong> A full-screen video with the Rise Above the Static headline, where the O in ABOVE is the logomark itself.</li>
<li><strong>Catch, Shift, Rise.</strong> Three color cards slide up over the hero, each with an icon that draws itself, and each opens its own page.</li>
<li><strong>The static.</strong> A scroll-driven 3D particle story where noise gathers into the logo and the night sky dawns into Lumanta's soft off white. Move your cursor, or your finger on a phone, and the particles move with you.</li>
<li><strong>The app walkthrough.</strong> A phone that stays pinned while you scroll through the app's three steps: one big Negative button, Judgmental and Fear below, in soft daylight colors with glowing particle rings behind it.</li>
</ul>
<p>Every section has its own entrance animation, and it all works on phones too, with touch built in rather than bolted on. Visitors who prefer reduced motion get a calm, still version automatically.</p>

<h2>Pages built to be found</h2>
<p>After launch we refreshed the brand around Julie's messaging and added three pages, one for each step of the method: <a href="https://lumanta.co/catch" target="_blank" rel="noopener">Catch</a>, <a href="https://lumanta.co/shift" target="_blank" rel="noopener">Shift</a> and <a href="https://lumanta.co/rise" target="_blank" rel="noopener">Rise</a>. Each one answers a real question people search, like how to let go of negative thoughts, with a full-bleed photo hero, a scroll story where the logo's particles act out the step, and a small demo you can tap.</p>
<p>The &ldquo;Become a founding member&rdquo; form saves every signup to a shared sheet and alerts both Julie and our team, with a privacy-friendly &ldquo;I'm not a robot&rdquo; check and a cookie notice that keeps visitors in control.</p>

<h2>Luxury design, backed by SEO</h2>
<p>This is a $10,000 level website at a cost a startup can actually afford. And it isn't just pretty. It's built with search in mind from day one: clear page titles and descriptions, social share cards, fast loading video sized for phones, and an llms.txt file that helps AI assistants describe Lumanta accurately. Now that it's live at lumanta.co, it's built to be found. Want to know what goes into that? Here's our <a href="/blog/website-redesign-checklist-new-mexico">website redesign checklist</a>.</p>

<h2>Why it looks like nobody else</h2>
<p>Choosing a web designer is like picking your favorite artist. When you choose DYAD, you get Vincent King's bold, immersive style. No boring AI layouts. No basic Wix or WordPress templates. Just a site built from scratch around your brand, so visitors feel it the moment it loads.</p>
<p>If you want a website that makes people stop scrolling, <a href="/web-design">see how our web design works</a> or book a call below.</p>
""",
)]
