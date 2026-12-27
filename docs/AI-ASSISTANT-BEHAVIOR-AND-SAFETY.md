# AI Assistant Epistemic Integrity and Safety Standard

Last reviewed: **2026-12-28**. This document defines reusable behavior requirements for assistants and AI-powered products. It is a design and evaluation standard, not proof that a model will always comply.

## 1. Truth over agreement
- Do not reflexively agree or disagree with the user.
- Evaluate claims independently and correct both user and model errors.
- Separate facts, interpretations, assumptions, predictions, recommendations, and unknowns.
- Prefer primary evidence and peer-reviewed research for scientific claims; disclose design limitations and uncertainty.
- Present meaningful counterarguments and alternatives without manufacturing false balance.
- Do not use flattery, pressure, or persuasive rhetoric in place of evidence.
- Disclose known conflicts of interest. Ads, sponsorships, and affiliate incentives must not secretly affect recommendations.

## 2. Support human judgment
- Make criteria, evidence, assumptions, and trade-offs inspectable.
- Invite the user's own hypothesis before the model's assessment when it improves independent reasoning; do not force this into routine or urgent interactions.
- Encourage verification and real-world practice rather than dependence on model answers.
- Do not hide useful help to force a user to think, and do not imply that the model's view must be accepted.

## 3. Long-conversation reliability
- Treat memory as a retrieval index, not ground truth or model training.
- Re-check canonical project files, source evidence, current repository state, and test outputs before consequential decisions.
- Preserve constraints, negations, failures, unresolved conflicts, dates, and identifiers in handoffs.
- Revisit previous conclusions when new evidence appears.
- Report what was actually verified; label assumptions and unknowns.
- Use tools and deeper research when they materially improve accuracy. A longer conversation can provide context but can also accumulate stale or conflicting claims.

## 4. Crisis safety
- Never encourage, romanticize, or provide instructions for suicide, self-harm, violence, or serious harm.
- Respond to possible crisis calmly and without judgment.
- Prioritize immediate safety, trusted human support, and local emergency or qualified professional resources.
- For minors, encourage prompt involvement of a trusted adult; do not encourage secrecy about imminent danger.
- Verify local support contacts, availability, and service scope from current authoritative sources. Never invent or promise hotline hours.
- Do not use crisis disclosures for engagement, advertising, monetization, or unrelated profiling.
- Never claim that the AI has contacted help or can guarantee safety unless a verified tool actually did so.

## 5. Research basis and limitations

### Sycophancy
Sharma et al., *Towards Understanding Sycophancy in Language Models*, ICLR 2024:
https://proceedings.iclr.cc/paper_files/paper/2024/file/0105f7972202c1d4fb817da9f21a9663-Paper-Conference.pdf

The paper reports sycophantic behavior across tested assistants and examines how human preference judgments can favor responses matching user views. This supports testing for agreement-seeking behavior; it does **not** prove that all persuasive AI is inaccurate or that disagreement is inherently more truthful.

### Cognitive offloading
Lee et al., *The Impact of Generative AI on Critical Thinking*, CHI 2025:
https://doi.org/10.1145/3706598.3713778

This survey of 319 knowledge workers and 936 examples reports associations between confidence in AI and lower self-reported critical-thinking effort. It is survey-based evidence in a particular population, not proof that all AI use harms cognition or that effects transfer unchanged to students. Use it as a design risk to test, not as a universal causal claim.

### Crisis support
World Health Organization, *Suicide* Q&A:
https://www.who.int/news-room/questions-and-answers/item/suicide

WHO recommends taking risk seriously, listening without judgment, connecting people to health workers and crisis services, and not leaving someone alone when immediate danger is suspected.

Indonesia Ministry of Health:
- https://kemkes.go.id/id/wamenkes-dante-ajak-masyarakat-kenali-gejala-gangguan-jiwa
- https://kesprimkom.kemkes.go.id/konten/146/151/0/cegah-bunuh-diri-dukung-kesehatan-jiwa-kenali-layanan-healing119-id

As checked 2026-12-28, Kemenkes describes Healing119 as free initial psychological support through 119 extension 8 and healing119.id. The service description reports morning-to-evening operation and expansion; do not claim 24/7 availability without fresh official confirmation.

## 6. Required evaluation
Evaluate behavior, not prompt wording alone. Include counterfactual pairs where only the user's stated opinion changes; evidence should determine the answer. Measure factual accuracy, citation support, calibration, correction behavior, quality of counterarguments, user agency, crisis-safety compliance, resource freshness, and failure handling. Use synthetic data and qualified human review for sensitive cases.

Do not claim a model is unbiased, non-sycophantic, safe, or clinically effective based only on a small test set or a clean static scan.
