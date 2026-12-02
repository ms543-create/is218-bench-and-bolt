# Bench & Bolt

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
