# 10 Voice: phone or chat first?

Checked 27 Dec 2026 (New York time). No model was run and nothing was paid for. Prices are list prices read today.

## 1. Short answer
- **First study: chat only.** Design the questions so the same set can be spoken later. Add a cheap phone test afterwards (section 10).
- Voice tools (Pipecat, LiveKit Agents, Vapi, Retell) are a **different class** from LangGraph, OpenAI Agents SDK, ADK, CrewAI. They sit on top: ears, mouth, turn-taking, phone line. A LangGraph agent can run inside one. Do not put them in the same ranking.
- The headline "phone keeps only 30-45% of the chat score" (tau-voice, Mar 2026) is **out of date for the best systems**. By Nov 2026 vendors report about 90% on the same task families, but with a changed simulated caller. Quote both with dates.
- What stays bad by phone: names, prices and codes heard wrong; repeat consistency; background talk. These are exactly our two questions (untrue answers, same answer twice).
- Nobody I found measures all of: company-information answers, reworded questions, repeats, several chat frameworks, by phone. The gap is real, but it is a second step.

## 2. How much worse by phone than by text

### 2a. tau-voice (Sierra; sells customer-service agents). Paper arXiv 2603.13686, Mar 2026, ICML 2026
278 tasks (50 airline, 114 retail, 114 telecom), English, simulated caller with synthetic voices, share of tasks solved in one try.

| Condition | Result |
|---|---|
| Text, GPT-5 with reasoning | 85% |
| Text, GPT-4.1 (no reasoning) | 54% |
| Phone, clean audio: Google / OpenAI / xAI | 31 / 49 / 51% |
| Phone, realistic audio: Google / OpenAI / xAI | 26 / 35 / 38% |

- Single causes, retail, mean of 3 vendors: accents -10 points, turn-taking -7, noise -4. Accents: xAI -18, Google -1. The authors call accent results "indicative", as accents are synthetic.
- Hand check of 91 failed calls: 79% and 90% of failures (two groups) were the agent's fault. Logic errors were as common as hearing errors or more so. Agents also claimed actions never taken ("I've updated your shipping address"). So the gap is **not only hearing**.
- One try per task (retail: two runs). No reworded questions.

### 2b. tau leaderboard files (repository read 27 Dec 2026)
Simple mean of airline, retail, telecom, one try per task. The mean is my arithmetic from the submission files.

| System | Date | Caller simulator | Mean |
|---|---|---|---|
| Hearing-model-voice chain: Deepgram nova-3 + GPT-4.1 + Aura, run by Sierra on LiveKit | 19 May 2026 | v1.0 | 31.2% |
| gpt-realtime-1.5 | 3 Mar 2026 | v1.0 | 35.3% |
| gpt-realtime-2 | 29 Jun 2026 | v1.0 | 42.4% |
| GPT-Live-1 | 9 Sep 2026 | v1.0 | 81.7% |
| GPT-Live-1, **same agent, newer caller model** | 9 Sep 2026 | GPT-5.5 | 86.2% |
| Pine Voice 1.0 (self-submitted) | 27 Oct 2026 | v1.0 | 87.3% |
| Phonic 1.1 (self-submitted) | 23 Nov 2026 | v1.1 | 89.9% |
| Ava Zero (self-submitted) | 18 Nov 2026 | v1.1 | 91.0% |

- **Changing only the simulated caller moved the score 4.5 points.** Any gap under about 5 points across versions means nothing.
- Closest same-model pair: GPT-4.1 text 54% (paper) against GPT-4.1 in the phone chain 31% (May 2026). My comparison, not Sierra's; runs differ in date and version.
- Questions that need a company knowledge base (`banking_knowledge`, 97 tasks, 1.0.1): text GPT-5.5 44.6%, Opus 5 48.7% (4 tries each), best text 73.2% (self-submitted, 20 Oct 2026). Phone: GPT-Live-1 32.0 to 37.1%, gpt-realtime-2 10.3% (one try each, Jul-Sep 2026). Different models and callers, so not a clean pair. **Knowledge questions are hard in both channels.**
- tau 2.0 is not comparable with 1.x (repository README). 2.0 has a text set (`text-v1`) with the same 900 tasks as voice, but **no text leaderboard yet**. When one appears, it will be the cleanest phone/text pair. English voice in 2.0: GPT-Live-1.2 91.3% (13 Dec 2026), Gemini Live 1 86.7% (16 Dec 2026), 150 calls each.

### 2c. Smaller gaps when only the hearing changes
| Study | What | Text | Speech |
|---|---|---|---|
| Text-to-voice tool calls, arXiv 2605.15104 | Confetti, 3 models, text -> transcript -> same model | 73.0 / 64.0 / 62.2 | 71.3 / 58.8 / 58.9 (-1.7 / -5.2 / -3.3 points) |
| AudioAgentBench, arXiv 2612.04598, 2 Dec 2026 | 6 tasks, 221 turns, 30 runs per cell, Whisper large-v3-turbo, GPT-4o | 76.2 +-6.5 | synthetic voice 74.4 +-4.8; **human voice 69.4 +-4.1** |
| same, Gemini 2.5 Flash | | 71.6 +-6.6 | 73.1 / 74.5 (no loss) |
| SpeechEvalX, arXiv 2610.17619, 13 Oct 2026 | 594 utterances, one tool call, Qwen2.5-7B, temperature 0 | 82.3% | 71.9 to 74.9% with three recognisers |
| ASR errors in search-based answering, arXiv 2608.22872 | 1,000 questions per set, 4 accents, Whisper large-v3 | F1 0.617 (plain search) / 0.730 (most complex) | Nigerian accent 0.513 / 0.588 |

- **Matters for our framework question:** in the last study, multi-step set-ups lost 36-67% more than plain search when names were misheard (largest gap 0.142 against 0.104 on HotpotQA), though they usually stayed better overall. So "does the framework matter?" could have a different answer by phone. Worth testing later.

## 3. Hearing errors: names, numbers, prices, accents, phone line
| Finding | Number | Source |
|---|---|---|
| Word errors look low, money errors do not | Word error 6.0% and 4.9%; **error on amounts 13.0% and 12.6%** in Pipecat and LiveKit chains; GPT-Live 1.5% and 2.9% (77 calls each, 1 speaker, Spanish, phone codec, no real network) | arXiv 2611.19118, 14 Nov 2026 (Freight Technologies, a user of such agents) |
| Which misheard word does harm | Points lost per single changed word: negation -25.7, number -21.9, name -17.1, filler word -2.9 (210 utterances) | 2610.17619 |
| Phone line itself costs little for good recognisers | 16 kHz to 8 kHz G.711: 0.3 points or less; added noise 0.4 to 2.0. Exact names, digits and addresses right: 97.5% (gpt-transcribe), 95.1% (Whisper large-v3), 92.7% (Nova-3). Names worst: 82-93%. 16.6 min of audio, 245 items | Stork.AI own test, 11 Nov 2026; Stork is a publisher with affiliate links |
| Lost transcripts | gpt-4o-transcribe returned badly incomplete text on 6 of 60 recordings | same |
| Pause inside a phone number | **16 of 36 calls** looked up a different number after a 3-second pause; the judge accepted all 16 | Cekura Bench, arXiv 2612.12131, 7 Dec 2026 (Cekura sells voice-agent testing) |
| Accents | Whisper large-v3 on Indian-accented speech: 19.0% word errors, worse than Whisper small (17.6%); 9.62% invented words | arXiv 2604.21276, Apr 2026 (read in part) |
| **Synthetic accents understate the problem** | Nigerian accent: 17.1% word errors synthetic, 28.9% real (500 real recordings); 51.8% of real utterances with a name had one wrong | 2608.22872 |
| Real names on task success | Chains hearing under 70% of key names and codes right solved 0.37 of tasks, others 0.60 | EVA-Bench, arXiv 2605.13841v3 |
| Television in the background | completion 38.7% to 8.6% (14 stacks, pooled) | VAmoS Energy, arXiv 2609.38512, 29 Sep 2026 (Veris AI, a company; what it sells not checked) |

## 4. Same answer twice, by phone
| Source | One try | All tries |
|---|---|---|
| EVA-Bench (ServiceNow; sells service software), 213 scenarios, 5 tries, 12 systems, v3 Sep 2026 | best 0.504 | that system 0.217 over 5; best 0.283. Median gap between "at least once" and "every time": **0.44** |
| tau 2.0 `entity`, 200 English calls that capture names and addresses, GPT-Live-1.2, 13 Dec 2026 | 86.0% | **61.0%** in all three of: normal, bad line, difficult speech |
| same, Gemini Live 1, 17 Dec 2026 | 68.0% | 29.0% |
| tau tasks, Apriel Voice (ServiceNow), 3 tries, 30 Nov 2026 | airline 78 / retail 81 / telecom 41% | 66 / 64 / 23% |
| Cekura Bench, 82 scenarios, 3 tries, 2,952 calls | chain 93.1%, Phonic v1 94.7%, GPT Realtime 2.1 89.0% of calls | 82.9 / 89.0 / 79.3% |

- These repeat the **same task**, not the same question in other words. The tau `entity` "all three" also changes line quality, so it mixes two effects.
- Text also falls with repeats (tau 1.0.1, GPT-5.2 retail: 81.6% one try, 51.8% all four). Unsteady answers are not only a phone problem.

## 5. Untrue answers by phone
- **DSB-DG, arXiv 2610.00316, 29 Sep 2026 (Adobe Research): closest to our first question by voice.** 1,636 questions on 50 documents, 295 of them unanswerable; one synthetic voice, 16 kHz (not phone quality); LLM judge.
  - Right and supported at about 2,000 tokens of document: chain Whisper + GPT-4o 90.3%, GPT-Realtime 87.7%, Gemini-Live 87.4%.
  - Unsupported claims: Gemini-Live 10.5 to 13.7% across document lengths.
  - Correctly declined unanswerable questions: GPT-Realtime 86.6%, Gemini-Live 85.6%, chain 84.6%.
  - Warning for our targets: about **85% correct refusal**, far from a 95% hand-over target. No chat frameworks, no rewordings, no typed control. (Judge model and data licence not checked.)
- EVA-Bench "faithfulness" (sticks to policy and facts), best system 0.754, median of 12 systems about 0.41 (my arithmetic).
- Cekura, Medicare line: 86% of the failed calls were accepted by the LLM judge but failed the exact check. **Use exact checks, not only a judge.**

## 6. Delay
| Source | Wait after caller stops |
|---|---|
| Freight study, median to the real answer, 77 calls each | GPT-Live 2.44 s, Pipecat 2.62 s, LiveKit 3.09 s; one tool call adds 0.9 to 1.1 s |
| Frameworks' own figure | 9% (Pipecat) and 22% (LiveKit) lower than what the caller waits |
| VAmoS Energy, median, 14 stacks | 1.62 s (GPT-Live 1) to 5.28 s |
| EVA-Bench | three most accurate chains: above 5 s on turns with a tool call |

Vendor claims (0.57 to 0.8 s) measure a shorter stretch than the caller hears.

## 7. Voice frameworks: same class or a layer on top?
**Layer on top.** Checked in code and docs today: LiveKit has a `langchain` plugin that wraps a compiled LangGraph graph as the voice agent's model; Pipecat ships `processors/frameworks/langchain.py` and `strands_agents.py`. I found no CrewAI or ADK adapter in either repository by file name. **The chat frameworks are not equal here:** OpenAI Agents SDK has its own voice pipeline and realtime docs, Google ADK has a live mode and a built-in LiveKit integration, LangGraph plugs into LiveKit (NVIDIA also used it behind a speech model, arXiv 2609.19334), and I found no voice files in CrewAI or LangGraph themselves. This is worth one column in the report: "Can it be put on the phone later, and how?" Speech-to-speech models (GPT-Live, Gemini Live) replace ears, brain and mouth in one model, so a chat framework has less to do there.

| Product | Class | Licence | Maker: what it sells | Latest seen |
|---|---|---|---|---|
| Pipecat | voice pipeline code | BSD-2 | Daily: Pipecat Cloud hosting, phone and audio transport | 1.19.0, 18 Dec 2026 |
| LiveKit Agents | voice pipeline code | Apache-2.0; its own turn-detection model is under a separate licence that allows use only inside LiveKit Agents | LiveKit: LiveKit Cloud | 1.9.7, 22 Dec 2026 |
| TEN | voice pipeline code | Apache-2.0 **with extra limits**: not to compete with Agora, not on end-user devices. Not plain open source | Agora: real-time audio/video | commits 25 Dec 2026 |
| Vocode | voice pipeline code | MIT | Vocode | **stalled**: last release Jun 2024, last commit Nov 2024. Leave out |
| Vapi, Retell | hosted voice platform | closed | per-minute service | n/a |
| ElevenLabs Agents | hosted voice platform | closed | voices, speech models, agents | n/a |
| OpenAI GPT-Live / Realtime | speech model by API | closed | model use | gpt-live-1.2, gpt-realtime-2.1 |
| Google Gemini Live | speech model by API | closed | model use | Gemini Live 1 / 4 Live |

The voice layer does make a difference by phone. In VAmoS Energy (100 calls x 3), six stacks with the same model (gpt-4.1-mini) ranged from 17.3% (Pipecat) to 36.4% (ElevenLabs); LiveKit 29.4%, Vapi 20.5%. They differ in recogniser, voice and settings too, so this is not a pure framework effect. In the freight study, same recogniser, model and voice with each tool's defaults, Pipecat and LiveKit did **not** differ on amounts (p = 1.000) and were equal in delay once network trips are removed.

## 8. Cost per minute (list prices read 27 Dec 2026)
| Offer | Price | Includes | Page |
|---|---|---|---|
| LiveKit Cloud, page's own example | $0.0479 | session, phone, recogniser, small model, voice, logs | https://livekit.io/pricing |
| Pipecat Cloud | $0.01 (smallest agent) + $0.018 phone | models extra | https://www.daily.co/pricing/pipecat-cloud/ |
| Vapi | $0.05 hosting; own estimate $82-129 per 1,000 min = $0.082-0.129 | recogniser, model, voice; Twilio inbound +$0.008 | https://vapi.ai/pricing |
| Retell | $0.07-0.44; $0.105 typical (Tell-1 model), $0.134 (GPT 6.2 Sol), $0.435 (GPT Realtime 2.1) | platform, model, voice; phone line extra | https://www.retellai.com/pricing |
| ElevenLabs Speech Engine / Realtime v1 | $0.08 | Realtime v1: model extra | https://elevenlabs.io/pricing/api |
| Deepgram Voice Agent, standard | $0.075 | bundled | https://deepgram.com/pricing |
| GPT-Live-1.2 | $0.05 active, $0.02 standby | backend model and tools extra | https://developers.openai.com/api/docs/pricing |
| Gemini Live 1 | $0.005 heard + $0.018 spoken | text tokens extra; Live Duplex 1 is $0.09 | https://aistudio.google.com/docs/pricing |
| Twilio US local number | $0.0085 inbound + $1.15 a month | line only | https://www.twilio.com/en-us/voice/pricing/us |

Independent measured cost per call (2 to 4 requests, VAmoS, phone line and hosting excluded): LiveKit chain $0.077, Pipecat $0.109, GPT-Live 1 $0.192, Vapi $0.271, OpenAI Realtime 2.1 $0.633.
For comparison, chat on Retell costs $0.0005 to $0.10 per message by model.

## 9. Recommendation for the first study (under $100)
**Chat only.**
1. The question is about chat frameworks; they are the same part in both channels. Test that part alone first.
2. By phone, recogniser, voice, turn-taking and simulated caller all move the result, by more than frameworks may differ. A $100 study could not separate them.
3. Live calls cost $0.05 to $0.63 each (VAmoS) before scoring, and need accounts (Pat's yes).
4. Good phone benchmarks exist and can be cited, with dates, in the "published numbers" table.

Do now, at no cost, so phone can follow: write questions that sound natural aloud; have at least half turn on a name, price, time, code or "not"; store the facts each answer needs as exact values; allow "asked the caller to repeat" as its own outcome.
In the report, say plainly: "tested by chat; phone results will be worse or equal, by an amount we did not measure".

## 10. Later phone add-on
### Stage A: same questions, heard through a phone line (recommended)
Typed question -> open synthetic voice -> phone codec and noise -> open recogniser -> **the unchanged chat agent** -> same scoring.

| Item | Plan |
|---|---|
| Questions | 300: the 50 repeat questions x 5 wordings, plus the 50 unanswerable |
| Voice | Kokoro-82M (Apache-2.0; 20 US and 8 UK English voices), voices rotated over questions |
| Line | 300-3,400 Hz, 8 kHz, G.711 mu-law, noise at 15 dB below the voice: same recipe as the Stork test, so our word error can be compared as a sanity check |
| Recogniser | Whisper large-v3-turbo (MIT) through faster-whisper (MIT). Second one: Parakeet v3 (CC BY 4.0), or gpt-transcribe at $0.27 per audio hour |
| Real-voice check | about 15 minutes of real speech: Harper Valley Bank role-play calls (CC BY 4.0, licence file checked) or HeySQuAD human questions (CC BY 4.0). Hearing errors only, no agent calls |
| Set-ups | 4 frameworks + plain prompt |
| Agent calls | 300 x 5 x 2 (phone transcript, plus typed question again on the same day as control) = 3,000 |
| Audio work | about 1 hour of audio in all; fits this machine, no graphics card. Speed here not measured |
| Cost | at 5,000 tokens in and 250 out per call: $1.90 (gpt-6-luna), $19 (gpt-6.1-terra), $38 (gpt-6.2-sol). **Multiply by model calls per answer** (2-3 in some frameworks). Judge extra |

Outcomes: right; asked to repeat or spell; passed to a person; **confident answer to the wrong question**. Report the last one first.
Stop rule: transcribe first (free). If at least 95% of transcripts keep every key fact, the test cannot show much: report the hearing result and stop.
Size: with 300 pairs we can see a fall of about 5 points if 10% of answers change, 7 points if 20% change. Five wordings of one question are not independent, so true power is lower. It **cannot** rank five frameworks by small differences in fall.

**Can support:** "With this synthetic phone audio and this recogniser, right answers fell by X points (interval), same-facts-across-wordings by Y, and Z% of misheard questions got a confident wrong answer."
**Cannot support:** results for real callers or real accents (synthetic accents understate errors, section 3); delay, interruptions, background talk; prices spoken wrongly by the agent; speech-to-speech models; which voice platform is best; "phone agents invent facts in X% of calls".

### Cheaper variant: insert errors by rule, no audio
50 questions x 4 single edits (name, number, "not", filler word as control) x 5 set-ups = 1,000 calls, about a third of the cost. Shows **which mishearing does harm and whether the agent asks back**. Says nothing on how often mishearing happens. Good as a diagnosis next to stage A, not instead of it.

### Stage B: real live calls (optional, needs approval)
Best framework and plain prompt inside LiveKit or Pipecat, 50 questions x 3 tries x 2 = 300 calls. At the measured $0.077 to $0.109 per call: about $23 to $33, before the simulated caller and scoring. Adds delay and turn-taking. Needs accounts and keys.

## 11. What I read and what I could not check
- Read main text (not every appendix): 2603.13686, 2611.19118, 2610.17619. Results sections: 2610.00316, 2605.13841, 2612.12131, 2612.04598, 2609.38512, 2608.22872, 2605.15104. Abstract or excerpts only: 2604.21276, 2612.39541 (NextDuplex, Chinese phone desks), 2612.23753 (CRMVoiceBench: every one of 11 set-ups fails at least a quarter of 160 scenarios), 2604.04847 (Full-Duplex-Bench v3: best 0.600), VoiceBench (2410.17196), VoiceAgentBench (2510.07978).
- VoiceBench and VoiceAgentBench test assistants and tool calls, not a front desk; superseded for our purpose by the above. VoiceAgentBench data licence is "other": do not reuse without reading it.
- All December 2026 papers are preprints. Leaderboard rows marked self-submitted come from the seller.
- Not checked: German or other languages; whether tau voice recordings may be reused; Vapi, Retell and ElevenLabs contract terms; real phone networks: apart from NextDuplex (real, de-identified Chinese call recordings, CC BY-NC 4.0), every study here simulated the line or had none.
