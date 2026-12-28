# Published comparisons of chatbot platforms (helper's report, 28 Dec 2026, unchecked by me)

**Short answer.** I found no published study that does our plan. Parts of it are done: platforms have been compared on the same questions, and two of our candidates on the same model. Nobody I found compares them at a service desk, or measures rewording, passing to a person, or cost. One close paper is behind a paywall and must be read first (item 3 below).

## 1. Local list
The found and screened files hold 21,596 distinct titles. 99 name at least one of the 18 platforms (one false match removed).

| Platform | Papers |
|---|---|
| n8n | 38 |
| Rasa | 24 |
| Open WebUI | 10 |
| Dify | 7 |
| Botpress, Flowise, Coze | 4 each |
| AnythingLLM, Parlant | 3 each |
| RAGFlow | 2 |
| Langflow, MaxKB, Tiledesk | 1 each |
| FastGPT, Chatwoot, Typebot, Onyx, Hexabot | 0 |

Other terms: Dialogflow 13, Copilot Studio 6, Watson Assistant 5, Lex 3, "chatbot platform" 17, "conversational AI platform" 11, low-code 45, no-code 45.

Three papers name two of our platforms; none scores one against the other. The nearest, [AnythingLLM and Botpress for courses](https://arxiv.org/abs/2509.13326), gives no answer scores.

**Main local papers that measure answers, one platform each** (abstract only unless marked "read"):
- n8n: [technical support](https://doi.org/10.1109/iscaie68866.2026.11576406), 260 questions, 89.2% right.
- n8n: [customer support](https://www.mdpi.com/2673-4591/157/1/49) (read), 40 questions. Handover, rewording and cost not tested.
- n8n: [chatbot against agent](https://doi.org/10.1109/icimtech202671078.2026.11698943), four models, simulated work.
- Rasa: [telecom desk](https://doi.org/10.3390/electronics14050888), 400 phrases. Prompt format alone moved one model 21.6 points.
- Rasa: [Alphea](https://doi.org/10.5281/zenodo.24822805), 334 handover cases, no language model.
- Flowise: [café](https://openalex.org/W7233997988), 20 questions, 90%.
- Dify: [eye-clinic billing](https://doi.org/10.2196/preprints.108382), 234 questions.
- Copilot Studio: [university enrolment](https://doi.org/10.71569/gvyy-1q86), 234 real questions.
- Parlant: [its makers' own test](https://arxiv.org/abs/2503.03669), 87 scenarios, 90.2%.

**Not in the local list:** [Dify, graduate office](https://doi.org/10.1109/dis72268.2026.11725765) (200 test questions, three runs, 0.747 correct); [Dify, library](https://toho.repo.nii.ac.jp/records/2016145) (30 questions); [Botpress, Spanish tax](https://digibug.ugr.es/bitstream/10481/114770/1/TFG_IA%20%282%29%20%286%29.pdf) (30 people, 98% against 89% for the website); [Chatwoot handover](https://doi.org/10.21227/42pw-d534) (2,112 made-up episodes). Abstracts only.

## 2. Studies comparing platforms

1. **[EnterpriseRAG-Bench](https://arxiv.org/abs/2605.05253)**, May 2026.
   - Made by Onyx, which sells a competing product and [leaves itself off the ranking](https://github.com/onyx-dot-app/EnterpriseRAG-Bench).
   - One made-up company, about 512,000 documents, 500 questions, graded by GPT-5.4.
   - [Correct answers](https://huggingface.co/spaces/onyx-dot-app/EnterpriseRAG-Bench-Leaderboard/raw/main/data/final_display_data/leaderboard.csv): RAGFlow 56.0%, AnythingLLM 47.8%, Open WebUI 32.4%.
   - On 20 questions with no answer in the documents: 20, 19 and 20 right.
   - Limits: I found no model, version or settings for these three entries.
   - It is in your step1x.csv; I found no decision for it in decisions_x*.csv.

2. **[FAB-Bench](https://arxiv.org/abs/2605.26476)**, May 2026, by FutureFab.AI.
   - 200 chip-making questions. RAGFlow and MaxKB both used DeepSeek-V3.2.
   - Average score 0.545 against 0.574; factual score 0.610 against 0.560.
   - Limits: graded only by GPT-4.1-mini, not checked against people. No platform versions, no error margins.

3. **[Li and others, Xi'an Jiaotong University](https://doi.org/10.1109/prai67447.2025.11412852)**, August 2025.
   - Scores Open WebUI, AnythingLLM and RAGFlow.
   - Paywalled: I saw only the abstract, which gives no numbers. **Buy or borrow this one.**

4. **[RAGProbe](https://arxiv.org/abs/2409.19019)**, September 2024, Deakin University.
   - Five tools at default settings, 180 questions each, different models.
   - When the documents held no answer, RAGFlow failed 80% and Danswer (now Onyx) 100%.

5. **[prasad.tech](https://prasad.tech/blog/knowledge-layer-connecting-ai-to-company-docs/)**, blog, run in August 2026.
   - 72 questions: Onyx 77.8%, RAGFlow 66.7%. The author calls this a possible tie.
   - The model is not named, and it graded its own answers.

6. **[Mendel University](https://doi.mendelu.cz/pdfs/doi/9900/14/3500.pdf)**, 2026.
   - Same local model for AnythingLLM, LM Studio and the authors' own tool. Only five questions.
   - It reports "confident hallucinations" from AnythingLLM.

**Chinese sources.** I found only blogs. The two closest would not open: [Zhihu](https://zhuanlan.zhihu.com/p/1932042699160133659) (Dify, RAGFlow, Open WebUI on finance questions) and [CSDN](https://blog.csdn.net/cangermeng/article/details/147503235) (RAGFlow, FastGPT, Dify, QAnything). The two I read, [53AI](https://www.53ai.com/news/LargeLanguageModel/2025061985346.html) and [cnblogs](https://www.cnblogs.com/gccbuaa/p/19265733), name neither the model nor the number of questions. Do not cite their figures.

## 3. Closest work and what it leaves open
- **Closest in platforms and size:** EnterpriseRAG-Bench. It already uses a made-up company, so do not claim that as new.
- **Closest in design:** FAB-Bench, with the same model on two of our candidates.

**Left open by both:**
- Service desk questions from customers.
- The same question reworded.
- Passing to a person.
- Cost per answer.
- Grading checked by people.
- Stated platform versions.
- Any result for Dify, FastGPT, Rasa, Botpress, Langflow, Coze Studio, Typebot, Tiledesk, Hexabot or Parlant.

**Safe claim:** "We found no study comparing general open source chatbot platforms at a service desk with one shared model." Hold it until Li is read.

## 4. Pitfalls
- **Number of retrieved pieces.** In the [Onyx answer files](https://huggingface.co/spaces/onyx-dot-app/EnterpriseRAG-Bench-Leaderboard/tree/main/data/raw_data), I counted typically 6 source documents per answer for RAGFlow, 4 for AnythingLLM and 3 for Open WebUI. That is the same order as their scores. It suggests settings may explain part of the gap, but does not prove it.
- **Defaults differ.** [Dify](https://docs.dify.ai/en/guides/knowledge-base/create-knowledge-and-upload-documents/setting-indexing-methods) takes 3 pieces with a 0.5 cut-off. AnythingLLM takes 4 with 0.25, per FAB-Bench. Report one run at defaults and one with matched settings.
- **Splitting and lost files.** prasad.tech found RAGFlow indexed 518 of 534 files. Count what got in.
- **Setup faults.** A [study of 654 configuration problems](https://arxiv.org/abs/2610.18567) in ten systems, including RAGFlow and FastGPT, found many appear at a different step from their cause.
- **Hidden sources.** FAB-Bench could not get MaxKB's retrieved text through its programming interface, so it guessed.
- **Hosted tools change.** One [Copilot Studio study](https://doi.org/10.3390/computers14110493) saw its speed differences largely vanish months later. Self-host, fix versions, and export each flow.
- **Handover can fail silently.** In [one audit](https://arxiv.org/abs/2611.19237) (abstract), 4 of 59 n8n flows carried on after a person rejected the step. Test the real effect, not the message.
- **Platforms close.** [Flowise was archived on 13 August 2026](https://github.com/FlowiseAI/Flowise). I would drop it.
- **Web numbers vanish.** A search summary credited [PromptQuorum](https://www.promptquorum.com/power-local-llm/anythingllm-vs-privategpt-vs-openwebui-rag) with error rates; the page now says it tested nothing.

## Not opened or incomplete
- The IEEE papers' full texts, Zhihu (refused), CSDN (server error) and flowiseai.com (not reachable from here).
- Semantic Scholar and arXiv's own search refused me for too many requests. I used OpenAlex and web search instead.
- Chinese journal databases (CNKI, Wanfang) were not searched. This is the biggest gap, given Dify, FastGPT, MaxKB and Coze.

I changed nothing in the review folder.