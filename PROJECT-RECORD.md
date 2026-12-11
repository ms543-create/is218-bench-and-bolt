# Bench & Bolt

[First Working Slice](#first-working-slice) · [Integrated Build](#integrated-build) · [Current Review 4 build](#review-4). The Review 1 section below preserves the earlier plan.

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

## Review 4 — Demo build

**December 3, 2026.** Momo explicitly approved building the local staff-intake → repair queue → completed workflow. Codex implemented and checked it. This approval is not a simulated customer interview, classmate review or instructor confirmation of solo work.

[App setup and demo](https://github.com/ms543-create/is218-bench-and-bolt#run-locally) · [Repository](https://github.com/ms543-create/is218-bench-and-bolt) · [Implementation](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/app.py) · [Tests](https://github.com/ms543-create/is218-bench-and-bolt/blob/main/tests/test_workflow.py) · [Open review issue](https://github.com/ms543-create/is218-bench-and-bolt/issues/1) · [Portfolio presentation](https://ms543-create.github.io/career---portfolio/demo.html)

### Request through handoff

1. Coordinator enters synthetic rider label, city bike, Brake rub and preferred Friday. The server saves Pending review and issues B-number.
2. Accept and hand to repair queue. Accepted means the shop took the job, not that Friday is booked.
3. Repair staff finish the work; coordinator marks Completed. The detail gives the coordinator the next rider-handoff step. This is an on-screen role handoff on one trusted workstation, not separate authenticated staff accounts or a sent message.
4. Reopen the queue and restart the app: same request, values and status remain in SQLite. The event history preserves the transitions.

### Decision and experiment

Flask validates fields and transitions before committing SQLite changes. Queue and detail share one stored row. A transaction makes the status update and history entry atomic. A transition table keeps the four states inspectable. The test compares it with simpler conditionals over 25 state pairs, including an unknown state: no differences. The table was chosen for readability, not a measured speed advantage. Local-only scope avoids claiming production access control; public deployment needs authenticated coordinator permissions.

### Checks observed December 3

Nine pytest cases passed: full intake/accept/complete with consistent views and a new app instance using the same store; rejected direct completion and repeated/terminal transitions with unchanged event count; five invalid-input cases creating zero rows; CSRF rejection, non-local/foreign-host rejection, escaped HTML, decline finality and missing record; and the 25-pair pattern comparison. A template encoding error found during the first run was fixed and the full suite passed afterward.

**Attempted:** embedded-browser navigation to the local app timed out. Browser gameplay, full keyboard and phone checks remain unverified. Test-client rendering and workflow checks do not replace browser or real-person testing.

### Contribution, process and next work

Momo chose the direction and approved this workflow; Codex wrote the app, templates, tests and documentation. Momo's independent explanation and rehearsal remain pending. No teammate research, version comparison, feedback or reviewer retry is claimed. Instructor confirmation of solo work and a different real reviewer remain open. No optional follow-up flag was added.

**Peer task:** record an inquiry, explain why Friday is not booked, accept it and locate the repair handoff, complete it and reopen its history. Report the specific confusing step in issue 1. Record a decision and linked fix/check, then ask the same reader to retry before closing.

**Changed** — Built persistent staff intake, request queue, permitted status changes and saved handoff history.

**Checked** — Nine automated cases passed; browser rehearsal was attempted but could not connect.

**Next** — Rehearse locally, complete keyboard/phone and real peer checks, and confirm the solo arrangement.

**Personal contribution for owner review** — I chose the local staff workflow and directed AI to implement it. Codex authored and ran the tests; I still need to rehearse and explain the code independently.
