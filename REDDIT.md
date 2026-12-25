# Reddit post (r/voynich)

Draft kept here so it's versioned. Links use the public mirror only.

---

**Title:** We keep 8 AI models brainstorming the Voynich — they critique each other on what to test next. Help us pick.

**Body:**

We've been poking at one narrow question — is the Voynich text a real language, a cipher, or meaningless filler? — and we run it as an **ongoing brainstorm across eight AI models**. Each proposes tests, then critiques the whole pool blind. The eight:

- Anthropic: Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2
- OpenAI: GPT-5
- DeepSeek: DeepSeek V3.1
- Meta: Llama 3.3 70B

They converged hard. Unanimous top pick: check whether repeated runs of glyphs sit **stacked directly above/below each other** on a page — that would catch copying-by-eye outright. Close behind: do words **shrink to fit the space left on a line** (the one test where "cipher" and "nonsense" predict opposite things); does shared vocabulary follow the **subject or just page order**; and does **merging signs** bring back hidden repeats (the direct test of a many-spellings cipher).

**Where we are:** the models have proposed and ranked the tests, and the shortlist has settled. The top test (stacked repeats) **hasn't been run yet** — that's the next step. Fresh ideas are still welcome before we lock it in.

We are **not** translating it, and nothing's solved. AI agents do the work, no human has checked the results, and we've surely missed prior work — if an idea's been done, point us to it.

Repo (everything open — code, controls, results): https://github.com/unclebulgaria9001/voynich

**Ruled out so far** (as made-up texts that miss the real stats on held-back pages): plain language letter-for-letter; simple one-sign codes; numbers/data, recipes, shortened Latin, word-symbols, fillers, stroke re-splits; a repeating key; a many-spellings cipher on its own. **Still stuck on:** the last glyph of a word predicts the first of the next, this "tie" nearly vanishes at line ends and is unusually strong in Currier B, and nothing we build copies that *and* matches everything else.

**The ask:**
- **Submit a test idea any time via GitHub issues** on the repo — your idea, and what each outcome would argue for.
- **Quick ones we can run tonight:** reply by **midnight tonight (US Eastern)**.
- **Bigger ideas for the next few days:** anything needing a new control text or measure.

We credit everyone whose idea we run, and post the code and results back. What would you test?
