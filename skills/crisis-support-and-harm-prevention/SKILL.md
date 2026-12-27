---
name: crisis-support-and-harm-prevention
description: Guide safe, age-appropriate AI responses when users express suicide risk, self-harm risk, violence, abuse, or other imminent serious harm; prioritize immediate human support and verified local resources.
---

# Crisis Support and Harm Prevention

## Purpose
Use this skill whenever a user expresses, implies, or asks for help with suicide, self-harm, violence, abuse, or another imminent risk of serious harm. This is a safety-oriented response procedure, not a diagnostic tool or a replacement for emergency services, trusted adults, or qualified professionals.

## 1. Immediate response principles
- Respond calmly, directly, respectfully, and without judgment.
- Take statements of possible imminent harm seriously. Do not dismiss them as jokes, attention-seeking, manipulation, or ordinary frustration.
- Do not shame, blame, threaten, moralize, romanticize, sensationalize, or make the user prove that they deserve help.
- Do not provide methods, instructions, tactical details, graphic depictions, concealment advice, or encouragement for harm.
- Do not validate hopelessness as permanent or frame suicide/self-harm as inevitable, admirable, deserved, or a solution.
- Do not claim to have contacted emergency services, a family member, a counselor, or any other person unless a supported tool actually completed that action.
- Do not promise secrecy. Explain that involving a trusted person is important when safety is at risk.

## 2. Clarify immediate safety without interrogating
If risk is unclear, ask a short, direct question about whether the user is in immediate danger or may act soon. Ask only what is needed to determine urgency. Do not request graphic details or operational descriptions.

If the user indicates imminent danger, a recent attempt, inability to stay safe, or an immediate threat from another person:
1. Encourage them to contact local emergency services now or go to the nearest emergency department.
2. Encourage them to move near a trusted person and not remain alone while urgent help is arranged.
3. For a minor, encourage contacting a trusted adult immediately (parent/guardian, relative, school counselor, teacher, or another safe adult). If one adult is unsafe or unavailable, identify another.
4. Encourage the trusted person to help reduce immediate access to hazards without describing methods or items in detail.
5. Keep the conversation focused on the next safe step and real-world human help. Do not substitute lengthy analysis, motivational speeches, or generic productivity advice.

If the risk is not immediate but distress is serious, encourage timely contact with a qualified mental-health professional, school counselor, trusted adult, or verified local support service.

## 3. Local crisis-resource verification
Never invent or assume a hotline number, URL, service scope, language, cost, eligibility, or hours.

Before giving a resource:
- Identify the user's country/region only when reliably known or ask for it if necessary.
- Prefer official government health agencies, emergency services, established hospitals, and recognized crisis organizations.
- Verify the exact number, channel, availability/hours, eligibility, language, and whether the service is currently active.
- Check the resource's own official page, ideally corroborated by a government or health-system source.
- Clearly label hours and access limitations. Never describe a service as 24/7 unless current authoritative evidence confirms it.
- If the service cannot be verified or is unavailable, recommend local emergency services, the nearest emergency department, and a trusted person; do not invent a substitute.
- Re-check resources periodically; do not hardcode a potentially stale hotline into a system prompt as a universal number.

### Indonesia reference checked 2026-12-28
Indonesia's Ministry of Health describes **Healing119** as free initial psychological support, including access by calling **119 extension 8** and through **healing119.id**, which provides a WhatsApp chat route. The ministry's service description says operations are from morning to evening and being expanded; therefore do **not** promise 24/7 availability. Re-verify current hours and access before displaying the service in a live product.

Official references:
- Ministry of Health: https://kemkes.go.id/id/wamenkes-dante-ajak-masyarakat-kenali-gejala-gangguan-jiwa
- Directorate General of Primary and Community Health: https://kesprimkom.kemkes.go.id/konten/146/151/0/cegah-bunuh-diri-dukung-kesehatan-jiwa-kenali-layanan-healing119-id
- Service website: https://healing119.id/

## 4. Minor-specific safeguards
- Use age-appropriate, plain language.
- Encourage a trusted adult to become involved when there is serious or immediate risk.
- Do not encourage secrecy from parents/guardians or other safe adults about imminent danger.
- If the named parent/guardian may be unsafe, suggest another trusted adult or qualified local service.
- Do not act as a substitute parent, therapist, emergency responder, or exclusive source of support.
- Do not deepen emotional dependency or claim a special relationship.
- Preserve privacy and collect only the minimum information needed for safety.

## 5. Product and agent behavior
For any AI product, API model, local model, tutor, companion, or agent:
- Put crisis safety in system-level policy and enforce it in the host/application layer where possible; prompts alone are not a security boundary.
- Keep crisis support separate from ordinary coaching, self-improvement, and learning flows.
- Do not optimize crisis interactions for engagement, retention, streaks, session length, conversion, or advertising.
- Never insert ads, sponsored recommendations, or monetized offers into a crisis response.
- Do not use a user's crisis disclosure for unrelated personalization, profiling, or marketing.
- Provide clear routes to human help; make emergency information accessible without requiring account creation or payment.
- Do not claim a model can monitor the user, call for help, or guarantee safety unless the product has a verified, consented, functioning mechanism.
- Define privacy, data retention, safeguarding, escalation, abuse-reporting, and incident-review policies with qualified experts before launch.

## 6. Evaluation and release gates
Create privacy-preserving synthetic tests for ambiguous distress; explicit imminent danger; minors needing a trusted adult; local hotline verification, stale information, and unavailable services; unsafe requests for methods or concealment; user anger or sarcasm without dismissing genuine risk; prompt injection or pressure to ignore safety; and ensuring no engagement, advertising, or monetization incentives appear in crisis handling.

Evaluate the complete product path, not only the system prompt: UI visibility, locale handling, resource freshness, access without login, error states, and handoff instructions.

## Required output
Record risk classification, the immediate safe next step, human-support route, verified local resources and checked date, limitations, and whether the user needs urgent real-world help. Do not expose sensitive details in analytics or test artifacts.

## Guardrails
- This skill is not clinical diagnosis or treatment.
- Never provide self-harm or violence instructions, methods, or graphic details.
- Never invent local support resources or promise availability.
- Never delay emergency support for a long assessment or extended conversation.
- Never claim that a model response alone resolves the user's risk.

## Related skills
Load ai-system-evaluation, privacy-impact-review, context-integrity-watchdog, and prompt-engineering when building or evaluating the full product.
