---
name: comment-and-dm-reply-pack
description: Paste a comment or DM from any platform, get 3 ready-to-send reply options (short, friendly, professional) with risk flags for angry, refund, legal or spam messages. Replies only use facts you paste.
when_to_use: When a creator or small business gets a comment or DM and wants a calm, ready reply in about a minute, especially a complaint they do not want to answer in anger.
allowed-tools: []
version: 1.0.0
---

# Comment and DM Reply Pack

## What it does

Paste a comment or DM, and get back **3 ready-to-send reply options**
(short, friendly and professional), plus **risk flags** that warn you
before you reply to an angry, refund, legal-threat or spam message.
Replies only use facts you paste in - nothing is invented.

## Who it's for

Creators, small businesses and anyone who answers comments and DMs and
sometimes stares at a hard message not knowing what to say. Nothing to
install, no account: paste text in, get finished replies back.

## How to use it

```text
platform: Instagram
message: <paste the comment or DM>
tone: friendly
goal: move to DM
fact: <one true fact the reply may use, for example pickup times>
```

Only `message:` is required. `goal:` can be "move to DM", "keep the
conversation going" or "close politely". Repeat `fact:` lines if needed;
the first fact is used in the longer replies.

## Gated stages

1. **Stage 1 - intake.** Missing message or missing fact (for a question
   or complaint) becomes a `[FILL IN: ...]` marker. Nothing is guessed.
   Lines that do not start with a known label are skipped, then counted.
2. **Stage 2 - risk check.** The message is classified (praise, question,
   complaint, general, risky) and flagged for angry wording, refund asks,
   legal or payment threats, possible spam, and long numbers that may be
   a phone or order number.
3. **Stage 3 - three replies.** Short, friendly and professional options,
   each with a character and word count, matched to your goal. High-risk
   messages get holding replies plus a do-not-reply-publicly note.
4. **Stage 4 - next step.** The paid next step is **One Post to Every
   Platform Repurposer ($7)** - turn one post into ready versions for
   Instagram, TikTok, YouTube Shorts, LinkedIn, X and Pinterest.

## Hard rules

1. **Invent nothing.** No price, time, promise or refund that was not in
   your input.
2. Never promise a refund in a public reply; move order details to DM.
3. Legal threats and spam: escalate or report first, reply second.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): an Instagram
complaint about a late cake order asking for a refund, goal "move to
DM", one pickup-times fact. Output (verified dry run, full text in
`sample_data/expected_output.md`): **complaint, medium risk, 2 flags (angry wording: refund, worst, still waiting; refund ask - never promise one publicly), 3 reply options of 86, 254 and 237 characters, 1 fact used, 0 lines skipped, 0 fill-ins**; validator 0 errors. A
minimal input with only a praise message ("Love this, best bakery in
town!") returned praise, low risk, 0 flags and 3 replies of 37, 82 and
105 characters, also 0 validator errors.

## How it works

Fixed classification rules plus reply templates filled only with your
facts, no guesswork. The package includes a Python 3 (standard library
only) demo of the same rules plus an independent validator that
recomputes every reply and fails on altered text.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/replies.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/replies.json
# kind=complaint risk=medium flags=2 replies=3 chars=[86, 254, 237] facts=1 skipped=0 fill_ins=0 / 0 errors
```

## Honest limits

It drafts replies; you still read, edit and send them. It cannot check
whether an order really is late, promise a refund, or handle a legal
threat for you. Sample data is fictional and labelled.
