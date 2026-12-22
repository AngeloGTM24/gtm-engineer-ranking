# How the GTM engineer ranking works: all 65 questions

By Steven Brady · last updated 18 December 2026

I ranked 3,392 GTM engineers by asking 65 yes or no questions about what each person has built. This is every question, why it’s there, what counts as a yes, and how the answers turn into a rank.

Much of the structure is built on Clay’s [How to hire a GTM engineer](https://www.clay.com/blog/how-to-hire-a-gtm-engineer) by Julia Govberg, and the attachments in it: the Clay, OpenAI and Webflow job descriptions, The Kiln’s interview guide and Clay’s three take-home examples. Most questions trace back to one of them. They’re all listed under [Sources](#sources).

## How a profile becomes a rank

1. **Read the profile.** A scraper pulls the public LinkedIn profile and recent posts.
2. **Ask 65 questions.** Jev, a model from TypeSafe, answers each one with the probability that the answer is yes.
3. **Average each section.** 54 questions sit in four sections. Each section is the average of its answers, worth up to 25 points.
4. **Take off penalties.** 6 flags can remove up to 25 points between them. The other 5 flags are recorded and never change the score.
5. **Scale by current work.** The total is multiplied by a number between 0.5 and 1, set by `builds_now`. Someone who clearly builds GTM systems today keeps the full score. Someone who clearly doesn’t keeps half.
6. **Add peer points.** Up to 10, for GTM engineers commenting on your posts. Then everyone is sorted.

| Section | Questions | Most one question can add | Median score | What it asks |
| --- | --- | --- | --- | --- |
| Role | 10 | 2.5 points | 14.4 of 25 | Is this your job, and have you worked near sales, marketing and ops? |
| Funnel | 14 | 1.8 points | 9.1 of 25 | Which parts of the funnel have you built? |
| Technical depth | 15 | 1.7 points | 9.8 of 25 | How deep do code, APIs, CRM and AI go? |
| Shipping and results | 15 | 1.7 points | 12.0 of 25 | Did it ship, did it move a number, can anyone see it? |
| Penalties | 6 | 4.2 points off each | 2.2 off | Are there signs the building isn’t there? |

The median person scores 38 out of 100. The median in the top 200 is 66, and the highest is 80.

Every question in a section counts the same. I tried fitting weights to my own grades, and with 39 graded people it did worse than equal weights.

## What Jev does

Jev reads the profile and returns a number for each question. It writes no prose and gives no reasons. TypeSafe calls this question type a Noul: a single number from 0 to 1, where 0 means no and 1 means yes.

Each question has three parts: the question itself, what a yes looks like, and what a no looks like. Here is one exactly as it is sent:

```json
"inbound_routing": {
  "type": "noul",
  "instructions": "Have they built inbound lead routing or speed-to-lead systems?",
  "criteria": {
    "true": "Form-to-rep routing, round robin, speed-to-lead",
    "false": "Nothing in the profile shows this"
  }
}
```

If Jev answers 0.81, that person gets 81% of the points for inbound routing. There is no cutoff, so a “maybe” earns less than a “clearly yes”.

- **The method is the same for all 65.** Jev sees the whole profile for every question. It isn’t pointed at one field. The “Where it shows up” column below is where the evidence usually sits.
- **Silence counts as a no.** Outside the Role section, the no case is always “Nothing in the profile shows this”. The score measures what you’ve shown, so skills you left off your profile score low.
- **An answer near 0.5 means ****Jev can’t tell****.** It says nothing about skill level.
- **Code does the math.** Jev never sees the score, the rank or anyone else’s profile.
- **The model version is pinned** to `jev-1.14.0`, so everyone gets the same judge.

## Data sources

Nearly everything comes from public LinkedIn pages, read through HarvestAPI on Deepline. Profiles were re-read on 14 December 2026. Posts and comments were read on 18 November. The separate social list used a fresh read of posts and commenters from the last 30 days on 14 December. On 16 December I read every post from the last 30 days, and every comment on them, for the top 300 on this list.

| What Jev reads | How much of it | People who had it, of 3,392 |
| --- | --- | --- |
| Headline | All of it | 3,390 |
| Work history | Up to 12 roles: title, company, dates | 3,337 |
| Role descriptions | First 1,500 characters of each | 2,815 |
| Skills | Up to 30 | 3,151 |
| About | First 3,000 characters | 2,713 |
| Their own recent posts | Up to 10 from the last six months, first 900 characters of each, with reaction and comment counts | 1,905 |
| Comments on a few well-known GTM creators | Where I had already collected them | 985 |
| GitHub repos | Only where a GitHub was already on file | Under 30 |

Name, photo and location aren’t sent as fields, though someone may mention them in their own About.

When I regrade one person, I also read their GitHub and personal site if I have the links, and the note on their page says so. One person went from #735 to #32 that way, because the builds were on their site and missing from LinkedIn.

## Role: 10 questions

Do they do this job now, and have they worked close enough to revenue teams to build the right thing? Each answer is worth up to 2.5 points. Median and Top 200 show the typical Jev answer out of 100.

| Question | Why it’s there | Counts as yes / no | Where it shows up | Median | Top 200 |
| --- | --- | --- | --- | --- | --- |
| **1. Builds now.** Is their current role hands-on building the systems a sales, marketing or revenue team runs on? | The whole list is about building. This one also scales the total score. | **Yes:** owns Clay tables, enrichment, routing, CRM automation, outbound infrastructure or sales agents for a team. **No:** sells, markets or recruits using tools, product software engineer, reporting-only analyst. | Current role title and description | 76 | 94 |
| **2. Title matches the work.** Do their current duties match a GTM engineer title (building, not selling or booking meetings)? | Catches title inflation. Plenty of “GTM Engineers” are running SDR work. | **Yes:** title and duties both say build. **No:** GTM Engineer title over SDR or agency sales duties. | Title against the role description | 74 | 92 |
| **3. Ops roots.** Have they worked in sales ops, revenue ops, marketing ops or GTM systems? | Clay’s hiring guide says most of the best come from ops. Alexander DeMoulin, Intercom’s director of RevOps, calls no ops experience a red flag. | **Yes:** a past or current ops or systems seat. **No:** no ops seat anywhere. | Past titles | 95 | 99 |
| **4. Sales seat.** Have they sat in a sales seat, or worked embedded with reps day to day? | Intercom’s Alexander DeMoulin wants someone who “has sat in the sales seat before”. You build better when you’ve lived the problem. | **Yes:** SDR, AE, sales engineer or growth seat, or builds done with reps. **No:** never near a seller. | Past titles, role descriptions | 62 | 76 |
| **5. Marketing ops.** Have they built marketing systems: marketing automation, lead lifecycle, attribution, campaign ops? | Webflow’s GTM engineer post asks for it. | **Yes:** Marketo, HubSpot marketing, Pardot, lifecycle stages, attribution. **No:** none. | Role descriptions, skills | 43 | 87 |
| **6. Customer success ops.** Have they built post-sale systems: onboarding, renewals, health scores, expansion signals? | Clay’s own job post covers work after the sale. Most people skip it, so it separates. | **Yes:** post-sale or CS workflows named. **No:** none. | Role descriptions | 11 | 22 |
| **7. Sales and marketing both.** Has one of their projects served both sales and marketing teams? | The Kiln’s interview guide asks about it. Shared systems are where most handoffs break. | **Yes:** a shared lead flow, handoff or routing project. **No:** only one side. | Role descriptions | 55 | 88 |
| **8. Works with GTM leaders.** Do they describe working with GTM leaders to turn business goals into systems? | Clay, Webflow and OpenAI all ask for it in their job posts. | **Yes:** partnered with sales leadership, gathered requirements. **No:** took tickets only. | Role descriptions, About | 47 | 80 |
| **9. Four or more years.** Do they have 4+ years in GTM systems, revenue ops, sales architecture or engineering? | All three job posts ask for 4+ years. | **Yes:** 4+ years across those seats. **No:** under 4. | Role dates | 36 | 70 |
| **10. Fast-moving company.** Have they done this at a fast-growing startup or scale-up? | Clay’s job post asks for it. The pace changes what you learn to build. | **Yes:** seed to growth-stage company, hypergrowth named. **No:** only large, slow-moving companies. | Company names, role descriptions | 67 | 81 |

## Funnel: 14 questions

Which parts of the funnel have they built? Each answer is worth up to 1.8 points. From here on, a no always means nothing in the profile shows it.

| Question | Why it’s there | Counts as yes | Where it shows up | Median | Top 200 |
| --- | --- | --- | --- | --- | --- |
| **11. Whole funnel.** Does their work cover two or more funnel stages beyond outbound? | Clay’s job post and two of its three take-homes are about work other than outbound. | Outbound plus inbound, scoring, opportunities or post-sale | Role descriptions, About | 74 | 96 |
| **12. Inbound routing.** Have they built inbound lead routing or speed-to-lead systems? | It’s the subject of Clay’s inbound take-home. | Form-to-rep routing, round robin, speed-to-lead | Role descriptions | 22 | 64 |
| **13. Lead scoring.** Have they built lead or account scoring, or ICP fit models? | Shows up in both the inbound and outbound take-homes. | Scoring models, ICP tiers, fit grades | Role descriptions, posts | 25 | 92 |
| **14. Intent signals.** Have they built outbound or alerts triggered by intent or buying signals? | Clay’s outbound take-home wants outreach triggered by a real intent to buy. | Job changes, funding, hiring, web visits or product usage as triggers | Role descriptions, posts | 31 | 86 |
| **15. Enrichment waterfalls.** Have they built enrichment pipelines across several data providers? | A core GTM engineering build, named in Clay’s guide. | Waterfalls, fallback providers, enrichment in Clay | Role descriptions, posts | 28 | 72 |
| **16. Outbound infrastructure.** Have they built outbound infrastructure: domains, inboxes, deliverability, sequencing at scale? | Clay’s guide lists ignoring deliverability as a red flag. | Domains, warmup, deliverability, sequencers | Role descriptions, skills | 27 | 49 |
| **17. Opportunity management.** Have they built opportunity or pipeline management workflows (stages, deal desk, next steps)? | A main part of Clay’s own GTM engineer job. | Opportunity workflows, stage automation, deal desk | Role descriptions | 42 | 77 |
| **18. Forecasting.** Have they built forecasting or pipeline reporting systems? | In both the Clay and Webflow job posts. | Forecast models, Clari, pipeline dashboards they built | Role descriptions | 22 | 71 |
| **19. Handoffs.** Have they built handoffs between teams (SDR to AE, sales to CS)? | One of Clay’s take-homes is about slow SDR to AE handoffs. | Handoff automation, routing between teams | Role descriptions | 28 | 69 |
| **20. ABM.** Have they run account-based systems (6sense, Demandbase, target account lists)? | Webflow’s job post asks for it. | ABM tooling or target account programs | Role descriptions, skills | 18 | 42 |
| **21. Product-led signals.** Have they turned product usage into sales signals (product-qualified leads, usage alerts)? | Clay’s guide calls out product-led companies as their own kind of GTM motion. | PQLs, usage-based routing | Role descriptions | 13 | 17 |
| **22. Data quality.** Have they owned CRM data quality: dedupe, normalisation, hygiene, governance? | Every other system breaks on bad data. Clay’s guide lists ignoring it as a red flag. | Dedupe rules, data governance, cleanup projects | Role descriptions | 26 | 78 |
| **23. Analytics.** Do they analyse GTM data to find what drives results (reply rates, conversion, segments)? | Clay’s reply rate and inbound take-homes test exactly this. | Funnel analysis, conversion studies, dashboards they built | Role descriptions, posts | 52 | 89 |
| **24. Experiments.** Do they run tests: A/B tests, pilots, hypotheses checked against data? | Clay’s guide looks for an experimental mindset. | Named experiments and what they learned | Role descriptions, posts | 18 | 52 |

## Technical depth: 15 questions

How deep do code, APIs, CRM and AI go? Each answer is worth up to 1.7 points.

| Question | Why it’s there | Counts as yes | Where it shows up | Median | Top 200 |
| --- | --- | --- | --- | --- | --- |
| **25. Writes code.** Do they write code or build directly on APIs (Python, JavaScript or TypeScript, SQL, Apex, webhooks, scripts)? | Separates people who can build past a tool’s limits. Carried over from my first version. | Named languages or API builds | Role descriptions, skills, About | 39 | 88 |
| **26. Python or JavaScript.** Do they write Python, JavaScript or TypeScript specifically? | OpenAI’s job post asks for it. | Named, with something built | Skills, role descriptions | 11 | 30 |
| **27. SQL and data.** Do they work in SQL or with product, usage or warehouse data? | In Clay’s own job post. | SQL, dbt, Snowflake, BigQuery, product data | Skills, role descriptions | 16 | 60 |
| **28. Data engineering.** Have they built data pipelines: warehouse syncs, reverse ETL, dbt models? | Clay’s guide includes automating data pipelines in the job. | Census, Hightouch, dbt, warehouse to CRM syncs | Role descriptions | 14 | 20 |
| **29. API integrations.** Have they built custom integrations on third-party APIs? | A technical question in The Kiln’s interview guide. | A named integration they built | Role descriptions, posts | 33 | 79 |
| **30. Connects the stack.** Have they connected several GTM tools into one working stack? | Clay and Webflow both ask for it. | Data moving between named tools they wired up | Role descriptions | 55 | 96 |
| **31. Low-code automation.** Do they build in n8n, Zapier, Make or Workato? | Named by Clay’s guide and The Kiln. | Named workflows in those tools | Role descriptions, skills, posts | 10 | 82 |
| **32. Clay depth.** Do they build seriously in Clay (tables, waterfalls, Claygent, HTTP calls)? | Rippling’s Noah Adelstein calls not knowing modern tools like Clay a red flag. | Clay builds described, a Clay expert or partner badge | Role descriptions, headline, posts | 14 | 59 |
| **33. Salesforce depth.** Do they have hands-on Salesforce building experience (admin, Flow, Apex, data model, integrations)? | Webflow asks for it, and most bigger teams run on it. | Builds in Salesforce | Role descriptions, skills | 8 | 22 |
| **34. HubSpot depth.** Do they build in HubSpot (workflows, custom objects, operations hub)? | A technical question in The Kiln’s guide. | HubSpot builds | Role descriptions, skills | 16 | 74 |
| **35. Modern tools.** Do they use modern GTM tooling such as Clay, n8n or LLM tools in the work itself? | Rippling’s red flag again, asked more broadly. | Clay, n8n, Make, an LLM API, Claude or ChatGPT in their builds | Headline, role descriptions | 88 | 98 |
| **36. LLM agents.** Have they built LLM-powered agents, copilots or AI automations that a revenue team actually uses? | In the OpenAI and Clay job posts. | A named agent or AI workflow in use | Role descriptions, posts | 52 | 93 |
| **37. AI in production.** Has an AI build of theirs gone from prototype to daily use? | OpenAI’s job post wants shipped AI work. Demos are cheap. | Shipped, in production, used by a team | Role descriptions, About | 44 | 84 |
| **38. Full apps.** Have they built full applications or internal tools (web apps, Retool, Lovable, Bolt)? | OpenAI asks for it, and Clay’s guide mentions Lovable and Bolt. | A built app or internal tool | Role descriptions, posts | 38 | 75 |
| **39. Engineering background.** Do they have a software, data or engineering background (degree or past seat)? | Carried over from my first version. A head start on everything above. | CS degree, past engineering or data seat | Past titles, About | 69 | 82 |

## Shipping and results: 15 questions

Did the work ship, did it move a number, and can anyone see it? Each answer is worth up to 1.7 points.

| Question | Why it’s there | Counts as yes | Where it shows up | Median | Top 200 |
| --- | --- | --- | --- | --- | --- |
| **40. Tied to revenue.** Does the profile tie their builds to a revenue or funnel result? | Clay’s test for every build: does it help someone close a deal? | Pipeline, conversion, reply rate, speed to lead or deal velocity, ideally with a number | Role descriptions, About | 52 | 95 |
| **41. Numbers.** Do they give numbers for their impact? | The Kiln asks what outcome the work drove. | “Cut response time 80%”, “$2M pipeline” | Role descriptions | 68 | 96 |
| **42. Shipped for a team.** Have they shipped systems a company’s own team runs on, as an employee or embedded? | Building for people you sit with is a different test from client work. | Built and runs it inside one company | Role descriptions | 68 | 93 |
| **43. Owns the stack.** Do they own a company’s GTM stack end to end, not one tool in it? | Both Clay and Webflow hire for ownership. | “Own our GTM stack”, “architected our revenue systems” | Role descriptions, headline | 42 | 85 |
| **44. Built from scratch.** Have they built a GTM system or function from nothing? | The Kiln asks for the last process you built from scratch. | First or founding GTM, ops or growth seat, “built from scratch” | Titles, role descriptions | 48 | 85 |
| **45. Redesigned a process.** Have they redesigned a GTM process, not only automated an existing one? | The Kiln’s guide tests for strategic thinking. Sometimes the process needs changing before you automate it. | Changed how a team works, not just added a tool | Role descriptions | 51 | 82 |
| **46. Adoption and docs.** Do they write documentation or train teams so their builds get used? | Webflow asks for it. The Kiln asks about builds nobody adopted. | Enablement, documentation, training reps on tools | Role descriptions | 32 | 70 |
| **47. Led projects.** Have they led GTM systems projects or managed others doing this work? | Webflow asks for it. It also tracked my own grades more closely than any other question. | Led a project, managed a team or contractors | Titles, role descriptions | 74 | 95 |
| **48. Self-taught.** Is there evidence they teach themselves new tech? | Clay looks for people willing to learn by tinkering. | A self-taught language, a side build, moved into GTM by building | About, posts | 57 | 78 |
| **49. Built their way in.** Did they move into this from another field by building their way in? | Clay’s guide tells the story of a product designer who did. | Designer, marketer, seller or analyst turned builder | Career order, About | 57 | 76 |
| **50. Side projects.** Do they build things outside their job: tools, templates, open source, experiments? | Clay looks for a hacker mentality. | Named side builds | About, posts, GitHub | 20 | 46 |
| **51. Public proof.** Do they show their work publicly (GitHub, portfolio, write-ups of real builds)? | The easiest thing for a hiring manager to check. | Links or detailed build posts | Posts, About, GitHub | 14 | 64 |
| **52. Shares workflows.** Do they post about automations or workflows they’ve built? | Clay’s guide says this is where to find candidates. | LinkedIn posts or videos walking through a build | Posts | 19 | 72 |
| **53. Active in the community.** Are they active in GTM engineering or RevOps communities? | Clay’s sourcing advice points at communities. It was also one of the closest matches to my own grades. | Clay community, GTM Engineer Lab, RevOps groups, speaking, meetups | Posts, About | 25 | 49 |
| **54. Used Clay on their own pipeline.** Have they used Clay to solve their own team’s problems before joining a GTM engineering seat? | Clay says its best hires came from the kind of people it sells to. | A seller or marketer who built in Clay for their own pipeline | Earlier role descriptions | 15 | 32 |

## Flags: 11 questions

Here a yes is a warning. The share column shows how many of the 3,392 Jev thought were more likely a yes than a no.

### Six that cost points

Each can take off up to 4.2 points.

| Question | Why it’s there | Counts as yes | Share flagged |
| --- | --- | --- | --- |
| **55. Outbound only.** Is their GTM work only outbound lead gen and cold email, with no other systems? | Clay calls it tunnel vision. Companies hiring in-house need the rest of the funnel. | Lists, sequences, deliverability, meetings booked, nothing else | 4% |
| **56. Tools user only.** Do they only use GTM tools as a seller or marketer, without building? | Using Clay and building in Clay are different jobs. | Uses Outreach and Clay to send, builds nothing | 1% |
| **57. Tool list, no outcome.** Does the profile list many tools with no builds or outcomes attached? | Clay calls it shiny object syndrome. | A long tool list and nothing shipped | 9% |
| **58. Traditional channels only.** Is their experience only traditional marketing channels (events, print, brand) with no systems? | A red flag for Rippling’s Noah Adelstein. | Channel marketing only | Under 1% |
| **59. No GTM context.** Are they a software engineer with no GTM exposure at all? | Rippling’s Noah Adelstein says someone without a GTM background needs significant ramp time. | Engineering only, never near sales, marketing or revenue | Under 1% |
| **60. No ops experience.** Have they never worked in or alongside ops (sales, rev or marketing ops)? | A red flag for Intercom’s Alexander DeMoulin. | No ops seat and no ops duties | Under 1% |

### Five that are only recorded

These never change a score. They help match someone to a role.

| Question | Why it’s recorded | Counts as yes | Share flagged |
| --- | --- | --- | --- |
| **61. Agency or freelance.** Is their current GTM work done through their own agency, consultancy or freelance practice? | Says something about what they’d want next, nothing about skill. | Own agency or freelance | 29% |
| **62. Content or courses only.** Is their current work mainly creating content, courses or community, without building for a team? | More likely a partner than a hire. | Creator, course seller, newsletter | 1% |
| **63. Founder now.** Are they currently running their own company? | Whether they’d take a job is a separate question. | Founder or CEO of their own company | 27% |
| **64. Student or first year.** Are they a student, intern or in their first year of work? | Useful for senior roles, since the job posts all ask for years. | Student, intern, new grad | 5% |
| **65. Short stints.** Have their last three roles each lasted under a year? | A note for the reader. There are plenty of good reasons for it. | Three short stints in a row | 8% |

## After the 65 questions

**Who gets in.** 4,422 profiles went in and 3,392 came out. To be ranked, Jev has to give `builds_now` at least 0.25. The headline also has to say GTM engineer (or close to it), or Jev has to answer yes to a separate question: is this person doing GTM engineering work today, whatever their title says? People whose value is mainly their audience are on a different list.

**Peer points, up to 10.** I look at who commented on each person’s top three posts from the last six months, and count the GTM engineers already on the list. It works like PageRank, so a comment from someone well recognised is worth more. Most people had no peer comments and get about 1 point or less. The highest anyone got was 8.9.

- Coworkers count for zero.
- Two people commenting on each other’s posts count for zero, unless one is a well-known GTM creator.
- Five or more of those trades marks a comment pod, and that person can’t place above #501.
- If 40% or more of someone’s peer commenters are coworkers, and there are at least four, they can’t place above #101.

**The outbound cap.** Jev answers one more question: have they built anything beyond cold outbound? Below 0.2, they can’t place above #201. That applied to 636 people. I exempted a few by hand because I know their work.

**My own calls.** I reviewed the top of the list and capped how high 22 people could place. I also swapped one pair. Those and the outbound exemptions were the only hand placements when the list was locked on 14 December.

| Grade | Where you place |
| --- | --- |
| A | Top 5% |
| B | Up to 20% |
| C | Up to 50% |
| D | The rest |

## Sources

The “why it’s there” column draws on these. The Rippling and Intercom views are quoted in Clay’s guide.

- [How to hire a GTM engineer](https://www.clay.com/blog/how-to-hire-a-gtm-engineer), Julia Govberg, Clay blog, 14 April 2026. It quotes Noah Adelstein of Rippling and Alexander DeMoulin, director of RevOps at Intercom.
- GTM engineer job descriptions linked from that guide: [Clay](https://thegtme.com/api/v1/file/c1f6b121-243d-4058-900c-7c15e7a5a6e9.pdf), [OpenAI](https://thegtme.com/api/v1/file/bcd20c27-12ad-4b94-9dbd-da70d17f8c00.pdf) and [Webflow](https://thegtme.com/api/v1/file/47b24160-e969-4a60-be0b-ab74846c4c37.pdf).
- [The Kiln GTME Interview Guide](https://thegtme.com/api/v1/file/1f3032ad-d873-445a-ae2d-d94e5ceb7c58.pdf), from Matthias Powell, co-founder of The Kiln.
- Clay’s take-home examples: [outbound campaign creation](https://thegtme.com/api/v1/file/f8c43055-915c-4cda-8a8c-6a368896c6a8.pdf), [outbound reply rate analysis](https://thegtme.com/api/v1/file/fd81d5e2-079b-405b-b4a4-c567c97181ff.pdf) and [inbound lead analysis](https://thegtme.com/api/v1/file/7fd61ca8-f15a-48ac-a3cf-ceeb15bbde5f.pdf).

The PDFs are hosted on thegtme.com, where the guide links to them.

## Where it falls short

- **It grades the profile.** 577 of the 3,392 had no role descriptions at all. A great builder with a thin LinkedIn will place too low.
- **It agrees with me about halfway.** I blind graded 39 people before building this version. The rank correlation with my grades was 0.52, where 1.0 is the same order and 0 is no link. My first version got 0.56, but it had been tuned on those same grades.
- **Two questions ran against my own grades.** People who had sat in a sales seat scored slightly lower with me (-0.15). The tool list penalty went the wrong way too: I tended to grade those people higher (0.36). Both ideas come from the hiring guides, and 39 people is a small test. It also ran on older profile reads, before the December re-read.
- **Some questions overlap.** Writing code, Python or JavaScript, and API integrations often rise together, so coders get credit more than once.
- **Claims aren’t checked.** If a profile says $2M in pipeline, Jev believes it.
- **Posting helps.** Public proof, sharing workflows, community and peer points all favour people who post.
- **The sources lean toward Clay.** Most of the questions come from Clay’s hiring guide and the material it links to. See [Sources](#sources).

### Finding builders whose work lives inside a company

An internal workflow can be a useful reason to call someone even when there is no public demo. Search role descriptions for terms like “lead routing”, “account matching”, “renewal alerts” or “campaign attribution”. Look across RevOps, Sales Ops, lifecycle marketing, CRM administration and quota-carrying roles. A specific handoff and the team that relies on it are good leads for a conversation.

On the first call, ask about one build.

> Which workflow would a rep notice if it stopped tomorrow? Walk me through one record. What triggered it, what did the rep see, and which decision did you personally build?
>
> Tell me about one record that went to the wrong place. How did you find it, what did you change, and how did you check the fix?

For example, a fictional Sales Ops analyst mentions fixing demo-request routing. A useful answer is that they added an existing-owner check before round robin, Sales leadership approved the exception, and the analyst replayed missed requests and checked the next week’s live assignments.

Record the candidate’s contribution, who relied on it, and how they checked it. If they give a business result, ask who measured it and over what period. Mark what you could verify and what the candidate reported. An anonymized walkthrough works for a private build. This is an interview prompt and carries no ranking weight.

If you think a question is wrong, missing or weighted badly, open an issue or a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) says how.
