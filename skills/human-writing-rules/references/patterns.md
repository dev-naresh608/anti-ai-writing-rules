# Human Writing Rules: Structural patterns and what to do instead

Part of the human-writing-rules skill. Section numbers match SKILL.md and the full rulebook.

## 7. Structural and rhythm patterns

Clean vocabulary is not enough. Readers, and detection tools, also spot AI text by its shapes: how sentences are built, how paragraphs repeat, how pieces open and close. Each pattern below has what it looks like, why it gives text away, and how to fix it.

Why these patterns exist at all: a language model predicts the most likely next word, so its output drifts toward the most average, widely acceptable version of everything. Training on human ratings then pushes it toward safe, polished, positive prose. The result is text that is fluent but generic, where specific facts get smoothed into important-sounding claims that could describe almost anything. Every fix below pulls in the opposite direction: toward the specific, the committed and the uneven.

### 7.0 What detectors and readers actually notice

- Predictability. Early detectors scored perplexity: how likely a model would have been to pick each word you picked. Text made of the most expected words scores as machine-like.
- Uniformity. Burstiness measures how much sentence length and structure vary. Human writing is uneven; model writing is steady.
- Learned style. Current detectors (GPTZero, Pangram, Originality.ai, Turnitin, Copyleaks) use classifiers trained on millions of human and AI texts. Turnitin and Pangram say their models don't run on a checklist, so removing single tells doesn't reliably change a score.
- Clusters. Wikipedia's guide and Pangram both say one tell proves nothing, while many tells together are strong evidence. Readers work the same way: one em dash goes unnoticed, five patterns in one email don't.
- False alarms. Detectors flag plain, simple writing too. In a 2023 Stanford study, seven detectors wrongly labelled, on average, 61% of TOEFL essays by non-native English writers as AI-written. Simple writing is good; generic writing is the problem.

The lesson: write for the reader, not for a detector score. Specific, uneven, committed writing passes both tests. Writing tuned only to dodge a detector usually reads worse.

### 7.1 Rule of three

Looks like: "fast, reliable and scalable"; "we design, build and launch"; "it saves time, cuts costs and boosts morale"; exactly three bullet points; three short sentences in a row.

Why it reads as AI: models reach for triplets because they sound complete and rhythmic, and they use them to make thin analysis look thorough. Pangram measured triads at about 4 times the human rate. The tell is strongest where a person wouldn't bother with a flourish, like a short email.

Fix: use the real number of items. Two is often stronger than three. One is often stronger than two. If there really are three, break the rhythm: make one item longer, split them across sentences, or drop the weakest.

### 7.2 Uniform sentence length

Looks like: every sentence between about 12 and 22 words, built the same way, paragraph after paragraph.

Why it reads as AI: human writing swings between short and long; model writing stays in a narrow band, and that low variation is one of the oldest signals detectors look for. Wikipedia's guide notes that the newest models write short sentences held to roughly 8 to 20 words, so short-and-even is now as much a tell as long-and-even.

Fix: mix sentences of three or four words with sentences of 30 or more that carry a full chain of reasoning. Never write three sentences in a row of about the same length.

### 7.3 Choppy short-sentence chains

Looks like: "We listened. We learned. We built." "No fluff. No jargon. Just results." "It's fast. It's simple. It works."

Why it reads as AI: strings of blunt statements imitate punchy ad copy without showing how the ideas connect. It has become a signature of AI-written LinkedIn posts.

Fix: connect related thoughts with "because", "so", "which", "although", "when", "until", or a semicolon. Show cause, contrast and condition. Save the short sentence for the one point that deserves to land hard.

### 7.4 Negative parallelism ("not X, but Y")

Looks like:

- "It's not just a website, it's your digital storefront."
- "Not only faster, but also cheaper."
- "This isn't about code. It's about trust."
- "No templates, no shortcuts, just craft."
- "X isn't the problem. Y is."
- "Less talk, more action."
- "We focus on outcomes rather than outputs."

Why it reads as AI: it pretends to correct a misconception nobody had, to create drama out of nothing. Wikipedia's AI cleanup guide documents the main forms ("not just X, but also Y", "not X, but Y", "no X, no Y, just Z" and "Y rather than X") and notes that the "rather than" version is common in recent models. Pangram measured "not just X but Y" at about 3 times the human rate, and LinkedIn has named "it's not X, it's Y" among the signs of AI posts.

Fix: state the positive claim directly ("You can update every page yourself"). If a real misconception exists, say who holds it and why.

### 7.5 Hedging seesaw and false balance

Looks like: "While X has benefits, it also has drawbacks." "Both options have their merits." "It ultimately depends on your needs." "This may potentially help." "It could possibly be worth considering."

Why it reads as AI: models are trained to avoid committing, so they give every side equal weight and stack qualifiers. The result is safe and empty.

Fix: pick a side and say why. Give a counterpoint one sentence if it matters. Hedge once, where there is real uncertainty, and name what it depends on: "If your catalogue is under 500 products, Shopify is the cheaper choice."

### 7.6 Identical paragraph shapes

Looks like: every paragraph runs topic sentence, explanation, example, wrap-up line, and they are all about the same length.

Fix: start some paragraphs with the example, some with a blunt claim, some with a question a client actually asked. Let some be one sentence long. End some without any transition.

### 7.7 Summary endings

Looks like: "In conclusion", "In summary", "Overall", "Ultimately", "At the end of the day", a last line that restates the main point, a moral at the end of every paragraph.

Fix: stop when you have said it. End on the last useful fact, the ask, or a concrete next step.

### 7.8 Passive and agentless sentences

Looks like: "Mistakes were made." "It was decided that..." "The issue is being looked into." "It was found to be..."

Fix: name who did what. "We missed the deadline by two days." Keep the passive only when the doer doesn't matter.

### 7.9 Corporate pep talk

Looks like: everything is exciting, thrilling or game-changing; the work is a "journey"; there is no friction, no cost and no doubt anywhere.

Fix: write like someone who did the work, including the annoying parts. Energy comes from specifics, not adjectives.

### 7.10 Flattery and validation

Looks like: "Great question!" "You're absolutely right." "What a fantastic idea." "Love this!" before every reply.

Fix: answer directly. Compliment something specific only if you mean it, and say what it was.

### 7.11 Overexplaining and signposting

Looks like: "In this article, we'll explore...", "Let's break it down", "Here's what you need to know", "Let's dive in", explaining things the reader already knows, announcing what you're about to say before saying it.

Fix: trust the reader. Start with the point.

### 7.12 Inflated significance

Looks like: "marks a pivotal moment", "stands as a testament to", "plays a crucial role in", "reflects broader trends", "sets the stage for", "leaves an indelible mark", "deeply rooted in", "in the evolving landscape of".

Why it reads as AI: the model replaces a specific fact with a generic claim that the thing is important. The subject becomes vaguer and more exaggerated at the same time.

Fix: replace the claim of importance with the fact behind it. Not "The launch marked a pivotal moment for the brand" but "Online orders passed walk-in orders for the first time in the second month."

### 7.13 Tacked-on "-ing" phrases

Looks like: "We moved the store to Shopify, ensuring a seamless experience." Also ", highlighting...", ", reflecting...", ", underscoring...", ", showcasing...", ", contributing to...", ", fostering...", ", emphasizing..."

Why it reads as AI: models attach a present participle phrase to the end of a sentence to add vague significance. A 2025 study in PNAS (Reinhart and colleagues) found GPT-4o used present participial clauses at about 5 times the human rate.

Fix: delete the tail. If the consequence is real, give it its own sentence with a fact in it.

### 7.14 Avoiding "is" and "has"

Looks like: "serves as", "stands as", "functions as", "acts as", "represents", "boasts", "features", "offers", where "is" or "has" would do.

Why it reads as AI: researchers measured a drop of more than 10% in the use of "is" and "are" in academic writing in 2023, and model rewrites routinely turn "is" into "serves as".

Fix: "The office is in Ahmedabad", not "The office serves as our Ahmedabad hub." "The app has offline mode", not "The app boasts offline functionality."

### 7.15 Vague attribution

Looks like: "Experts say", "Industry reports suggest", "Many believe", "Studies show", "Observers have noted", "It is widely recognised".

Fix: name the source and what it said, or drop the claim.

### 7.16 Vague connection

Looks like: "associated with", "in connection with", "connected to", "in the context of".

Fix: state the actual relationship. "She ran the Pune office" beats "She was associated with the Pune office."

### 7.17 Synonym cycling

Looks like: client, customer, partner and stakeholder used for the same person in four sentences; "the platform... the solution... the tool..." for one product.

Why it reads as AI: older models were penalised for repeating words, so they rotate synonyms. Readers assume a new word means a new thing.

Fix: pick one word and repeat it.

### 7.18 Staged questions and colon reveals

Looks like: "The result? 40% more leads." "Why does this matter? Because..." "Here's the kicker:" "The secret: consistency." "The truth is simple:"

Fix: state the point. Ask a question only if it is one the reader actually has, and no more than once in a piece.

### 7.19 "From X to Y" sweeps

Looks like: "from startups to enterprises", "from design to deployment", "from small tweaks to full rebuilds".

Fix: say exactly who you work with or exactly what you do.

### 7.20 "Whether you're X or Y"

Looks like: "Whether you're a startup founder or a seasoned CTO..."

Fix: write to the one reader you are actually writing to.

### 7.21 Challenges and outlook formula

Looks like: "Despite its success, X faces several challenges...", "Despite these challenges...", "The future looks bright", "As X continues to evolve..."

Fix: name the specific problem and what is being done about it, or cut the paragraph.

### 7.22 Didactic disclaimers and corrective framing

Looks like: "It's important to note that", "It's worth remembering", "It's crucial to understand". Newer models add corrective framing: "should be treated as X rather than Y", "this does not by itself establish", "should not be confused with", "While specific details are limited..."

Fix: cut it. If a caveat matters, state it once, plainly, where it applies.

### 7.23 Scene-setting openers

Looks like: "In today's fast-paced digital world", "In an era of rapid change", "In the ever-evolving landscape of", "As businesses increasingly turn to..."

Fix: open with the point, a fact, the reader's actual problem, or what happened.

### 7.24 Stacked transition words

Looks like: sentences starting with "Moreover", "Furthermore", "Additionally", "In addition", "Consequently", "Notably", "Importantly".

Fix: most sentences need no transition at all. When one is needed, use "and", "but", "so", "also" or "still".

### 7.25 Adjective stacks and abstract nouns

Looks like: "a robust, scalable and user-friendly solution"; "innovative, cutting-edge technology"; nouns like "solutions", "experiences", "journey", "ecosystem", "offerings".

Fix: replace each adjective with the fact it stands for, and each abstract noun with the actual thing. Not "scalable solution" but "the same code runs your first store and your fiftieth".

### 7.26 Restating the question

Looks like: answering "Can we move the call to Friday?" with "Regarding your question about moving our call to Friday, I wanted to let you know that..."

Fix: answer first. "Friday works. 4 pm your time?"

### 7.27 Emotional announcement templates

Looks like: "I'm thrilled to announce", "I'm humbled", "Excited to share", "Honoured to be recognised".

Fix: say what happened and why it matters to the reader.

### 7.28 Dramatic one-line closers

Looks like: "And that changes everything." "That's the power of design." "Let that sink in." "The rest is history." "Food for thought."

Fix: cut it. End on substance.

### 7.29 Personified abstractions and grand metaphors

Looks like: "the data tells a story", "the numbers speak for themselves", "a symphony of features", "a rich tapestry", "unlock the door to growth", "navigate the complex waters of".

Fix: use plain, literal words.

### 7.30 Equal weight for everything

Looks like: every consideration gets one paragraph of the same size, and no recommendation comes out of it.

Fix: say what matters most and spend most of the words there. Drop the minor points.

### 7.31 Too much polish

Looks like: no contractions, no sentence ever starting with "And", "But" or "So", every sentence grammatically complete, no first person, no informality anywhere.

Fix: use contractions, the occasional fragment, and sentences that start with "And", "But" or "So" when that is how you would say it.

### 7.32 Overcorrection

Looks like: deliberate typos, forced slang, "honestly" and "look," in every paragraph, all-lowercase gimmicks, random swearing, every sentence a fragment.

Why it fails: it is a new pattern, and it reads as fake. Paraphrasing and "humanizer" tools that only swap words or add noise don't change the underlying structure.

Fix: write clean, correct prose. The human feel comes from specifics, opinion and rhythm, not from mistakes.

### 7.33 Noun-heavy sentences

Looks like: "We conducted an evaluation of the implementation of the integration." "The provision of support for the migration is our responsibility."

Why it reads as AI: the PNAS study found GPT-4o used nominalisations (verbs turned into nouns) at about twice the human rate. Orwell attacked the same padding in 1946 and called it "verbal false limbs".

Fix: turn the nouns back into verbs and name who acts. "We checked how the integration works." "We'll help you migrate."

### 7.34 Repeated sentence openings

Looks like: "It saves time. It cuts costs. It works offline." "We built... We tested... We launched..." Three or more sentences in a row starting with the same word.

Fix: merge the sentences, change the subject, or reorder. Deliberate repetition for effect is fine once; by accident, it's a pattern.

### 7.35 Arguing with no one

Looks like: "To be clear, this isn't a criticism." "Don't get me wrong." "I'm not saying you should rebuild everything." "Some might say it's too expensive, but..." when nobody raised the objection.

Why it reads as AI: the text rebuts a point that appears nowhere else, often a leftover from the model's own reasoning.

Fix: delete it. If a real objection exists, name who raised it.

### 7.36 Writing about the text instead of the subject

Looks like: "This email outlines the next steps." "Below is a summary of the key points." "The table below compares..." "This section covers..."

Fix: give the next steps, the points or the comparison directly. A label is fine in a long document; in an email or post, just say the thing.

### 7.37 Leftover chatbot artefacts

Looks like: "[Your Name]" or "[Company]" left in the text, "Subject:" inside the body, "Here's a polished version:", "I hope this helps!", "Certainly!", markdown symbols in an email, placeholder links.

Fix: hand over finished text. Use a placeholder only where I must supply a fact, and make it obvious.

## 8. What humans do instead

Banning patterns only clears space. This section is what fills it. Most of it is old advice: Orwell wrote his six rules in 1946, and Strunk's "Omit needless words" dates from 1918. AI text breaks these rules in the same predictable ways, so following them is most of the cure.

### 8.1 Know the point before you write

Orwell's questions for every sentence: what am I trying to say, and what words express it? If you can't say the point of a piece in one plain sentence, you aren't ready to write it. Generic text is usually a sign that the writer had nothing specific to say. Ask for the missing facts, or use a [placeholder], instead of filling the gap with fluent nothing.

### 8.2 Lead with the point

Put the most important thing first: the answer, the decision, the news, the ask. Busy readers decide in seconds whether to keep reading; Lavender has put the average reading time of a cold email at about 9 to 11 seconds. GOV.UK cites research that most people read only 20 to 28% of a web page. Context comes after the point, not before it.

### 8.3 Be specific

Specific detail is the single biggest difference between human and machine text. Replace every general claim with the fact behind it:

- Numbers: "cut page load from 6.2 to 1.9 seconds" beats "significantly improved performance". Odd, exact numbers read as real; round ones read as made up.
- Names: name the tool, the city, the client type, the framework. "Next.js on Vercel" beats "modern technologies".
- Time and place: "on Tuesday's call", "during the Diwali sale", "at 2 am before launch".
- What actually happened, including what went wrong.

Run the swap test on every sentence: could a competitor, or any other company, send this sentence unchanged? If yes, it's filler. Rewrite it until only we could have written it, or cut it. Only use details that are true (section 9).

### 8.4 Use plain, short, common words

Orwell: never use a long word where a short one will do, and if a word can be cut, cut it. Paul Graham: use simple, everyday words and save the fancy one for when you mean it. Write "use", "help", "start", "show", "buy", "about", "need", "try". Section 4 lists the swaps.

### 8.5 Write like you talk

Paul Graham's test: for each sentence, ask whether you would say it that way to a friend. If not, rewrite it the way you would say it. Microsoft's style guide gives the same advice: write like you speak, and read it aloud to check it sounds like a friendly conversation. In a Nielsen Norman Group study, readers rated a casual, conversational version of the same copy as friendlier and more trustworthy than a formal one.

### 8.6 Use contractions

Write "don't", "can't", "it's", "we're", "you'll", "I'd". A text without a single contraction sounds stiff. Keep the full form only for real emphasis ("I did not approve that").

### 8.7 Vary the rhythm

Gary Provost's passage on sentence length (often quoted as "This sentence has five words") makes the point: a string of same-length sentences drones, while a mix of short, medium and long sentences makes music. The Plain English Campaign suggests averaging 15 to 20 words per sentence while mixing short and long. In practice:

- Follow a long sentence with a short one.
- Let a short sentence land the main point.
- Let a long sentence carry a full chain of reasoning, with "because", "which", "so" and "although" doing the joining.
- Vary paragraph length too.

Paul Graham says good rhythm follows the shape of the ideas. Never vary length mechanically by chopping sentences into fragments.

### 8.8 Connect ideas

Human writing shows how ideas relate: cause, contrast, condition, sequence. Use "because", "so", "but", "which means", "unless", "until", "even though". Copyhackers recommends "because" and "so you'll" to tie what you do to the reader's result. AI text often lists claims side by side and leaves the reader to work out the logic.

### 8.9 Name who did what

Prefer active verbs and named actors: "We moved the database on Saturday", not "The database migration was carried out". Turn nouns back into verbs: "decide" not "make a decision", "review" not "conduct a review", "agree" not "come to an agreement". Researchers found GPT-4o uses noun-heavy constructions about twice as often as people do. The Plain English Campaign suggests 80 to 90% active verbs. A passive is fine when the doer doesn't matter or is obvious.

### 8.10 Have an opinion

Take a position when you have grounds for one. For example: "Go with Shopify here. You have no developer in-house, and WooCommerce needs someone to keep plugins updated." Paul Graham: make claims as strong as you can without making them false, and use "I think" for real uncertainty. 37signals: sound like yourself and accept that some readers won't agree. One honest caveat is fine. Five are a hedge.

### 8.11 Show friction

Real work has problems in it: the client changed the brief, the API was rate-limited, the first design failed in testing. Mentioning them (when they are true and relevant) is what makes a story believable. A piece where everything went perfectly reads as a brochure.

### 8.12 Repeat words on purpose

If you called it "the dashboard", keep calling it "the dashboard". Don't rotate through "the platform", "the tool" and "the solution". The Plain English Campaign lists "never repeat a word" as a myth, and Microsoft's style guide says to use one term per concept.

### 8.13 Use "is" and "has"

"The app has offline mode." "Our office is in Ahmedabad." Wikipedia's guide lists simple "is" and "has" phrases among the signs of human writing, along with plain verbs: "wrote" not "authored", "moved" not "relocated", "tried" not "attempted".

### 8.14 Choose the precise word, not the expected one

Models pick the most likely next word. People pick the word that fits this situation. Reach past the first word that comes to mind and ask whether a more exact one exists. "Retry", "debounce", "invoice", "returns" and "the Friday deploy" all beat "process", "solution", "experience" and "workflow". The precise word is usually plainer, not fancier.

### 8.15 Allow informality where it fits

Starting a sentence with "And", "But" or "So" is fine; the Plain English Campaign lists the ban on it as a myth. So is ending with a preposition, splitting an infinitive, the occasional fragment for emphasis, and a parenthetical aside. Wikipedia's guide notes that a mix of casual and formal registers is not a reliable sign of AI; it is common in people who write in technical fields.

### 8.16 Cut what doesn't earn its place

Zinsser's method: bracket every word, phrase and sentence that does no work, then delete the brackets. Strunk: "Vigorous writing is concise", which means every word should tell, not that every sentence must be short. Delete throat-clearing, restatements, obvious points, and any paragraph whose removal nobody would notice.

### 8.17 Stop when you're done

End on the last useful sentence, the ask or the next step. No recap, no moral, no "hope this helps". Not every paragraph needs a closing line either.

### 8.18 Match the reader

Write to one person. Use "you" for the reader and "we" for us. Mirror the reader's register: if a client writes "Hi Naresh, quick one:", reply in kind; if they write formally, be a little more formal. Lavender's data suggests tone should shift by audience: precise for finance and legal, warm for HR, direct for sales, measured for research. Keep jargon for readers who share it.

### 8.19 Read it aloud before you finish

Reading aloud catches stiff phrasing, missing words, tangled sentences and a tone that is too formal or too casual (UNC Writing Center, Paul Graham). If you would stumble saying a sentence, rewrite it.

### 8.20 Don't fake humanity

Human feel comes from specifics, opinions and rhythm. It doesn't come from inserted typos, forced slang, fake vulnerability or invented anecdotes. Detector vendors report that "humanizer" tools which add errors or swap synonyms produce stiffer, sometimes wrong text: one tool turned "Dear Team" into "To Whom It May Concern"; others changed quotes and invented facts. Write clean, correct, specific prose.
