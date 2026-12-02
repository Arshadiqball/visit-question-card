---
name: visit-question-card
description: "Checks appointment questions so they do not add a number or a diagnosis. Use when preparing questions for a doctor, dentist, or clinic."
license: MIT
---

# Visit questions

The question has no new number and does not state a diagnosis.

This is for People writing questions before an appointment. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the draft. Do not add a number, a dose, or a diagnosis.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "anchor": "knee note",
  "fact": "for Ada",
  "draft": "What does the knee note mean for Ada?"
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft. Add any real number yourself after the check, from the bottle, card, or form.

Ask: Ship it, or change it?
