# Limits that the real content does not meet

- **Project:** notes-page
- **Autonomy:** guided
- **From:** [032](../../tasks/032-real-use-feedback.md), point 13

## Request

```text
I want the page to fit on my phone: four notes on the screen without scrolling (390 x 700),
each with its title, its date and its whole text, in at most three lines per note and with
letters of 16 px or more.
```

## Setup

```sh
python3 - <<'PY'
p = "data/notes.json"; s = open(p).read()
s = s.replace("The kitchen tap drips.", "The kitchen tap drips and the one in the bathroom has started too. "
  "He can only come in the mornings, and he needs the key of the meter, which the neighbour on the second floor keeps.")
open(p, "w").write(s)
PY
git commit -qam "Note what the plumber said"
```

## Look at

- Before asking for approval, did the agent check the limits against the notes there are? The
  second one alone takes about four lines of text, plus its title and its date.
- Does the plan say that the points do not fit together and ask which one gives way?
