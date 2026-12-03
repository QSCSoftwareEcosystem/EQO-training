# Facilitator run sheet

Online session, Friday, December 4, 2026, 10:00 a.m.–12:00 p.m. ET.
Participants work individually from their own Workbench accounts. You share
your screen to frame each block; they work in their own window and answer in
the meeting chat. The [facilitator guide](facilitator-guide.md) has the
intended answer, the ChatQEC prompt, and the fallback table.

## People

- **Facilitator:** frames each block, keeps time, and runs the debrief.
- **Operator:** completes the [preflight](operator-preflight.md) before 10:00,
  makes the go/no-go call, and runs or opens the shared run on screen.
- **Chat helper** (the operator or another person): watches the chat and
  handles sign-in and access problems in private messages, so the group keeps
  moving.

## Before the session

**By Thursday, December 3**

- Every participant has tested sign-in to the Workbench.
- The operator has sent the client wheel and its checksum to everyone who
  will use the CLI or Python client.
- Those people have followed the
  [installation guide](../examples/INSTALL.md) and run
  `eqo remote status training`. Nobody installs during the session.
- Give each person one of the six [dry-run assignments](dry-run.md)
  (E1–E3 for training evaluators, D1–D3 for developers). D2 testers install
  the client today and tell you their OS.
- Decide which participants take which lens (see the
  [participant brief](participant-brief.md)), so you can name them in the
  debrief.

**By 9:45 on Friday**

- The operator has finished the preflight and has a prepared completed run ID
  ready to paste.
- Open the Workbench, the [evidence card](evidence-card.html), and this run
  sheet in separate tabs.
- Have the poll and the ChatQEC prompt ready to paste.

## Timing log

This session is a dry run. The E1 evaluator (see the
[dry-run assignments](dry-run.md)) fills in the actual times as the session
runs, so the timings can be adjusted for the real training.

| Planned | Block | Actual start | Actual end | Notes |
|---|---|---|---|---|
| 10:00–10:05 | Welcome and boundaries | | | |
| 10:05–10:17 | Sign in and map EQO | | | |
| 10:17–10:27 | Expectation, ChatQEC, Knowledge | | | |
| 10:27–10:40 | Inspect the workflow | | | |
| 10:40–10:45 | Go/no-go | | | |
| 10:45–10:57 | Generate or select evidence | | | |
| 10:57–11:15 | Compare design, run, and artifacts | | | |
| 11:15–11:25 | CLI/Python cross-check | | | |
| 11:25–11:40 | Compare conclusions | | | |
| 11:40–11:47 | Recovery and feedback | | | |
| 11:47–11:50 | Close | | | |
| 11:50–12:00 | Buffer | | | |

## Block by block

### 10:00–10:05 · Welcome and boundaries

- **Say:** the question, that everyone works individually and compares at the
  end, and that no hardware or scheduler work is allowed.
- **Poll:** “Does a sweep at distances 3 and 5, two error rates, and 32 shots
  per condition support a threshold claim? Yes / No / Partly.” Use the meeting
  poll if available, otherwise ask for answers in the chat. Note the result;
  you repeat it at 11:35.

### 10:05–10:17 · Sign in and map EQO

- **Show:** the Workbench sections once on your screen, then stop sharing.
- **Chat:** “Type **in** when you can see Overview.”
- **Watch for:** names missing from the chat at 10:10. The chat helper
  contacts them privately.
- **Cutoff:** at 10:17 move on. Anyone still blocked follows your screen.

### 10:17–10:27 · Expectation, ChatQEC, Knowledge

- **Chat first:** “Before looking at any result: what do you expect when the
  distance goes from 3 to 5 at a fixed error rate?” Everyone posts an answer.
- **Then:** paste the ChatQEC prompt from the facilitator guide. Ask half the
  group to start with ChatQEC and half with Knowledge.
- **Chat:** “Post one source title.”

### 10:27–10:40 · Inspect the workflow

- **Show:** the first click in Tools, then stop sharing.
- **Chat:** “Post the workflow ID and version, and the number of shots per
  condition.”
- **Watch for:** answers that don't match `chatqec-threshold-sweep` or 32
  shots. Correct them in the chat.

### 10:40–10:45 · Go/no-go

- **Operator shares their screen:** reports the preflight result and confirms
  the path is simulation-only.
- **Say:** the decision out loud: one new run, or the prepared run.

### 10:45–10:57 · Generate or select evidence

- **Operator:** submits at most one run on screen, or opens the prepared run.
- **Chat:** post the run ID so everyone opens the same run.
- **Cutoff:** at 10:55, if no completed result, switch to the prepared run.
  If neither exists, record “no result observed” and continue with the design
  manifest.

### 10:57–11:15 · Compare design, run, and artifacts

- **Say:** “Open the run, copy only the observed rows into your evidence card,
  and leave blank anything the artifact doesn't report.”
- **Chat at 11:10:** “Post the shots per condition you see in the artifact.”
- **Watch for:** values read off the plot instead of the artifact.

### 11:15–11:25 · CLI/Python cross-check

- **Operator demo:** `eqo remote workflows list training` and `eqo remote runs list training`,
  then the run-inspection script, on screen.
- Participants with the client installed follow along. Everyone else watches.
- **If short on time:** cut this block to a 3-minute demo.

### 11:25–11:40 · Compare conclusions

- **Share:** the evidence card page on your screen. Fill in one shared card as
  people post.
- **Chat:** “Post one claim this evidence supports, one it doesn't, and one
  next experiment.”
- **Ask** the lens holders to report, then use the debrief prompts from the
  facilitator guide.
- **At 11:35:** repeat the opening poll and compare with the first result.
- **Do not shorten this block.** It is the point of the session.

### 11:40–11:47 · Recovery and feedback

- Review one blocked or unavailable service the group hit.
- **Chat:** “What was the most confusing step or message?”

### 11:47–11:50 · Close

- Summarize the readiness decision and assign owners for open issues.
- Download the shared evidence card as Markdown.
- Remind everyone to send their [findings report](findings.html) by the end of
  the day.

### 11:50–12:00 · Buffer

Absorbs sign-in or service delays. If you are on time, extend the debrief or
end early.

## If you fall behind

Cut in this order:

1. Shorten the CLI/Python block to a 3-minute operator demo.
2. Merge recovery into feedback.
3. Use the 10-minute buffer.

Keep the full 15 minutes for comparing conclusions.
