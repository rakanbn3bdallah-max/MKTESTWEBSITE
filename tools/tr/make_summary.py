# Builds site/summary/index.html: comprehensive final summary with relative importance.
# Order everywhere: Dr. Sultan slides (Tier 1) -> Pearson slides (Tier 2) -> textbook only (Tier 3).
import html, re
E = html.escape
def md(s):  # **bold** and `clue`
    s = E(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return s

CH = [
 dict(n=2, title='Market Segmentation & Strategic Targeting', slides=32, q='≈ 6', new='Midterm chapter: review tables and exam clues',
  sultan='ds2',
  t1=[
   ('★ Why segment', 'Three reasons: consumer needs differ · differentiation competes · media identification. Order: segmentation → targeting → positioning. Positioning = the value proposition of specific benefits.', '"Which is NOT a reason?" → selling the same product the same way to everyone'),
   ('★ Five targeting criteria', '**Identifiable** · **Sizeable** · **Stable** · **Accessible** · **Congruent** (fits our objectives and resources).', 'Huge but we can\'t afford it = fails congruent · trend-chasers = fails stable · secret feelings = fails identifiable · no media reaches them = fails accessible'),
   ('Decision matrix', 'Rate each segment on size, growth, profitability, competitive intensity, accessibility, strategic fit, risk; weight them; highest total wins.', 'Competition and risk are reverse-scored'),
   ('★ The 2×2 matrix', 'Consumer-rooted facts = demographics · consumption facts = usage behavior · consumer-rooted cognitions = psychographics · consumption cognitions = benefits sought & loyalty.', 'Benefits/loyalty = consumption cognition · age/income = consumer-rooted fact'),
   ('Demographics & geodemographics', 'Age, gender, family life cycle, social class (income + education + occupation). Geodemographics: "birds of a feather" (Riyadh, Jeddah, Eastern Province).', 'Social class is never income alone'),
   ('Personality & lifestyle', 'Innovators perceive less risk. Lifestyle = AIOs. Demographics show the ability to buy; psychographics explain why.', 'Same demographics, different lifestyle → add psychographics'),
   ('★ VALS', 'Motivation (ideals / achievement / self-expression) × resources. Thinkers–Believers · Achievers–Strivers · Experiencers–Makers · Innovators top, Survivors bottom.', 'Wants to look successful, few resources = Striver · hands-on = Maker · traditional, lowest = Survivor'),
   ('Sociocultural', 'Sociological = group, anthropological = culture; sub-cultural and cross-cultural.', ''),
   ('★ Consumption-specific bases', 'Usage rate (heavy users), awareness status, involvement · usage situation (business trip → hotel) · benefits sought (drive positioning) · loyalty = behavior + attitude; bank benefits: special treatment, confidence, social.', 'Same person, different occasion = usage situation'),
   ('★ Targeting strategies', 'Concentrated (one niche) · Differentiated (several segments, a mix each) · Countersegmentation (merge segments when needs converge, cut costs).', 'Merging two lines to cut costs = countersegmentation'),
   ('Saudi mini-cases', 'STC = demographics → market sizing · Jahez = lifestyle → messaging & UX · Noon = benefits → positioning · AlBaik = occasion → time & context.', 'Matching question'),
  ],
  t2=[
   ('Mobile targeting', 'Showrooming (see in store, buy online) · geofencing (promotions to phones near the store).'),
   ('Programmatic terms', 'Real-time bidding (price per impression) · web crawlers · predictive analytics · ad exchange.'),
   ('Old segment criteria', 'Identifiable, profitable, reachable (new slides use five criteria).'),
   ('Ethnicity', 'Same product, different appeals for each culture.'),
   ('Cognitive factors', 'Old wording for the "cognitions" side of the matrix.'),
  ],
  t3=[
   ('PRIZM', 'A US geodemographic system.'),
   ('Behavioral data', 'Textbook word for the "facts" side of the matrix.'),
  ]),
 dict(n=3, title='Consumer Motivation & Personality', slides=59, q='≈ 10–11', new='Midterm chapter, but the biggest deck',
  sultan='ds3',
  t1=[
   ('★ Motivation', 'Internal drive from unmet needs that energizes and directs behavior. Marketers channel needs, they don\'t create them. Three drives: internal drive · goal object · path.', '"Marketers create needs" = false'),
   ('★ Need → want → demand', 'Need = felt deprivation · want = the form it takes · demand = want + money + intent.', 'Status need → Rolex want → with money and intent = demand'),
   ('Motivation model', 'Unfulfilled needs → tension → drive → behavior → fulfillment → tension reduction; personality, perception, learning, attitudes shape drive → behavior.', 'After tension comes drive'),
   ('★ Types of needs', 'Innate (biological) vs acquired (learned) · biogenic · psychogenic · latent · trio: power, affiliation, achievement · Maslow: physiological, safety, belonging, esteem, self-actualization.', '"Nobody asked for it" = latent · "lead others" = power'),
   ('Goal selection & competition', 'Experience, physical capacity, cultural norms, accessibility · generic vs product-specific goal · competitors: brand, product, generic, total budget.', 'Technical college vs apprenticeship = product vs generic'),
   ('★ Approach vs avoidance', 'Toward positive vs away from negative; promotion-focused (fast, optimistic) vs prevention-focused (careful, anxious when things go wrong). Rational vs emotional motives.', 'Read the motive, not the product'),
   ('★ Triggers', 'Internal (body) · environmental (setting, season) · commercial (ad, sample) · emotional (feeling).', 'An ad in Ramadan is still commercial'),
   ('★ Substitute goals & defense mechanisms', 'Substitute = another goal that reduces tension (Zamzam bottle). Defense mechanisms protect the ego: aggression, rationalization, withdrawal, regression, projection, daydreaming, identification.', 'Substitute goal ≠ defense mechanism'),
   ('Qualitative measures', 'Metaphor analysis (ZMET) · storytelling · word association & sentence completion.', ''),
   ('★ Freud', 'Id (want it now) · ego (balances) · superego (the "ought"). Iceberg picture.', 'Whole cake (id), diet (superego), small piece (ego)'),
   ('Trait theory & Big Five', 'Stable, measurable, predictive traits; OCEAN, each a continuum. Personality is enduring but can change.', '"Personality never changes" = false'),
   ('★ Brand personality', 'Aaker: sincerity (Almarai), excitement (Jeep, Red Bull), competence (STC, Toyota), sophistication (LV), ruggedness (Land Rover). Self-congruity.', 'Jeep = excitement, Land Rover = ruggedness'),
   ('★ Eleven traits', 'Innovativeness · dogmatism (use authority) · inner vs other-directed · uniqueness · OSL · sensation seeking (TAS, ES, DIS, BS) · variety vs novelty · need for cognition · verbalizers vs visualizers · brand personification · product personality (gender, geography, color).', 'Rotating 3 known coffees = variety · turmeric latte = novelty'),
   ('★ The self', 'Real self · self-image · ideal self · ought self · extended self · virtual personality · altering the self: cosmetic, substantive, vicarious.', 'Marathon dream = ideal · family expects = ought'),
  ],
  t2=[
   ('Need arousal', 'Physiological vs cognitive (thoughts and ads trigger needs).'),
   ('Shopping motives', 'Specific goods, recreational, activity-specific, demand-specific.'),
   ('Maslow criticism', 'Cannot be tested empirically; based on Western culture.'),
   ('Murray\'s psychogenic needs', 'Achievement, exhibition, affiliation, power, change, order.'),
   ('Motivational research', 'Dichter\'s hidden motives; projective techniques: TAT, picture drawing, photo sorts.'),
   ('CAD scale', 'Compliant (toward people), Aggressive (against), Detached (away).'),
   ('Materialism & ethnocentrism', 'Materialism; consumer ethnocentrism = accepting or rejecting foreign-made products.'),
  ],
  t3=[
   ('Fixated & compulsive consumption', 'Collectors; compulsive buying.'),
   ('Textbook self-images', 'Actual, ideal, social (how you feel others see you), ideal social (how you would like them to).'),
  ]),
 dict(n=6, title='Consumer Attitude Formation & Change', slides=44, q='≈ 8', new='Not in the midterm: read in full',
  sultan='ds6',
  t1=[
   ('★ What an attitude is', 'A learned, enduring evaluation of an object (favor or disfavor). Four facts: define the object · learned · consistent, not permanent · occurs within a situation.', 'Born with attitudes = false · ate fast food because nothing else was open = situation'),
   ('Formation & role', 'From experience, family and friends, media. Two or three prominent beliefs usually shape it. Situations affect attitudes.', ''),
   ('★ Tri-component model', 'Cognitive (beliefs: "I know") · affective (feelings: "I love") · conative (intention: "I plan to") → behavior.', '"I plan to buy" = conative; buying = behavior · love Ferrari, never buy = affective only'),
   ('★ Measuring attitudes', 'Likert (agreement with statements) · semantic differential (two opposite adjectives) · behavioral intention scale (very unlikely … very likely).', 'Look at the ends of the scale'),
   ('Changing attitudes', 'New information, experience, social influence, incentives, framing.', ''),
   ('★ Functional approach', 'Utilitarian ("it works") · ego-defensive ("safe, not embarrassed") · value-expressive ("says who I am") · knowledge ("now I understand").', 'Bank fraud alerts = ego-defensive; investing guide = knowledge'),
   ('Al Rajhi case', 'Repositioning: fix the perception, not only the product.', ''),
   ('★ ELM', 'Central (high involvement, arguments, lasting change: cars, homes) vs peripheral (low involvement, cues, repetition, temporary: FMCG).', 'Slide typo: FMCG belongs to peripheral'),
   ('★ Theory of Reasoned Action (slide version)', 'Attitude toward the behavior + subjective norms + perceived control → intention → behavior (stc pay, urpay).', 'Parents\' opinion = subjective norm · registration too hard = low perceived control'),
   ('★ Attitude-toward-the-ad', 'A_ad → A_brand → purchase intention.', 'Loved the Ramadan ad, then liked the brand'),
  ],
  t2=[
   ('Textbook definition', 'A learned predisposition to behave consistently favorably or unfavorably toward an object.'),
   ('Attitude-toward-object model', 'Belief × importance; change it by adding an attribute, changing importance, or new products.'),
   ('Attitude-toward-behavior model', 'How you feel about buying the object, not the object itself.'),
   ('Subjective norm', 'Normative beliefs + motivation to comply.'),
   ('Theory of trying to consume', 'Outcome wanted but uncertain (personal or environmental impediments).'),
   ('Cognitive dissonance', 'Reduce it: rationalize, seek supportive ads, "sell" friends, seek reassurance.'),
   ('Attribution theory', 'Internal (me) vs external (others, luck); defensive attribution.'),
   ('Foot-in-the-door / door-in-the-face', 'Small then big request vs big then small.'),
  ],
  t3=[
   ('Theory of Reasoned Action, textbook form', 'Only two inputs; perceived control belongs to the Theory of Planned Behavior. For the exam follow the slide (three inputs).'),
  ]),
 dict(n=7, title='Consumer Persuasion', slides=59, q='≈ 10–11', new='Not in the midterm: read in full',
  sultan='ds7',
  t1=[
   ('★ Persuasion', 'Deliberate shaping of attitudes and intentions: attitude → intention → behavior; it happens at every journey stage.', '"Ends at checkout" = false'),
   ('Communication model', 'Sender · message · medium · receiver · feedback.', ''),
   ('★ Sources', 'Impersonal (one-to-many, delayed) vs interpersonal (one-to-one, immediate) · formal (paid, skepticism) vs informal (unpaid, trusted).', 'Salesperson = formal + interpersonal'),
   ('★ Credibility & sleeper effect', 'Expertise, trustworthiness, believability. Sleeper effect: the message stays, the source is forgotten; differential decay: a weak source fades faster.', '"Where did I read this?"'),
   ('★ Barriers', 'Selective exposure (consumer avoids) vs psychological noise (clutter blocks); fixes: repetition, contrast, personalization, positioning.', ''),
   ('Media', 'Traditional vs new · broadcasting (cone, awareness) vs narrowcasting (needle, action) · addressable ads (PDPL) · native ads and podcasts.', 'Billboard vs Snap custom audience'),
   ('★ Message structure', 'Framing: gains vs losses of non-use · one-sided (loyal) vs two-sided (skeptical) · primacy (low interest) vs recency (high interest) · visual vs text complexity.', 'Negative framing ≠ attacking a rival'),
   ('★ Cialdini', 'Scarcity · social proof · authority · liking · consistency · reciprocity.', '"Everyone buys it" = social proof · gift first = reciprocity'),
   ('★ Choosing the route', 'Motivation, ability, opportunity. "Hook with peripheral, convert with central." Ratings and "most ordered" tags are peripheral cues.', ''),
   ('★ Appeals', 'Emotional hook + logical proof · comparative · fear (mild + solution) · humor (relevant) · sex (avoid in KSA) · timely · abrasive.', 'Fear needs a clear, doable step'),
   ('Digital nudges', 'Defaults, visual emphasis, option order, CTA hierarchy · push notifications · journey: social proof → authority → scarcity → reciprocity.', 'Pre-selected tip = default, not reciprocity'),
   ('★ Measurement', 'Exposure → persuasion → sales · physiological: eye-tracking, facial coding, GSR, EEG · attitudinal · unaided, aided, DAR, Starch.', 'Clicks but no orders → check checkout friction'),
   ('C-E-I-B-R', 'Concept · Evidence · Insight · Business · Recommend.', ''),
  ],
  t2=[
   ('Encoding / decoding', 'Sender encodes, receiver decodes.'),
   ('Time shift', 'Record and watch later, skipping ads.'),
   ('Experiential ads', 'Sensory interaction with the product.'),
   ('Framing and personality', 'Low need for cognition → negative framing more persuasive (one study).'),
   ('Boomerang effect', 'A fear appeal makes some people do the opposite.'),
   ('Symbolic measures', 'React to images, then in-depth interviews.'),
   ('Punning / resonance', 'Wordplay with a double meaning (in the Pearson "Communication and Persuading Consumer" deck).'),
  ],
  t3=[
   ('Inoculation', 'Two-sided messages give counterarguments against competitors.'),
   ('Clorox "Which sock is whiter?"', 'The textbook\'s two-sided ad example.'),
  ]),
 dict(n=9, title='Reference Groups, Opinion Leaders & Word-of-Mouth', slides=39, q='≈ 7', new='Not in the midterm: read in full',
  sultan='ds9',
  t1=[
   ('★ Reference groups', 'Sources of comparison, influence and norms. Family is the most important (consumer socialization). Culture defines which groups matter.', ''),
   ('★ Types of groups', 'Membership · aspirational · dissociative.', 'Stopped wearing it because a disliked group did = dissociative'),
   ('★ Types of influence', 'Slide 8: informational · normative · value-expressive. Slide 9: normative (fit in) vs comparative (become like them).', '"He knows more" = informational · "they\'d laugh" = normative'),
   ('Conformity', 'Adjusting to match a group; Nike SNKRS = aspirational + normative.', ''),
   ('★ Opinion leaders', 'Influence = trust × relevance × proximity, in one domain. Pyramid: brand → experts → micro-influencers → peers → mass. Same social class and age as followers.', '"Higher social class than followers" = false'),
   ('★ Celebrity appeals', 'Testimonial (uses it) · endorsement (lends name) · actor (in character) · spokesperson (long term). Endorser rules: fit, similarity, realistic words, no substitute for corporate credibility.', '"Ten years the face of the brand" = spokesperson'),
   ('★ Measuring opinion leaders', 'Self-designation · sociometric (leadership vs receivership points) · identifying experts · online influence · key informant.', 'A web of names = sociometric'),
   ('★ Word-of-mouth', 'Highest-trust channel. Organic · amplified · negative. Engagement: tie strength, similarity, source credibility.', 'Paid post = amplified'),
   ('★ Hamburgini crisis', 'Negative stories outrun corrections; KSA trust is collective. Playbook: respond within hours → acknowledge → show evidence → trusted voices → monitor.', 'First step = respond fast, not wait or discount'),
  ],
  t2=[
   ('Membership vs symbolic group', 'One you belong to vs one you are unlikely to join but whose values you adopt.'),
   ('Formal vs informal source', 'Hired and paid vs someone you know or respect online.'),
   ('Buzz agents & viral marketing', 'Consumers who promote for free samples; encouraging people to pass a message on.'),
   ('Brand community', 'A group formed around attachment to a brand.'),
   ('Innovators', 'Earliest buyers; accept risk, pay more (Pearson Ch 14 deck).'),
  ],
  t3=[
   ('Factors affecting group influence', 'Conformity, the group\'s power, product expertise, product conspicuousness.'),
   ('Power groups', 'May change behavior but not attitudes.'),
   ('Leaders vs new brands', 'Market leaders encourage conformity; new brands encourage being different.'),
   ('Two-way street', 'A leader today can be a receiver tomorrow.'),
   ('Klout score', 'An online-influence measure.'),
  ]),
 dict(n=14, title='Consumer Decision-Making & Diffusion of Innovations', slides=46, q='≈ 8', new='Not in the midterm: read in full',
  sultan='ds14',
  t1=[
   ('★ Rational choice vs reality', 'Consumers satisfice (good enough), have metagoals, and are affected by context.', 'Stopped at the first laptop that fit = satisficing'),
   ('Journey & model', 'Before (trigger, awareness, search, consideration) · during (evaluation, decision rule, checkout) · after. Model: input → process → output.', 'Ad = marketing input · friend\'s review = sociocultural input'),
   ('★ Need recognition', 'Actual state (broken) vs desired state (upgrade) · routine, planning, emergency problems · active vs inactive problems.', ''),
   ('★ Decision types', 'Extensive (EPS) · limited (LPS) · routinized (RRB). Involvement is about the person.', 'First laptop = EPS · laptop upgrade = LPS'),
   ('Search', 'Internal (memory) vs external (market). Stops early: complexity, poor organization, time, capacity. Increases with price, visibility, long gaps, family disagreement.', 'Short time between purchases does NOT increase search'),
   ('★ Brand sets', 'Evoked (positive) · inert (indifferent) · inept (rejected).', 'inERT = no feeling · inEPT = bad'),
   ('★ Decision rules', 'Compensatory (trade-offs, highest weighted sum) · conjunctive (pass all cutoffs) · lexicographic (best on the top attribute) · disjunctive (excels in one) · affect referral (highest overall rating) · recognition (familiar) · majority vote (most downloads).', 'Highest overall rating = affect referral'),
   ('Shopping strategies', 'Practical loyalists · bottom-line price shoppers · opportunistic switchers · deal hunters.', ''),
   ('Incomplete information', 'Delay · ignore · change strategy · construct it.', 'Expensive so probably good = constructing'),
   ('★ After purchase', 'Trial → repeat → evaluation; dissonance; playbook: reassure, onboard, easy returns, service recovery, advocacy. Gifts raise social risk.', ''),
   ('★ Diffusion vs adoption', 'Diffusion = market (macro, S-curve); adoption = one person (micro).', '"Most of the market uses it" = diffusion'),
   ('★ Adoption process', 'Awareness → interest → evaluation (mental) → trial (actual) → adoption; missing: rejection, discontinuance, loop-backs, confirmation.', 'Deleted after a month = discontinuance'),
   ('★ Innovation types & 5 attributes', 'Continuous · dynamically continuous · discontinuous. Relative advantage · compatibility · complexity (reverse) · trialability · observability.', 'Free trial = trialability'),
  ],
  t2=[
   ('Disconfirmation', 'Positive (above expectations) vs negative (below).'),
   ('Opportunistic switchers', 'Use coupons or sales within the evoked set (follow the new slide: promotions = deal hunters).'),
   ('Types of gifting', 'Intergroup · intercategory · intragroup · intrapersonal.'),
   ('Fears blocking innovation', 'Technical complexity (most common), rapid obsolescence, social rejection, physical harm.'),
   ('Brand credibility', 'Trustworthiness + expertise; raises the chance of entering the evoked set.'),
   ('Category knowledge', 'External search is greatest when category knowledge is low.'),
  ],
  t3=[
   ('Adoption model gaps', 'A need often comes before awareness; evaluation happens throughout.'),
  ]),
]

def table(head, rows, cls=''):
    h = ''.join(f'<th>{E(x)}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td data-l="{E(head[i])}">{md(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

total = sum(c['slides'] for c in CH)
ov = [(f"Ch {c['n']}", c['title'], str(c['slides']), f"{round(100*c['slides']/total)}%", c['q'], c['new']) for c in CH]

body = []
for c in CH:
    body.append(f'''<section class="chap" id="ch{c['n']}">
<h2><span class="num">{c['n']}</span>{E(c['title'])}</h2>
<p class="meta">{c['slides']} Dr. Sultan slides · {round(100*c['slides']/total)}% of the doctor's slides · estimated {c['q']} of 50 questions · {E(c['new'])} · <a href="../tr/#{c['sultan']}-1">open the slides</a></p>
<h3 class="t t1">Tier 1 · Dr. Sultan slides <span>highest</span></h3>
{table(['Topic','What to know','Exam clue'], c['t1'], 'k3')}
<h3 class="t t2">Tier 2 · Pearson slides <span>lower</span></h3>
{table(['Topic','Point'], c['t2'], 'k2')}
<h3 class="t t3">Tier 3 · Textbook only <span>lowest</span></h3>
{table(['Topic','Point'], c['t3'], 'k2')}
</section>''')

nav = ''.join(f'<a href="#ch{c["n"]}">Ch {c["n"]}</a>' for c in CH)
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Final summary & relative importance · MKT301</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap">
<style>
:root{{--bg:#EEF5F3;--surface:#fff;--ink:#16120E;--muted:#56615E;--line:rgba(22,18,14,.14);--red:#D3241A;--coin:#E9A800;--pipe:#1C8F3B;--blue:#2A6FDB;--edge:#16120E;--shade:#16120E;--zebra:#F6FAF9}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0D1316;--surface:#162126;--ink:#F2EEE6;--muted:#9DAAA7;--line:rgba(242,238,230,.16);--red:#FF5544;--coin:#FFC93C;--pipe:#43C96A;--blue:#6FA4FF;--edge:#34454B;--shade:#04070A;--zebra:#1A272D;color-scheme:dark}}}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-padding-top:110px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Archivo",system-ui,sans-serif}}
a{{color:inherit}}
.wrap{{max-width:1100px;margin:0 auto;padding:0 16px}}
header.top{{background:#1C1915;color:#E8E1D3;position:sticky;top:0;z-index:5}}
header.top .wrap{{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;min-height:56px;padding-top:6px;padding-bottom:6px}}
header.top b{{flex:1 1 200px}}
header.top a{{color:#CFA54A;text-decoration:none;font-size:15px}}
nav.ch{{display:flex;gap:8px;flex-wrap:wrap;width:100%}}
nav.ch a{{border:1px solid #CFA54A;border-radius:3px;padding:2px 8px;font-size:14px}}
h1{{font-size:clamp(28px,5vw,42px);line-height:1.15;margin:28px 0 8px}}
.btns{{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 6px}}
.btn{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:2px solid var(--edge);border-radius:4px;background:var(--surface);box-shadow:3px 3px 0 var(--shade);text-decoration:none;font-weight:600}}
.btn.primary{{background:var(--red);border-color:var(--red);color:#fff}}
.btn[lang=ar]{{font-family:"IBM Plex Sans Arabic","Archivo",sans-serif}}
h2{{font-size:24px;margin:0 0 4px;display:flex;align-items:center;gap:12px}}
h2 .num{{font-weight:900;background:var(--red);color:#fff;min-width:40px;height:40px;display:inline-grid;place-items:center;border-radius:4px}}
.block,.chap{{background:var(--surface);border:2px solid var(--edge);box-shadow:4px 4px 0 var(--shade);padding:18px;margin:22px 0}}
.meta{{color:var(--muted);margin:0 0 6px;font-size:15px}}
h3.t{{font-size:17px;margin:18px 0 8px;padding-left:10px;border-left:6px solid}}
h3.t span{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-left:6px}}
h3.t1{{border-color:var(--red)}} h3.t2{{border-color:var(--coin)}} h3.t3{{border-color:var(--muted)}}
.tw{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}}
th{{background:var(--ink);color:var(--bg);font-weight:700;white-space:nowrap}}
tbody tr:nth-child(even){{background:var(--zebra)}}
table.k3 td:first-child,table.k2 td:first-child{{font-weight:700;width:22%}}
table.k3 td:last-child{{width:30%;color:var(--muted)}}
.legend{{font-size:15px;color:var(--muted)}}
@media (max-width:700px){{.block,.chap{{padding:14px}} table.k3 thead,table.k2 thead{{display:none}} table.k3 tr,table.k2 tr{{display:block;padding:8px 0;border-bottom:1px solid var(--line)}} table.k3 td,table.k2 td{{display:block;width:auto!important;border:0;padding:2px 6px}} table.k3 td:last-child:not(:empty)::before{{content:"Exam clue: ";font-weight:700;color:var(--ink)}} th,td{{padding:7px 8px}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap"><b>MKT301 · Final summary</b><a href="../">Home</a><a href="../tr/#sg-1" lang="ar">دليل المذاكرة بالعربي</a><nav class="ch">{nav}</nav></div></header>
<main class="wrap">
<h1>Final summary & relative importance</h1>
<p class="meta">Chapters 2, 3, 6, 7, 9, 14 · Thursday 24 December 2026, 8:00 AM · 50 multiple-choice questions. Built from the MKT301 Final Study Guide.</p>
<div class="btns"><a class="btn primary" href="../tr/#sg-1" lang="ar" dir="rtl">افتح دليل المذاكرة في القارئ بالعربي</a><a class="btn" href="../downloads/MKT301-Final-Study-Guide-Ch2-14.pdf?v=2" download="MKT301-Final-Study-Guide-Ch2-14.pdf" data-dl="MKT301-Final-Study-Guide-Ch2-14.pdf">Download the guide (PDF)</a></div>

<section class="block">
<h2>Relative importance of the sources</h2>
{table(['Tier','Source','Weight','How to use it'], [
 ('1','Dr. Sultan 2026 slides','Highest','The doctor said he only asks what he explained in lecture, and his questions are scenario-based. Learn every row marked ★ first.'),
 ('2','Pearson slides','Lower','Older points that are not in the new slides. Read after Tier 1.'),
 ('3','Textbook only','Lowest','Not in either slide deck. Read last, only if time is left.'),
], 'k2')}
<p class="legend">★ = high-yield: a concept with a look-alike pair or an exam clue in the guide.</p>
</section>

<section class="block">
<h2>Relative importance of the chapters</h2>
{table(['Chapter','Title','Dr. Sultan slides','Share','Estimated questions','Note'], ov)}
<p class="legend">Estimate only: it splits the 50 questions by how many slides the doctor gave each chapter. The doctor did not announce a split.</p>
</section>

{''.join(body)}
</main>
<script>
document.addEventListener('click',async function(e){{var a=e.target.closest&&e.target.closest('a[data-dl]');if(!a)return;e.preventDefault();var t=a.textContent;try{{a.textContent='...';var r=await fetch(a.href,{{cache:'no-store'}});var b=await r.blob();var f=new File([b],a.getAttribute('data-dl'),{{type:'application/octet-stream'}});var u=URL.createObjectURL(f);var l=document.createElement('a');l.href=u;l.download=a.getAttribute('data-dl');document.body.appendChild(l);l.click();l.remove();setTimeout(function(){{URL.revokeObjectURL(u)}},60000);}}catch(err){{location.href=a.href;}}finally{{a.textContent=t;}}}});
</script>
</body>
</html>
'''
import os
os.makedirs('/home/claude/mktestwebsite/site/summary', exist_ok=True)
open('/home/claude/mktestwebsite/site/summary/index.html','w',encoding='utf-8').write(page)
print('ok', total, len(page))
