# Comment and DM Reply Pack

## What it does

Paste a comment or DM from any platform, and get back 3 ready-to-send
reply options (short, friendly and professional), plus risk flags for
angry, refund, legal-threat or spam messages. Replies only use facts
you paste in.

## Who it's for

Creators, small businesses and anyone who answers comments and DMs and
wants a calm reply in about a minute. Nothing to install.

- Agensi (free): https://agensi.io/skills/comment-and-dm-reply-pack
- GitHub: https://github.com/VIKRAM-1318/comment-and-dm-reply-pack
- Creator: Vikram R — https://www.agensi.io/creators/agensi-io-creators-vikram-r

## Before / after (real verified sample)

Before (fictional sample): an Instagram complaint - "This is the worst
service, still waiting for my cake order from Saturday and nobody
replies. I want a refund!" - with goal "move to DM" and one fact about
weekend pickup times.
After (verified dry run, `sample_data/expected_output.md`): complaint, medium risk, 2 flags (angry wording: refund, worst, still waiting; refund ask - never promise one publicly), 3 reply options of 86, 254 and 237 characters, 1 fact used, 0 lines skipped, 0 fill-ins.
The honest finding: the message looks like a simple complaint, but it
carries a refund ask, so the pack flags "never promise one in a public
reply" and moves order details to DM instead. A minimal praise-only
input returned low risk, 0 flags and 3 replies of 37, 82 and 105
characters. An independent validator recomputes every reply: 0 errors
on both runs.

## How to run the demo

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/replies.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/replies.json
```

Python 3, standard library only. No dependencies.

## Project structure

`SKILL.md` (the skill), `scripts/` (pipeline + validator), `references/`
(decision matrix, failure modes), `templates/output_template.md`,
`sample_data/` (fictional input + verified expected output).

## Next step

Replies handled and want the post itself everywhere? **One Post to
Every Platform Repurposer ($7)** —
https://agensi.io/skills/one-post-to-every-platform-repurposer

## Limits

It drafts replies; you read, edit and send them. It cannot verify an
order, promise a refund, or handle legal threats. Sample data is
fictional and labelled. MIT licensed.
