# Bench & Bolt

[First Working Slice](#first-working-slice) · [Integrated Build](#integrated-build) · [Improve and Hand Off](#improve-and-hand-off). The Review 1 section below preserves the earlier plan.

<a id="review-1-plan"></a>

## Review 1 — Plan

**Group Customer Studio · Solo draft · Updated December 1, 2026.** This revises the November 12 planning draft for the checkpoint originally due November 13 at 10 a.m. Eastern.

Momo Sacko selected Bench & Bolt's staff-intake direction for this draft. Instructor confirmation of solo work, a different real reviewer, and a completed customer scope conversation remain pending. The stories below are proposed for review.

[Repository](https://github.com/ms543-create/is218-bench-and-bolt) · [Project record source](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/PROJECT-RECORD.md) · [Customer notes](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/customer-kit/CUSTOMER-NOTES.md) · [Review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1) · [Changes](https://github.com/ms543-create/is218-bench-and-bolt/commits/main/)

### Customer and question

The course kit supplies Maya Chen, fictional owner of Bench & Bolt, a bike-repair shop. The intended user is the shop coordinator. The planning question is whether one small intake queue can preserve a repair request and communicate its current status clearly.

**Scenario facts.** An inquiry begins Pending review. Acceptance means the shop has agreed to take the job. A preferred day remains a preference. Records must survive restart. These statements come from the prepared simulated customer scenario. No actual customer dialogue has been recorded. [Original scenario](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/customer-kit/scenarios/repair-shop.md) · [Course kit](https://keithwilliams.org/is218-studio/projects/customer-simulator.html)

### Two options

| Option | Workflow | Tradeoff |
| --- | --- | --- |
| A · Staff intake | Coordinator records a walk-in inquiry, finds it in the queue and updates its status. | One operating role keeps the first interface small; staff must enter each request. |
| B · Rider intake | Rider submits an inquiry; coordinator reviews it separately. | Direct rider entry adds a public form and a permission boundary around the staff queue. |

**Working choice — A.** Keep one local workstation workflow so intake, persistent storage and status handling can be demonstrated together. This rationale was drafted with AI and needs the owner's explanation in review.

### Four proposed stories, features and checks

| User story | Planned feature | Acceptance check — unrun |
| --- | --- | --- |
| As coordinator, enter an inquiry and give the rider a reference. | Validated intake form and receipt. | A valid city-bike request gets an ID and Pending review. Blank, unsupported or overlong input creates no record. |
| As coordinator, find yesterday's inquiry when reopening the app. | Stored queue ordered by creation. | Start a new app instance with the same database and find the original ID, values and status. |
| As coordinator, accept or decline a pending inquiry and complete an accepted job. | Server-controlled status update. | Accept, then complete a request. A direct Pending review → Completed request is rejected with no data change. |
| As coordinator, explain the next step consistently. | Detail view and queue read the same stored record. | Both views show the same status, and a preferred Friday remains labeled as a preference. |

### Data and status rules

Save an inquiry ID, synthetic rider label, bike type (city, road or other), nonblank problem description of 1–240 characters, optional preferred-day text up to 40 characters, status and creation order.

| Current state | Allowed next state | Meaning |
| --- | --- | --- |
| Pending review | Accepted or Declined | Staff have made a decision. |
| Accepted | Completed | Staff have finished the job. |
| Declined | None | Final decision. |
| Completed | None | Final outcome. |

Validate transitions on the server, including direct requests. A rejected change must leave the stored inquiry intact. Use synthetic fixtures throughout. Keep actual contact details, payments, quotes, inventory, booking and automated messages outside the proposed scope.

### Main parts and privacy

Proposed stack: Python, Flask, SQLite, server-rendered HTML/CSS and pytest.

Form → Flask validation → inquiry/transition rules → SQLite transaction → queue and detail views.

Both views read the same database row. The first demo would bind to localhost for a trusted coordinator. Public hosting would require real server-side authentication and coordinator permissions. The public documentation site contains the plan and synthetic examples.

**Pattern experiment, planned.** Compare simple conditionals with a table of allowed status transitions. Run the same allowed/rejected transition cases against both; choose the form the owner can explain and maintain most clearly.

### Ownership and different reviewers

| Part | Proposed owner | Design, coding and testing responsibility | Different reviewer |
| --- | --- | --- | --- |
| Intake and receipt | Momo Sacko | Field wording, validation, save behavior and invalid-input checks. | Real classmate — pending |
| Queue and status | Momo Sacko | Queue layout, permitted transitions, persistence and restart checks. | Real classmate — pending |
| Integration and documentation | Momo Sacko | Consistent views, setup, end-to-end checks and evidence links. | Real classmate — pending |

This is a solo draft. If teammates join, rebalance these slices so each person designs, implements and checks meaningful work, and assign a different named reviewer. Current implemented app contributions are pending.

### Review and check plan

- **Observed December 1.** The draft was compared with the supplied repair-shop scenario and AGENTS.md instructions. The rule table includes the scenario's terminal states and restart requirement.
- **AI review.** Codex suggested the stories and identified that a receipt alone could hide missing persistence. Story 2 therefore requires a new app instance using the same store. Human scope review remains pending.
- **Keyboard check, planned.** Tab through intake, submit invalid data, locate its error and correct it without a mouse.
- **Phone check, planned.** At 390px width, read the queue and use every status action without horizontal scrolling.
- **Privacy check, planned.** Use synthetic data; if hosted publicly, test an unauthorized direct request to the coordinator queue and status endpoint.
- **Useful measure, planned.** Ask a real reader to locate inquiry B-17 and explain its status within 60 seconds. Record elapsed time with a stopwatch and confusion in the GitHub issue. This threshold is a proposed usability goal.
- **Assumption.** Staff can distinguish an accepted repair from a scheduled appointment using the proposed wording. A real reader must test that assumption.

**Peer task.** Open the scenario source, then read “B-17 · Pending review · Preferred day Friday.” Explain the promise and possible next states. Point out a confusing assumption. Record the real observation and choose implement, investigate, defer or decline with a reason. Link accepted changes and checks, then ask the same reviewer to retry. Keep unresolved work open with a next step. [Pending review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1)

### Submission update

**Changed** — Selected the staff-intake draft, documented four stories, saved data, status rules and proposed solo ownership.

**Checked** — Compared the plan with the supplied scenario. Application, keyboard, phone and real peer checks remain unrun.

**Next** — Confirm the solo arrangement, review the proposed scope, name a different reviewer and record real feedback before the first build.

**Personal contribution draft for Momo to review** — I selected Bench & Bolt's staff-intake direction and worked with AI on the planning draft. Coding and independent verification are still planned.


<a id="first-working-slice"></a>

## Review 2 — First Working Slice

Bench & Bolt gives the shop coordinator a way to record a walk-in bike repair inquiry and find it again. Flask validates the form before writing to SQLite. The coordinator’s queue reads the saved inquiry and shows the same reference and status after restart.

[Run the app locally](https://github.com/ms543-create/is218-bench-and-bolt#run-locally) · [Repository](https://github.com/ms543-create/is218-bench-and-bolt) · [Workflow tests](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py) · [Peer review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1)

### Demo task for a classmate

1. Record an inquiry with the synthetic name **Demo rider**, bike type **City**, problem **Brake rub**, and preferred day **Friday**. Find its reference in the coordinator queue under **Pending review**.
2. Try an inquiry with a blank problem. Check that the app rejects it and that the queue still contains the first inquiry.
3. Restart the app from the same folder, keeping its database. Find the original reference and confirm its status is still **Pending review**.

Give the classmate the task without hints, then swap roles. Record where they hesitated, what they observed and any feedback in the linked issue. This classmate walkthrough remains to be documented.

### Checks and design decision

- **Automated walkthrough.** A valid request appeared in the queue as Pending review. A whitespace-only problem returned HTTP 422 and added no queue entry. A fresh app instance using the same SQLite database showed the original reference and status. The full local workflow suite passed **9 tests**.
- **Design pattern.** A state-transition table maps each repair status to the next actions staff can take. An automated test compared the table with an `if`-based version across 25 state pairs. Both agreed. The table keeps the allowed actions in one place for the detail screen and server validation.
- **Simulated customer input.** The fictional repair-shop scenario supplied the pending-review status, the distinction between a preferred day and a booking, and the restart requirement. These came from the prepared scenario. [Customer scenario](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/customer-kit/scenarios/repair-shop.md)
- **Contribution and verification.** Momo chose the staff-intake scope and approved the local workflow. Codex implemented intake, queue, and storage and ran the automated checks. The project record currently describes a solo arrangement and has no documented second contributor or classmate checker. Instructor confirmation of the solo arrangement remains pending.

<a id="integrated-build"></a>

## Review 3 — Integrated Build

Bench & Bolt connects walk-in intake, the coordinator’s queue, and repair handoff. A valid inquiry gets one reference in SQLite. The queue and details read that same record. Each accepted status change is saved together with a history entry.

[Open the local app](http://[::1]:8765/) · [Run the app and see the repository](https://github.com/ms543-create/is218-bench-and-bolt#run-locally) · [Workflow tests](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py) · [Studio review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1)

### Follow one request

1. Enter **Demo rider / City / Brake rub / Friday**. Find the saved reference under **Pending review** in the queue.
2. Show the automated check for trying to complete a pending request. It returns **HTTP 409**. Staff can accept or decline a pending request.
3. Accept the inquiry to hand it to repair staff, then mark the repair **Completed**. Friday remains the rider’s preferred day. Open the request details and show its status history.
4. Restart Bench & Bolt from the same folder with the same SQLite database. Reopen the request from the queue and compare the reference, final status, and history.

### Checked in the current build

All **10 tests passed**. The handoff test verifies that the queue and detail agree, then opens the original request with a new app instance and the same database. The rejected-action test checks that an attempted skip from Pending review to Completed fails, along with repeated or terminal changes. The current build also uses a separate session cookie so the game and repair app can share one browser on localhost. [Handoff and restart test](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py#L27-L38) · [Rejected-action test](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py#L40-L50)

### Simulated customer change

The course scenario asks whether Maya Chen can flag a pending inquiry as **Needs follow-up**. The flag is deferred so the release can focus on intake, status rules, and handoff. A later build would need to store the flag, show it in the queue and detail, and make it read-only once the inquiry leaves Pending review. [Simulated customer scenario](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/customer-kit/scenarios/repair-shop.md)

### Contribution and peer review

Momo chose the staff-intake scope and approved the request workflow through coordinator handoff. Codex implemented it and ran the automated tests. The current project record describes a solo arrangement. Peer observations and a teammate check remain undocumented. Give a classmate the request task above, swap roles, and record their observations in the [Studio review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1).

<a id="review-4"></a>
<a id="improve-and-hand-off"></a>

## Review 4 — Improve and Hand Off

Momo chose the staff-intake scope and approved the request workflow through repair handoff. Codex implemented the app and ran the tests. The project record describes a solo build. Instructor confirmation, teammate checks and a real classmate’s feedback and retry remain undocumented.

[App setup](https://github.com/ms543-create/is218-bench-and-bolt#run-locally) · [Repository](https://github.com/ms543-create/is218-bench-and-bolt) · [Workflow tests](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py) · [Studio review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1) · [Portfolio article](https://ms543-create.github.io/career---portfolio/group-case-study.html)

### Run the app and try the handoff

Clone the repository and run these commands from its root using Python 3.14 and PowerShell. On macOS or Linux, use `.venv/bin/python` for the last two commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app run --host ::1 --port 8765
```

Leave the terminal open and open the [local coordinator queue](http://[::1]:8765/). Use synthetic data. Enter **Demo rider / City / Brake rub / Friday**, find the request under **Pending review**, and accept it to hand it to repair staff. Mark it **Completed**, reopen its reference, and describe the final handoff from its history. Friday remains the rider’s preferred day. Restart using the same command and confirm that the same entry and history are still there.

### Acceptance checks against the simulated customer scenario

The tests use Maya Chen’s fictional requirements from the prepared scenario as the expected results. Simulated customer sign-off remains pending. [Simulated customer scenario](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/customer-kit/scenarios/repair-shop.md)

| Story | Automated result |
| --- | --- |
| Record an inquiry | Valid data saves with a reference. Blank or otherwise invalid input creates no request. |
| Review the queue | The queue and detail agree on the status. Reopening with the same SQLite database preserves the request. |
| Make a decision | Accept, decline, and complete follow the state table. A request to complete a pending inquiry returns HTTP 409. |
| Hand off the repair | Acceptance and completion appear in the history, which is still available after restarting the app with the same database. |

The scenario’s optional **Needs follow-up** flag was deferred so the release could focus on intake, status changes, and handoff. Flask validates transitions before saving the new status and its history entry in one SQLite transaction. The transition table matched the conditional reference on all 25 state pairs tested.

### Real peer review and follow-up

Give a classmate the handoff task above without steering them through the controls. Ask them to record where they paused, what they expected, and what changed if they tried it again. The [Studio review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1) currently contains the task and technical checks. A real peer’s comment, a fix prompted by that feedback, and their retry are pending.

**Technical fix and verification.** Bench & Bolt now has its own session cookie name. This addresses the form error observed when switching between two localhost apps in the same browser. Codex reran the suite and all **10 tests passed**, including the cookie-name regression. [Fix and test](https://github.com/ms543-create/is218-bench-and-bolt/commit/76bc9a28f1a0334bdfc80aecbbcd639347920f50)
