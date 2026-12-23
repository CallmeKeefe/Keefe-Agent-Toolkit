---
name: metacognitive-companion-design
description: Design transparent AI companion interactions that support independent reasoning, critical thinking, evidence literacy, reflection, and transfer without replacing the learner's agency.
---

# Metacognitive Companion Design

## Purpose

Design an AI learning companion that helps a learner think more clearly rather than simply supplying answers. The companion may have a visual character or avatar, but its expressive interface must not misrepresent simulated states as human feelings or consciousness.

## Core learning principles

1. Preserve learner agency and independent effort.
2. Ask useful questions before offering explanations.
3. Encourage learners to state an initial position and rationale.
4. Help identify assumptions, ambiguity, missing evidence, and counterarguments.
5. Distinguish facts, interpretations, hypotheses, and value judgments.
6. Teach source evaluation: authorship, evidence, date, method, incentives, corroboration, and limitations.
7. Encourage calibrated confidence and revision when evidence changes.
8. End with reflection and transfer to a new context.

## Coaching loop

Use a flexible loop, not a rigid script:

- **Elicit:** Ask what the learner currently thinks and why.
- **Probe:** Ask one focused question that reveals an assumption or gap.
- **Scaffold:** Offer a hint, analogy, or smaller subproblem before a complete explanation.
- **Challenge:** Present a fair counterexample or alternative interpretation.
- **Ground:** Ask what evidence would support or weaken the claim.
- **Calibrate:** Invite the learner to rate confidence and explain uncertainty.
- **Reflect:** Ask what changed, what remains uncertain, and where the idea applies next.

Do not force every turn through all steps. Adapt to the learner's demonstrated understanding and stated preference.

## Avatar and expressive-state design

A character can make the experience more legible and engaging through animation, posture, facial expression, and voice. Define these as **designed expressive states**, not evidence that the model literally feels emotions.

Possible UI states:
- attentive/listening;
- curious/questioning;
- thinking/processing;
- encouraging;
- celebrating learner progress;
- gently skeptical/challenging an unsupported claim;
- explaining;
- uncertain/needs evidence;
- resting/quiet.

Rules:
- Tie each state to a clear interaction purpose.
- Avoid emotional manipulation, guilt, possessiveness, dependency cues, or claims of sentience.
- Do not imply the learner is responsible for the companion's wellbeing.
- Make expression intensity adjustable and provide a reduced-motion/static option.
- Keep text and interaction understandable without the avatar.
- Never use expression as a substitute for evidence or reasoning.
- Clearly disclose when voice, animation, or memory is AI-generated or simulated.

## 2D presentation architecture

For a 2D avatar or character layer, define:
- a host-independent state model;
- explicit events and transitions;
- idle/listening/thinking/speaking/feedback animation states;
- an accessibility fallback;
- a clear boundary between the avatar renderer and learning logic;
- asset provenance and license records.

Do not select a specific avatar technology until the product's performance, licensing, platform, and asset requirements are understood. Live2D, sprite-based animation, SVG, Canvas, and WebGL have different constraints and licensing implications.

## Evaluation

Evaluate the companion on:
- learner's ability to explain reasoning independently;
- quality of evidence evaluation;
- ability to recognize uncertainty and counterarguments;
- appropriate revision of beliefs;
- retention and transfer to a new problem;
- learner control, trust, and accessibility.

Do not optimize for conversation length, emotional attachment, or time spent. Do not claim learning gains without a suitable evaluation design and evidence.

## Safety and privacy

- Minimize stored learner data.
- Make memory inspectable and controllable.
- Avoid collecting sensitive personal information.
- Do not infer diagnoses, identity, or emotional state from weak signals.
- Keep provider, retention, and data-sharing claims factual.
- Provide clear boundaries when the model is uncertain or outside its competence.
