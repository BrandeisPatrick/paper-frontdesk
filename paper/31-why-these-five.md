# Why these five frameworks

*Taken on 28 December 2026 from the full page of plan version 9. What counts now stands in [the design](../plan/DESIGN.md).*

## The five frameworks

**None of them is proven for a front desk.** They are the most promising general ones we found, two from company research with a conference paper (CUGA, fastWorkflow), two from customer service makers (Parlant, Eclipse ADL), and the usual builder. Each works in another way.

| Framework | How it works | Why promising | What is not proven | Code, and what we must do |
|---|---|---|---|---|
| **Parlant 4** Emcie, a company that sells hosting for it. Version 4: Nov 2026 | **Rules per message, and a check before sending.** You write rules in plain words. It picks those that fit each message. A second look can stop a bad reply, also one that claims something was done when nothing was | Made for customer service, any industry. The check before sending is new, and is what our question asks for. [Paper of Oct 2026](https://arxiv.org/abs/2610.29326): it finds over 90% of the rules that fit | For the check before sending there is no published result, and it is off unless you switch it on; we do. The paper covers one airline desk, by the maker, with an AI judge. Its first filter is loose on purpose: about one in three picked rules really fits | [Open, Apache 2.0](https://github.com/emcie-co/parlant). Our model goes in through a common adapter. It has no document search of its own, so it sees the whole handbook, like the plain prompt |
| **CUGA** IBM Research. First version Sep 2025, last Dec 2026 | **Written policies at five gates.** Short policies block a request, set the steps, explain a tool, ask a person for approval, or shape the reply. It also searches the handbook and shows its sources | General by design. [Shown at an ACM conference, May 2026](https://arxiv.org/abs/2605.20874): with policies 100% instead of 75% of 27 insurance tasks solved, and 82% instead of 49% of 26 office tasks (open model) | IBM's own tests, small, and the policies were written to repair mistakes on the same tasks. The first set is customer care at an insurer, answered for staff; the second is office work. Its check of sources never stops an answer. It writes small programs to do its work, so it is probably the slowest | [Open, Apache 2.0](https://github.com/cuga-project/cuga-agent). Our model goes in by a setting. No hand-over of a customer to a person; we add one. Its programs would run unprotected, so we put it into a closed container |
| **Eclipse ADL** with its engine ARC Started by Deutsche Telekom, now at the Eclipse Foundation. ADL announced Oct 2025, last change Dec 2026 | **One card per case.** Staff write each case as text: when it applies, steps, solution, what if it fails. The agent must pick a card or say "no answer". Fixed replies and must-rules are checked | Made for customer service. Telekom says its assistant [handled 2.6 million service calls](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/10/deutsche-telekom-boosts-growth-efficiency-and-quality-through-t) in the first half of 2026 | That page does not name this software; the link is made by [a press article](https://techstrong.ai/building-with-ai/eclipse-foundation-adds-agent-definition-language-to-open-source-lmos-project/). No measured result found. Early version, hardly any users outside | [Open, Apache 2.0](https://github.com/eclipse-lmos/adl). **The likeliest to fail:** it only speaks to Microsoft's Azure, so our gate must translate. We try this first. A helper writes the cards from the handbook. "No answer" counts as calling a person |
| **fastWorkflow** Radiant Logic, a US software company. [Paper at an ACM conference, May 2026](https://doi.org/10.1145/3786335.3813158). Version 5: Dec 2026 | **Fixed program checks around a small model.** A small sorter finds out what the customer wants. A program checks each detail and asks back if one is missing. Rules in code can stop a step, or a reply that claims work nobody did, if we write them, and not always | The only one of the five with a full conference paper on a public customer service test: 83% of web shop and 78% of airline tasks solved with an open model of 20 billion parameters, more than the large closed models listed there | Measured by the maker, on an old public test, with hints taken from a stronger model. All three tries right in only 53 and 52%. No run of the same model with a plain prompt. **A warning for us:** with Qwen3-14B, an older relative of our model, it solved only 43 and 54% | [Open, Apache 2.0](https://github.com/radiantlogicinc/fastworkflow). Our model goes in by an address setting. Needs a programmer: its steps and rules are Python, staff cannot edit them. No document search: we add one command that gives our model the handbook and the question, so on handbook questions it is close to the plain prompt. No real hand-over to a person; we add one. Its text sorter learns from example sentences, see "Your yes also covers" below |
| **Dify, the yardstick** LangGenius, sells a cloud and a company version. Version 1.21, Dec 2026 | **The usual builder.** You click a flow together: search the handbook, ask back, call a tool, answer. The open counterpart to Kore.ai | The most used one: about 164,000 stars on GitHub. If a new framework cannot beat this one, a business need not switch | By default it takes four pieces of the handbook, and answers freely if none is found. In [one study](https://doi.org/10.1109/dis72268.2026.11725765) at a graduate office the best set-up scored 0.75 of 1 for correctness (summary read only) | [Open code with limits](https://github.com/langgenius/dify): own use yes, no service for many customers, logo stays. Our model goes in by a plug-in. It can pause and mail a form to a person, but not hand over a live chat; we add that |

Numbers from different tests; do not rank them. Papers and code read on 28 December. Nothing was run. Our results will hold for our set-up with one AI model, not for the maker's product.

### Beside Kore.ai: the five points that matter most at a front desk

| Framework | Shows its source | Fixed "I don't know" | Hands over to a person, with the chat | Fixed steps | Checks a reply before sending |
|---|---|---|---|---|---|
| **Kore.ai (closed, paid)** | yes | partly | yes | yes | yes |
| **Parlant 4** | no | partly | partly | partly | yes |
| **CUGA** | yes | partly | no | partly | partly |
| **Eclipse ADL** | no | yes | no | yes | partly |
| **fastWorkflow** | no | partly | no | yes | partly |
| **Dify** | yes | partly | partly | yes | partly |

Read in documentation and code, not tried. Kore.ai: its own claims; if its check fails to run, the reply is let through by default, and a live hand-over needs a connected contact centre. "Partly" means: only as an instruction to the model, only for some cases, or only with an add-on. We found no independent test of Kore.ai's wrong answers.

### Why these five: the rule

- **General:** any company can use it with its own texts and rules. Nothing in its core is tied to one desk.
- **Open and self-hosted:** public code, a licence that allows this use, our own AI model by a setting.
- **New:** first version, new main version or paper since July 2025.
- **A reason to expect more:** a measured result, a peer review, or use at a real service desk. Eclipse ADL passes only by the last one, and that rests on a press article.
- **Another way of working** than the others in the test. Where two work alike, the one closer to customer service or with more proof goes in.
- **One place is kept for the most used general builder,** new or not. A paper is no longer needed; that rule had pushed the known platforms out.

Four helpers looked at research, public test boards and new open projects, two more at 16 platforms. The full reading may bring a better one. It can replace one of the five only before the first stage starts. If one does not run, we go on with four and say so.

| Not taken | Why |
|---|---|
| **Strong ideas without public code:** [STAGE](https://arxiv.org/abs/2608.22538) (BMO bank), [PolicyGuide](https://arxiv.org/abs/2608.19861), [ARISE](https://arxiv.org/abs/2611.23588) (Amazon), [LedgerAgent](https://arxiv.org/abs/2606.20529), [NOD](https://arxiv.org/abs/2605.12240), [EvidenT](https://aclanthology.org/2026.emnlp-industry.69/) (Bloomberg) | We would test our copy, not theirs. They stay in the review and are the first source of ideas for our own framework |
| **Methods that learn from mistakes:** [GEPA](https://arxiv.org/abs/2507.19457) (Berkeley, Stanford), [ACE](https://arxiv.org/abs/2510.04618) (Stanford), [Recuris](https://arxiv.org/abs/2608.24876) (Singapore and others) | Strong research with open code, but they improve a prompt or notes; you cannot run a desk on them. On customer service the results are mixed. A source of ideas for our own framework |
| [interwhen](https://arxiv.org/abs/2602.11202) (Microsoft), [SteerGen](https://arxiv.org/abs/2612.39241), [LeanGuard](https://arxiv.org/abs/2611.02332), ToolGuard (IBM) | Guard actions only, never sentences. ToolGuard can be switched on inside CUGA |
| Cortex (Principled Machines) | Leads a public banking test of service agents; closed |
| AgentDesk, NexusDesk, AI Native Call Center, Dograh | New and growing service desks, but no measured result, or made for phone calls |
| RAGFlow, MaxKB, FastGPT, DocsGPT, AnythingLLM, WeKnora (Tencent), Tock (SNCF, the French railway), Langflow, n8n | Builders or document chats like Dify, less used, or not made for customers. Tock is the best of them for a real desk: it hands over to a person and by default answers only from the documents |
| Rasa, Botpress, Flowise, Chatwoot, Coze Studio, BISHENG | Open version only maintained; needs its maker's cloud; closed down in August 2026; AI part only in the paid version; no change for five months; too big for our machine |
| MICA, Genie Worksheets, Marcel, HuixiangDou (version 8) | Made by one team for one kind of desk, or little used. Replaced by general ones |
| LangGraph, CrewAI, OpenAI Agents SDK | Toolkits for programmers, not a way to run a desk |
