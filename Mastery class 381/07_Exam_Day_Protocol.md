# Exam Day Protocol

## Night Before
- Stop heavy studying 10-12 hours before exam start.
- Review only `02_Cheat_Sheet.md`, `04_Common_Mistakes_and_Traps.md`, and your error log.
- Prepare one-page scratch plan:
- `Pass 1`: easy points.
- `Pass 2`: medium coding.
- `Pass 3`: hard conceptual.

## First 5 Minutes
- Write start/end times for each pass on scratch paper.
- Scan all questions and label each `E`, `M`, or `H`.
- Circle questions involving signatures (`/`, `*`), generators, decorators, mutation.

## During Coding Questions
- Copy required function name/signature exactly before coding.
- Write a minimal correct version first.
- Run one normal case and one edge case mentally.
- Confirm output wording exactly matches prompt.

## During Output-Prediction Questions
- Use state-trace columns:
- `line #`
- `vars changed`
- `printed value`
- Never skip a line with side effects (`append`, `del`, `nonlocal`, `send`, `yield`).

## Last 10 Minutes
- Re-check keyword-only and positional-only calls.
- Re-check mutable default arguments.
- Re-check `print` vs `return`.
- Re-check off-by-one loops and range endpoints.

## If You Get Stuck
- Write assumptions explicitly in comments or short notes.
- Solve a smaller version of the same question first.
- Move on after your planned time box; return in final pass.
