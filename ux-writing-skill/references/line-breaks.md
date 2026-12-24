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

## Start each sentence on a new line

Also called semantic line breaks: a line ends where a thought ends, not where the space ran out.

| Before | After |
|---|---|
| This is First Abu Dhabi Bank’s limit. You can<br>make several transfers a day | This is First Abu Dhabi Bank’s limit.<br>You can make several transfers a day |

```bash
python3 ~/.claude/skills/ux-writing/scripts/nbsp.py --sentences "This is the bank’s limit. The daily limit is AED 5,000"
```

- **Use it for** short text of two or three sentences in a bottom sheet, dialog, empty state or result screen, above all when it's centred.
- **Don't use it for** long paragraphs, legal text, notifications, or lists and rows with little height.
- **The break goes only between sentences.** Inside a sentence, non-breaking spaces do the work. Don't glue a whole sentence together: it would overflow on a narrow screen.
- **It's a real line break (`\n`) in the string.** Keep the period before it, and none at the very end. Tell the person that developers and Crowdin need the same break.
- **Check the height.** The text can grow by a line. If a sentence leaves one or two words on its second line, first join the phrase they belong to by hand (up to about 30 characters): "allows / up to AED 15,000 per transfer", not "allows up to AED 15,000 / per transfer". If that doesn't help, shorten the sentence.

## Limits

- **Texts of three words or fewer** (most buttons and labels) get only the number, date and name joins.
- **Joined pieces stay within 22 characters,** so they don't overflow on narrow screens or with large system text. Numbers and names are always joined.
- **English only.** Arabic text is returned unchanged.
- **Don't add line breaks inside a sentence** to fix wrapping. They look wrong on other screen sizes. Between sentences they're fine, see above.
- **It can't guarantee every line.** Look at the text at the real width and at a large text size.

## In the answer

Give the clean text with the characters already in it, ready to paste. Add a `--show` version so the person can see where they are.
