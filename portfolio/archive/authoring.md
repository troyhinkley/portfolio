---
description: A human review workflow for AI-assisted documentation with a worked example of an unsupported claim.
---
# Reviewing an AI-generated draft

**Illustrative workflow** · Editorial quality assurance

I use structured writing instructions to separate what a source says from what a draft assumes. A human reviewer owns the final wording.

## Example review

**Input record**

> The editor sent revision 3 to the review team on May 12.

**Simulated draft**

> The review team approved revision 3 on May 12.

The verb changes the document's status. A spell check would miss it.

| Claim | Evidence | Decision |
| --- | --- | --- |
| Revision 3 | Explicit in the record | Keep |
| Sent on May 12 | Explicit in the record | Keep with the original action |
| Approved | No decision recorded | Remove and request the decision record |

**Revised copy**

> On May 12, the editor sent revision 3 to the review team.

## Writing specification

1. Attach a source identifier to every proposed status change.
2. Preserve the actor, action, date, and degree of certainty.
3. Mark missing information as **[SOURCE NEEDED]** in the working draft.
4. Route open questions to the named reviewer. Keep the draft out of publication until that reviewer resolves them.

## Limitations

A model may invent a plausible citation or omit a qualification without flagging it. I compare the draft with the source in both directions, looking for additions and omissions. A missing-information marker helps me track a question. Its absence says nothing about accuracy.

[See a regulatory review record →](case-study.md#regulatory-review-matrix)
