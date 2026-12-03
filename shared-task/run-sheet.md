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
- The operator has sent the `eqo-client` wheel and its checksum to everyone who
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
| 10:00–10:05 | Welcome, boundaries, how to test | | | |
| 10:05–10:15 | Sign in and map EQO | | | |
| 10:15–10:25 | Expectation, ChatQEC, Knowledge | | | |
| 10:25–10:38 | Inspect the workflow | | | |
| 10:38–10:55 | Go/no-go and evidence | | | |
| 10:55–11:13 | Compare design, run, and artifacts | | | |
| 11:13–11:18 | CLI/Python demo | | | |
| 11:18–11:33 | Compare conclusions | | | |
| 11:33–11:38 | Recovery | | | |
| 11:38–11:50 | Committee debrief | | | |
| 11:50–11:53 | Close | | | |
| 11:53–12:00 | Buffer | | | |

## Block by block

### 10:00–10:05 · Welcome, boundaries, how to test

- **Say:** the question, that everyone works individually and compares at the
  end, and that no hardware or scheduler work is allowed.
- **Say to testers:** jot short notes with the time as you go; write the
  [findings report](findings.html) after the session. The individual evidence
  card is optional; you fill in one shared card together in the debrief.
- **Poll:** “Does a sweep at distances 3 and 5, two error rates, and 32 shots
  per condition support a threshold claim? Yes / No / Partly.” Use the meeting
  poll if available, otherwise ask for answers in the chat. Note the result;
  you repeat it at 11:28.

### 10:05–10:15 · Sign in and map EQO

- **Show:** the Workbench sections once on your screen, then stop sharing.
- **Chat:** “Type **in** when you can see Overview.”
- **Watch for:** names missing from the chat at 10:09. The chat helper
  contacts them privately.
- **Cutoff:** at 10:15 move on. Anyone still blocked follows your screen.

### 10:15–10:25 · Expectation, ChatQEC, Knowledge

- **Chat first:** “Before looking at any result: what do you expect when the
  distance goes from 3 to 5 at a fixed error rate?” Everyone posts an answer.
- **Then:** paste the ChatQEC prompt from the facilitator guide. Ask half the
  group to start with ChatQEC and half with Knowledge.
- **Chat:** “Post one source title.”

### 10:25–10:38 · Inspect the workflow

- **Show:** the first click in Tools, then stop sharing.
- **Chat:** “Post the workflow ID and version, and the number of shots per
  condition.”
- **Watch for:** answers that don't match `chatqec-threshold-sweep` or 32
  shots. Correct them in the chat.

### 10:38–10:55 · Go/no-go and evidence

- **Operator shares their screen:** reports the preflight result and confirms
  the path is simulation-only.
- **Say:** the decision out loud: one new run, or the prepared run.
- **Operator:** submits at most one run on screen, or opens the prepared run.
- **Chat:** post the run ID so everyone opens the same run.
- **Cutoff:** at 10:53, if no completed result, switch to the prepared run.
  If neither exists, record “no result observed” and continue with the design
  manifest.

### 10:55–11:13 · Compare design, run, and artifacts

- **Say:** “Open the run and compare the observed rows with the design
  manifest. Note only what the artifact reports.”
- **Chat at 11:08:** “Post the shots per condition you see in the artifact.”
- **Watch for:** values read off the plot instead of the artifact.

### 11:13–11:18 · CLI/Python demo

- **Operator demo:** `eqo remote workflows list training` and
  `eqo remote runs list training` on screen.
- D2 testers run the [CLI walkthrough](../examples/cli/README.md) and the
  run-inspection script on their own and report in their findings. Don't wait
  for them.

### 11:18–11:33 · Compare conclusions

- **Share:** the evidence card page on your screen. Fill in one shared card as
  people post.
- **Chat:** “Post one claim this evidence supports, one it doesn't, and one
  next experiment.”
- **Ask** the lens holders to report, then use the debrief prompts from the
  facilitator guide.
- **At 11:28:** repeat the opening poll and compare with the first result.
- **Do not shorten this block.** It is the point of the training.

### 11:33–11:38 · Recovery

- Review one blocked or unavailable service the group hit.

### 11:38–11:50 · Committee debrief

This is the point of the dry run. Talk about the training, not the science.

- Go round once: each person gives their top finding from their assignment
  (one sentence each, about a minute per person).
- **Ask:** “What should we cut, what should we keep, and what was missing?”
- **Ask:** “What was the most confusing step or message?”
- Note the top three changes for the real training.

### 11:50–11:53 · Close

- Summarize the readiness decision and assign owners for open issues.
- Download the shared evidence card as Markdown.
- Remind everyone to send their [findings report](findings.html) by the end of
  the day.

### 11:53–12:00 · Buffer

Absorbs sign-in or service delays. If you are on time, extend the committee
debrief or end early.

## If you fall behind

Cut in this order:

1. Skip the recovery block; ask about blocked states in the committee debrief.
2. Use the 7-minute buffer.
3. Shorten the comparison block (10:55) by up to 5 minutes.

Keep the full 15 minutes for comparing conclusions and the full 12 minutes for
the committee debrief.
