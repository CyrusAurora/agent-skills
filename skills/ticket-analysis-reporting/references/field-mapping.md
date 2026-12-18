# Field mapping

## Canonical fields

| Field | Meaning | Typical columns |
|---|---|---|
| `ticket_id` | Unique ticket identifier | Id, Ticket ID, Issue key, Number, Case number, 工单编号 |
| `created_at` | When the request was opened | Created, Created at, Opened, Created time, 创建时间 |
| `first_response_at` | First agent reply | First response time, First reply time, 首次响应时间 |
| `resolved_at` | When it was resolved or closed | Resolved, Solved at, Closed, Resolved time, 解决时间 |
| `status` | Current state | Status, State, 状态 |
| `priority` | Priority, urgency or severity | Priority, Urgency, Severity, 优先级 |
| `category` | Problem type | Category, Issue Type, Ticket type, Type, 分类 |
| `subcategory` | Second-level type | Subcategory, 子分类 |
| `product` | Product, module, service or component | Component/s, Product, Service, Configuration item, 系统, 模块 |
| `channel` | Where the request came in | Via, Source, Channel, Contact type, 渠道 |
| `subject` | Short title | Subject, Summary, Short description, 标题 |
| `description` | Customer's text | Description, Body, 问题描述 |
| `resolution` | How it was solved | Close notes, Resolution notes, Solution, 解决方案 |
| `assignee`, `group` | Who handled it | Assignee, Assigned to, Agent; Group, Assignment group, Team |
| `requester`, `organization` | Who asked | Requester, Reporter, Caller, Contact; Organization, Company |
| `satisfaction` | Survey result | Satisfaction Score, CSAT, Rating, 满意度 |
| `sla_met` | SLA outcome per ticket | Made SLA, Resolution status, SLA breached (inverted) |
| `reopen_count` | Times reopened | Reopen count |
| `tags` | Free labels | Tags, Labels |

## Platform notes

- **Jira Service Management:** "Resolution" is an outcome code (Done, Won't Do, Duplicate), not resolution text; map it only if the user wants outcome codes, and use comments for resolution text. Dates often look like `03/Mar/26 2:15 PM`. Multi-value fields (Component/s, Labels) may arrive as several columns with the same name.
- **Zendesk:** "Type" is coarse (question, incident, problem, task); real categories usually live in a custom field or in Tags. "Via" is the channel. "Satisfaction Score" uses words such as "Good, I'm satisfied" and "Offered"; "Offered" and "Unoffered" mean no rating.
- **Freshdesk:** "Source" is the channel. "Resolution status" and "First response status" hold SLA outcomes ("Within SLA", "SLA Violated").
- **ServiceNow:** "Number" is the ID, "Opened" the creation time, "Caller" the requester, "Close notes" the resolution, "Made SLA" the SLA outcome. Priorities look like "2 - High".
- **In-house exports:** expect title rows above the header, merged cells, Chinese headers, dates as text or Excel serial numbers, and summary rows at the bottom.

## Value checks

The profiler accepts a date, score, flag or number column only when at least 60% of its non-empty values parse. Still check by hand:

- IDs keep leading zeros and are unique; duplicates may be real repeat rows or export artifacts.
- Timestamps share one timezone; ambiguous dates such as `03/04/2026` need `--dayfirst` when the source is day-first.
- Resolved time is not earlier than created time.
- Status values that mean closed or resolved in the user's system (the analyzer recognises common English and Chinese words; add others to the mapping notes).
- Summary, subtotal and note rows are not tickets.

## When fields are missing

| Missing | Effect | Fallback |
|---|---|---|
| `category`, `product` | No Pareto by category | Build a taxonomy from `subject`/`description` |
| `resolved_at` | No calculated resolution time or time-based SLA | Check exported SLA flags separately. Use status for backlog |
| `priority` and `sla_met` | No SLA compliance | Skip compliance unless a verified priority and target can be supplied or a separate documented calculation is authorized |
| `requester` | No repeat-contact analysis | If useful, report organization-level demand separately. It cannot establish individual repeats |
| `satisfaction` | No CSAT | Use reopen rate and repeat contacts as quality signals |
| `description`, `resolution` | Weak root-cause and knowledge-base work | Read tickets in the source system, or ask for a richer export |

Multiple files with different columns: discover each one, map them to the same canonical fields, and analyze them separately or after the user confirms they can be combined.
