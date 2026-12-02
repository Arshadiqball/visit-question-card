# visit-question-card

People writing questions before an appointment.

The question has no new number and does not state a diagnosis.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/visit-question-card
```

Manual:

```bash
cp -r skills/visit-question-card ~/.claude/skills/visit-question-card
```

## Command

```bash
python skills/visit-question-card/scripts/check.py check skills/visit-question-card/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
