# PART 2: DECISION-CARDS COMMENT SKELETON

## 🗳️ Decision cards D1 to D{{N}}

The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer one card per message by its code (for example `D{{k}}-a`). If a card here and the body disagree about a decision (options, labels, class, state), this card wins; about the value of a fact (F1 to F{{last fact number}}), the body's fact register wins.

**On every card below these are N/A:** {{REQUIRED. list each field that no source holds for this case, each with the reason, for example: digest (no card file; revision r1, date, source: the issue body); the ask-the-owner option (you are asked); option defenders (no debate was run); claim counts and searched sources (no claim inventory was run); confidence (no source gives one); an owner label (no owner answer found yet). Then say "Conflicts: none, except on D<n>." or "Conflicts: none." Every "pick" is the AI agents' suggestion, not yours.}}

**Under every answer:** an answer only records your choice, plus the local edits a card names. No agent pushes, merges, posts to GitHub, {{case-specific actions an agent still may not take}} without your typed go.

{{repeat the block below once per card, D1 upward, in index order}}

<details>
<summary><b>D{{n}}</b> · {{short question, 3 to 8 words}} · <code>OPEN</code>{{OPTIONAL. add " (only if D<m> is <code>D<m>-<letter></code>)" when the card depends on another}}</summary>

**🆔 Identity.** Asked as "{{the question as it appears in the body index}}"{{OPTIONAL. " · also: Part C item C<n>."}}

**❓ Need.**
- **Choice:** {{REQUIRED. what is to be decided, one sentence}}
- **Why now:** {{REQUIRED. why the answer is needed now, with the dated fact and its fact ID}}
- **Affected:** {{REQUIRED. what the answer changes: issues, files, sessions, entries}}
- **Cost of waiting:** {{REQUIRED. what happens if nobody answers}}

**🏷️ Conflicts.** {{OPTIONAL. Only when two sources disagree about this decision: name both, say which is unresolved and why it may not be a proven conflict (Inference). Otherwise delete nothing: write N/A: no conflict}}

**📚 Context.** *Words used:* {{REQUIRED. **term** = plain meaning, repeat for each term the card uses}}. *Needs first:* {{card ID, or nothing}}. {{EITHER, inline: *Premises:* S<n> (<label>), S<n>. OR, as a table (use this when the card has more than two premises):}}

| Premise | Authority label | Source |
|---|---|---|
| {{repeat for each premise: the statement, numbered if there are more than two}} | {{one of: Owner answer / Owner ruling / Owner direction / Agent-accepted default / Agent triage / Inference / Unverified, with a short note, for example date and scope}} | {{path, section name or fact ID}} |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **{{letter}}.** {{repeat for each option, a upward: name and what it does}} | {{reasons for, with fact IDs}} | {{reasons against, with fact IDs}} | {{Yes / N/A}} · {{Yes / Yes, owner only / No}} |
| **{{letter}}.** {{REQUIRED on every card: the do-nothing option ("Leave it" / "Neither" / "No B" / "No answer, default applies"). It is last on most cards; the original D1 put it first, so place it where the choice reads best}} | {{what it avoids}} | {{what it leaves}} | Yes · Yes |

**⭐ Pick (agents').** **{{letter}}** {{when and under what condition}}. Beats {{other letter}}: {{one reason each}}. Uncertainty: {{what is unverified, or N/A: none}}.

**🔍 Unknowns.** {{REQUIRED. what nobody could check, or N/A: none}}

**🔗 Effects.** {{REQUIRED. other issues or pull requests this touches and how (open or closed), then "Permission: N/A." or "Permission: <what the owner must type>."}}

**🔀 Would flip.** {{REQUIRED. repeat for each flip: "<condition> → **<letter>** (trigger: <what happens>; resolves: <who>)." If no sensitivity step was run: N/A: no sensitivity step was run, plus the one reason a flip would have to remove}}

**🗨️ Response.** *Question:* {{REQUIRED. the question in plain English, naming each option by letter and a few words}}
- `D{{n}}-{{letter}}` ({{short name}}): {{what this answer does, in one sentence, and what it does not do}}
- {{repeat for each option, one line per reply code, in the same order as the Options table}}

If you wait or do not answer: {{REQUIRED. the default outcome and whether the card stays open}}.

</details>
