# Locating the earlier papers · 30 December 2026, New York

**Retrieval preparation only.** The [earlier list](../../paper/33-papers-kept.md) has 1,905 citation entries and 1,904 different links. The repeated [ERP paper](https://doi.org/10.1515/zwf-2025-0007) appears under its title and under its title with subtitle. A link may represent more than one edition. Nothing below determines which papers count or how many studies are independent.

| Earlier links | What the check established |
|---:|---|
| 686 | arXiv returned a matching record and a PDF link for each. 431 requests already specified a revision. Record the returned version separately on the other 255. |
| 791 | For other links, OpenAlex returned a possible open location. This can be a landing page. No full text verified by this count. |
| 421 | For other links, OpenAlex classified the record as closed. Other copies may exist. There is no basis to drop these papers. |
| 1 | [ACL Anthology](https://aclanthology.org/2025.mtsummit-2.5/) supplies a PDF link. A candidate Crossref route returned 404. |
| 5 | Semantic Scholar returned 429. Title searches found [operator support](https://aclanthology.org/2026.iwsds-1.35/), [a corporate data chatbot](https://aclanthology.org/2024.swisstext-1.16/), [a virtual receptionist](https://aclanthology.org/2024.swisstext-1.23/), [an incident response thesis](https://hdl.handle.net/10071/34190) and [a marketplace chatbot preprint](https://easychair.org/publications/preprint/nbQw). Recheck identity and date. The repository page for the thesis also presented an access challenge. |

For a buyer, this work only helps locate what to verify. It offers no estimate of service quality or framework advantage. The categories partition earlier links. They do not measure an improvement over the [data card](../DATA-CARD.md). The card and access metadata describe different checks. All 55 earlier public files passed their checksum list. A separate private metadata check matched the seven table counts and permitted-use section. File sizes agreed with the listing for all 168 manifest entries. No private data rows were requested or reconciled.

## Editions to preserve

Of the 686 arXiv references, five titles differed after normalizing punctuation, spacing, case and Unicode. Two used a different notation for the same Greek letter. [SEATauBench v1](https://arxiv.org/abs/2606.28715v1) matched the saved title, while [v2](https://arxiv.org/abs/2606.28715v2) changed it. The [AgriLLM](https://doi.org/10.18653/v1/2024.nlp4pi-1.16) and [Beyond RAG](https://doi.org/10.24251/HICSS.2026.213) publisher titles matched the list. Author lists matched the [agricultural services preprint](https://arxiv.org/abs/2407.04721v2) and [FAQ preprint](https://arxiv.org/abs/2410.10136v2) respectively. Verify methods and numbers in the actual cited edition. Do not substitute an edition based on authors alone.

## Matching and independence

The 1,898 links with DOI, arXiv, OpenAlex or PubMed identifiers returned 1,872 distinct OpenAlex records. The check matched 1,690 on the requested identifier and 182 more by an exact alternate location identifier. All 26 unmatched identifiers resolved through arXiv. The check did not assign results by their position.

The earlier identifiers connect to 262 of the 11,004 provisional groups in the [supplement](CP1-supplement.md). Additional identifiers suggest 27 more groups to inspect. Twenty-two earlier links point to multiple provisional groups after this expansion. Reconcile editions and verify version dates against the cutoff before counting. No automatic merges.

The historic known-paper check had 64 retained entries from 121 screened. The historic reference-list check had five from 87. Both pools were already inspected. Preserve their provenance when establishing independence. Neither can certify a new random audit. No new sample, exclusion, retry, formal reading or checkpoint credit. The [four outstanding primary methods](CP1-access.md) remain open. The cutoff remains 29 December.

## Read-only replay

Run [the offline checker](check_locations.py) from this checkout only where the existing local Frontdesk evidence is available. The scripts and saved responses are under the restricted private path below. It validates the two file lists, the 404 and 429 retrieval records, title checks, grouped identifiers, multiple matches and the digest of the reconstructed correspondence. The five alternate title leads are manual findings. The 55 original file checksums, private card and manifest checks are separate. None of these checks verifies eligibility, reuse rights or availability of complete text.

```sh
python3 -B work/review/check_locations.py \
  ../authorized-2a-20261230/p2readiness-20261231 \
  ../arxiv-20261230/supplement/joined/register.csv
```

In that same private snapshot, `work-links.jsonl` holds the correspondence for 1,898 links. Its SHA-256 is `a80b8c7db06a85716e164ed3432b81ee40d3752b2359dc8eb5d28dba211521a3`. No raw lists, abstracts or private records uploaded. No model usage or charge.
