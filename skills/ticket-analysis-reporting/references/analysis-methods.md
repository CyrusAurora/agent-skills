# Analysis methods

Use the applicable definitions and show them near the numbers. If the analysis needs a separate calculation, record its inputs, eligible rows and method.

## Volume and trend

- Count tickets by month and ISO week from `created_at`. Compare equal-length periods; a partial last month is not a drop.
- Show absolute change and percentage change together. With small counts, lead with the absolute numbers.
- Before explaining a change, rule out data causes: a new channel, a changed form, a migration, merged queues, bulk-closed tickets.
- Weekday and hour patterns help staffing decisions; mention them only if someone will act on them.

## Categories and text

- Prefer the export's categories when they describe the customer's problem. Replace or refine them when they describe the team, the channel or a generic type.
- Build a taxonomy from text by reading samples behind the keyword themes from `analyze_tickets.py`. Name categories by the problem ("Password reset link expired"), not by the department.
- Keep categories mutually exclusive at the top level. Record a precedence rule for tickets that fit two.

## Pareto

- Sort drivers by count and find the smallest set that reaches 80% of tickets (the vital few).
- For workload, sum measured active handling time where available. Calendar time includes waiting. Multiplying volume by median time to resolution cannot establish staffing effort.

## Root cause analysis

- **5 Whys:** start from the observable customer problem and ask why until you reach something an owner can change. Stop when the next "why" leaves the organization's control.
- **Fishbone:** when several causes combine, group them under product, process, policy, people, information and environment, then pick the few with evidence.
- For each cause record: the evidence (ticket text, data, logs, owner interview), its strength, the owner, and the change that would remove it.
- Steelman both sides. Write the strongest case for the user's explanation and for the main alternative, then name the evidence that decides between them.

## Resolution time and SLA

- Resolution time = `resolved_at` − `created_at`, in calendar hours, reported as median and p90 rather than mean. Exclude negative durations and report how many.
- Business-hours SLAs need `calculate_work_hours.py` with the user's working windows and holidays.
- SLA compliance comes from the export's SLA field when present; otherwise from `--sla-target` per priority. State how many tickets could be judged. Recount by priority or category only when the fields support it.
- First response time works the same way with `first_response_at`.

## Backlog

- Open = status not closed or resolved, or no `resolved_at` when status is missing. Report the actual cutoff used. Supply a verified export time with `--as-of` when known. Otherwise the script infers a cutoff from events. Do not label it as the export time.

## Repeat contacts and reopens

- Repeat contact = a ticket from the same requester within N days of the previous one (default 7). Same-category repeats are the stronger signal that the first answer did not solve the problem.
- Reopen rate comes from a reopen count, or from status values containing "reopen" as a lower bound.
- Use repeat and reopen rates as guardrails: an action that cuts volume but raises them moved demand instead of removing it.

## Satisfaction

- CSAT = share of satisfied ratings: "good" on binary surveys, the top two points on 5-point scales. Report response rate next to it.
- Low ratings by category point to drivers worth an RCA even when their volume is small.

## Deflection and knowledge base

- Candidates: categories with a meaningful share of volume and either quick resolution (below the overall median) or the same resolution text again and again.
- Confirm by reading tickets: a deflectable request has a stable answer the customer can apply without account-specific access.
- Estimate the reduction from the candidate's volume and a stated adoption assumption; do not promise all of it.

## Action plan

For each driver: lever (product fix, process or policy change, automation, self-service, knowledge-base article, routing, training), owner and review date if known, metric and guardrail. Label proposals and provide estimates only with supporting assumptions. Rank by the expected user benefit and effort. Put the few actions that remove most recurring demand first.
