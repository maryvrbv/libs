# CUSP rules

**Applies to:** anything in `cusp-agentic-system`, `artesia-*` or `delivery-specs`, and CUSP screens in Figma.

For any CUSP text, these rules win over the general advice in this skill. Read the sources first, they may have changed:
- `docs/CUSP_Tone_Of_Voice.md` in `cusp-agentic-system` (the UI/Product Copy and Tooltips sections for in-app text)
- `docs/team-rules.md` → Copy
- `.claude/skills/strings/references/regulated-copy.md`

## Writing

- **British English:** personalise, not personalize. Smart quotes. Dashes are allowed, so skip "no em dashes" advice from other skills.
- **Direct, calm, short and plain.** No slang, jokes, hype or cutesy errors.
- **Titles name the action or the state** ("Fund your portfolio"). They aren't slogans. Perks and facts go in the body. When a tone-of-voice sample sounds like a slogan, team rules win.
- **Check the prohibited words** in the tone of voice, such as "guarantee", "get now" and "last chance". The required words and signature phrases are for brand copy; don't force them into UI text.
- **Match sibling screens:** the same thing has the same name everywhere.

## Facts

- **Name a cause only if the system knows it.** The error templates here say things like "Your card was declined". If the cause isn't confirmed, say what failed and what to do next, and ask.
- **Don't invent** amounts, limits, timings, fees or eligibility. Mark what's missing as a question.
- **A zero fee shows the value** ("$0.00"), never "Free".
- **Keep placeholders** such as `%s` exactly as they are.

## Compliance

List every text that makes a claim about fees, risk, returns, past performance, Shariah, bonuses, safety, advice or who manages the money, regulation or partners. Compliance decides whether it's allowed; never say it is.

## Where the text goes

- Propose text in chat, per element. Don't edit Figma, Crowdin or Notion without approval.
- Crowdin is the source of truth. A UX writer and marketing review in-app copy; Marketing owns landing pages.
- Write English only. Point out idioms that would be hard to translate into Arabic.
- Run `scripts/nbsp.py` on the final text. `/strings` treats non-breaking spaces as normal ones, so they don't cause false mismatches.
