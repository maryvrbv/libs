# Line breaks and non-breaking spaces

Keep text from breaking in ugly places: a lone last word, an article hanging at the end of a line, a number cut off from its unit. Use the real character U+00A0, never `&nbsp;`.

Don't type U+00A0 by hand, it gets lost easily. Run the script on the final English text:

```bash
python3 ~/.claude/skills/ux-writing/scripts/nbsp.py "Add funds to start building a portfolio"
python3 ~/.claude/skills/ux-writing/scripts/nbsp.py --show "..."   # shows each one as ⍽
```

## What it joins

| Join | Example (⍽ = non-breaking space) |
|---|---|
| Currency and amount, number and unit | AED⍽500, 3⍽days, 5⍽% |
| Currency and placeholder | AED⍽%s, {amount}⍽USD |
| Day and month, "Step 1" | 24⍽December, Step⍽1 |
| Names that shouldn't split | Face⍽ID, Apple⍽Pay |
| A dash and the word before it | risk⍽– so |
| Articles and one- or two-letter words with the next word | the⍽bank, to⍽invest |
| The last two words, or three when they're very short | your⍽bank, transfers⍽a⍽day |

## Limits

- **Texts of three words or fewer** (most buttons and labels) get only the number, date and name joins.
- **Joined pieces stay within 22 characters,** so they don't overflow on narrow screens or with large system text. Numbers and names are always joined.
- **English only.** Arabic text is returned unchanged.
- **Don't add manual line breaks** to fix wrapping. They break on other screen sizes.
- **It can't guarantee every line.** Look at the text at the real width and at a large text size.

## In the answer

Give the clean text with the characters already in it, ready to paste. Add a `--show` version so the person can see where they are.
