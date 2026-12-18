# GTM engineer ranking

How 3,392 GTM engineers were ranked: every question, how each answer is scored, and where the method falls short. Published so anyone can check it, argue with it and make it better.

Created by Steven Brady ([@misterbrady](https://github.com/misterbrady)) at LFGTME. Published with [Kith](https://kith.contact).

Much of the structure is built on Clay's [How to hire a GTM engineer](https://www.clay.com/blog/how-to-hire-a-gtm-engineer) by Julia Govberg, and the job descriptions, interview guide and take-home examples it links to. [METHOD.md](METHOD.md#sources) lists them all.

## What's here

| File | What it is |
| --- | --- |
| [METHOD.md](METHOD.md) | The whole method in plain English: the 65 questions, why each one is there, what counts as a yes, and how answers become a rank |
| [questions/questions.json](questions/questions.json) | The exact wording of every question, as it is sent to the model |
| [scoring.py](scoring.py) | The score math: section averages, penalties and the scale for current work |
| [CHANGELOG.md](CHANGELOG.md) | Every change to the method, with the date and the reason |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to suggest a change |

## The short version

A model reads each public LinkedIn profile and answers 65 yes or no questions about what the person has built, each as a probability. Four sections (role, funnel, technical depth, shipping and results) are worth 25 points each. Six warning flags take points off. GTM engineers in the network who comment on someone's posts add up to 10 more. Everyone is then sorted. Grade A is the top 5%, B up to 20%, C up to 50%.

The method only sees what a profile shows. A great builder with a thin LinkedIn places too low, and METHOD.md says so.

## Can the questions be gamed?

Partly. Anyone can read these questions and add the words to their profile. Three things push back: a penalty for long tool lists with nothing shipped, questions that ask for results and numbers, and points for public work that someone else can open and check. If you find a way to game it, open an issue. That's a useful finding.

## Suggest a change

Open an issue for a question that is wrong, missing or weighted badly. Use Discussions for anything broader. Pull requests are welcome for a specific change to a question or the scoring. Each one is reviewed and, if it's merged, credited in the changelog.

No ranks, scores or names of real people are published here. To ask about your own rank, contact Steven directly.

## License

[CC BY 4.0](LICENSE). Reuse and adapt it with credit to Steven Brady.
