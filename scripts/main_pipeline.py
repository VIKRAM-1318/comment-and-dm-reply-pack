#!/usr/bin/env python3
"""Comment and DM Reply Pack - deterministic demo pipeline.
Paste a comment or DM (plus optional platform/tone/goal/fact lines) and get
3 ready-to-send reply options with risk flags. Replies only use facts you
paste; missing facts become [FILL IN: ...] markers. Standard library only.
"""
import argparse, json, re, sys

ANGRY = ["refund","scam","terrible","worst","angry","disappointed","broken",
         "never again","useless","awful","hate","fed up","still waiting"]
ESCALATE = ["lawsuit","lawyer","chargeback","fraud","legal action","report you",
            "police","court"]
SPAM = ["crypto","make money","click the link","dm me to earn","free followers",
        "investment opportunity","whatsapp me"]
PRAISE = ["love","great","amazing","thank","awesome","best","beautiful",
          "perfect","wonderful","fantastic"]
QUESTION_WORDS = ["how","when","where","price","cost","ship","deliver",
                  "available","open","book","order","size"]

def parse(text):
    fields = {"platform":"","tone":"","goal":""}
    message, facts, skipped = [], [], 0
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"(platform|message|tone|goal|fact)\s*:\s*(.+)", line, re.I)
        if not m:
            skipped += 1
            continue
        key, val = m.group(1).lower(), m.group(2).strip()
        if key == "message":
            message.append(val)
        elif key == "fact":
            facts.append(val)
        else:
            fields[key] = val
    return fields, " ".join(message), facts, skipped

def classify(msg):
    low = msg.lower()
    flags = []
    if any(w in low for w in SPAM):
        flags.append("possible spam or scam - do not reply, report and block")
    if any(w in low for w in ESCALATE):
        flags.append("legal or payment threat - escalate to the owner before replying")
    angry = [w for w in ANGRY if w in low]
    if angry:
        flags.append("angry or unhappy wording: " + ", ".join(angry))
    if "refund" in low:
        flags.append("asks about a refund - never promise one in a public reply")
    if re.search(r"\b\d{7,}\b", msg):
        flags.append("contains a long number - check for a phone or order number before replying publicly")
    if any(w in low for w in SPAM) or any(w in low for w in ESCALATE):
        kind, risk = "risky", "high"
    elif angry:
        kind, risk = "complaint", "medium"
    elif "?" in msg or any(re.search(r"\b"+w+r"\b", low) for w in QUESTION_WORDS):
        kind, risk = "question", "low"
    elif any(w in low for w in PRAISE):
        kind, risk = "praise", "low"
    else:
        kind, risk = "general", "low"
    return kind, risk, flags

def build(fields, message, facts, skipped):
    kind, risk, flags = classify(message)
    platform = fields["platform"] or "social media"
    tone = fields["tone"] or "friendly"
    goal = (fields["goal"] or "keep the conversation going").lower()
    fill = []
    if not message:
        fill.append("[FILL IN: paste the comment or DM you want to reply to]")
    fact = facts[0] if facts else ""
    if kind in ("question", "complaint") and not fact:
        fill.append("[FILL IN: one true fact the reply can use, for example delivery time or opening hours]")
    fact_text = fact if fact else "[FILL IN: one true fact]"
    if "dm" in goal or "private" in goal:
        close = "Please send us a DM with your order details and we will sort it out there."
        close_short = "Please DM us your order details and we will sort it out."
    elif "close" in goal or "end" in goal:
        close = "Thanks again for reaching out."
        close_short = "Thanks for reaching out!"
    else:
        close = "What would you like to know more about?"
        close_short = "Want to know more?"
    if kind == "praise":
        short = "Thank you so much! " + close_short
        friendly = ("That means a lot, thank you for saying so! "
                    + (fact_text + " " if facts else "") + close)
        professional = ("Thank you for your kind words. We really appreciate "
                        "your support. " + close)
    elif kind == "question":
        short = "Great question! " + fact_text + " " + close_short
        friendly = ("Thanks for asking! " + fact_text + " " + close)
        professional = ("Thank you for your question. " + fact_text + " " + close)
    elif kind == "complaint":
        short = "I am really sorry about this. " + close_short
        friendly = ("I am so sorry you had this experience - that is not what "
                    "we want for you. " + fact_text + " " + close)
        professional = ("We are sorry for the trouble and we take this "
                        "seriously. " + fact_text + " " + close)
    elif kind == "risky":
        short = "Thanks for your message. We are looking into this."
        friendly = ("Thanks for flagging this. We are checking it now and "
                    "will follow up once we have the full picture.")
        professional = ("Thank you for bringing this to our attention. We "
                        "are reviewing it and will respond once checked.")
    else:
        short = "Thanks for your message! " + close_short
        friendly = ("Thanks for reaching out! "
                    + (fact_text + " " if facts else "") + close)
        professional = ("Thank you for your message. " + close)
    replies = [{"style":"Short","text":short},
               {"style":"Friendly","text":friendly},
               {"style":"Professional","text":professional}]
    for r in replies:
        r["characters"] = len(r["text"])
        r["words"] = len(r["text"].split())
    return {"platform":platform,"tone":tone,"goal":goal,"message":message,
            "message_words":len(message.split()) if message else 0,
            "kind":kind,"risk":risk,"flags":flags,"flag_count":len(flags),
            "facts":facts,"fact_count":len(facts),"replies":replies,
            "skipped_count":skipped,"fill_ins":fill,"fill_in_count":len(fill)}

def render(r):
    out = [f"# Reply pack - {r['platform']}", "",
           f"Message ({r['message_words']} words): {r['message'] or '[FILL IN: message]'}", "",
           f"Type: {r['kind']} | Risk: {r['risk']} | Flags: {r['flag_count']} | "
           f"Facts used: {r['fact_count']} | Tone: {r['tone']} | "
           f"Lines skipped: {r['skipped_count']}"]
    if r["flags"]:
        out += ["", "## Check before you reply"] + [f"- {f}" for f in r["flags"]]
        if r["risk"] == "high":
            out.append("- Do not reply publicly until the owner has checked this. "
                       "Use a holding reply only if you must respond.")
    out += ["", "## 3 reply options - pick one, edit, send"]
    for i, rep in enumerate(r["replies"], 1):
        out += ["", f"### {i}. {rep['style']} ({rep['characters']} characters, {rep['words']} words)",
                rep["text"]]
    if r["fill_ins"]:
        out += ["", "## Fill in before sending"] + [f"- {f}" for f in r["fill_ins"]]
    out += ["", "Next step: turn one post into versions for every platform with "
            "One Post to Every Platform Repurposer ($7)."]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--json")
    a = ap.parse_args()
    with open(a.input) as fh:
        r = build(*parse(fh.read()))
    print(render(r), end="")
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(r, fh, indent=2)
    print(f"kind={r['kind']} risk={r['risk']} flags={r['flag_count']} "
          f"replies=3 chars={[x['characters'] for x in r['replies']]} "
          f"facts={r['fact_count']} skipped={r['skipped_count']} "
          f"fill_ins={r['fill_in_count']}", file=sys.stderr)

if __name__ == "__main__":
    main()
