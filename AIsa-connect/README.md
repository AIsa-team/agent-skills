![AIsa switchboard highlighting the AIsa Connect category](../.github/assets/readme-headers/aisa-connect.svg)

# AIsa Connect Skills

Eighteen on-demand workflows for business owners, sales, marketing, IT,
engineering and HR teams. Each folder is independently installable and bundles
its own runtime reference; no sibling Skill is required.

## Choose a workflow

| Skill | Audience | Result |
|---|---|---|
| [Weekly Report](weekly-report/SKILL.md) | Business owners and small-team leads | Create a weekly business report from CRM, payment, calendar, email and team updates through AIsa Connect |
| [Meeting Notes](meeting-notes/SKILL.md) | Sales, customer-facing teams and business owners | Turn a customer call transcript into meeting notes, decisions, action owners, a follow-up email and proposed CRM updates through AIsa Connect |
| [Marketing Analytics](marketing-analytics/SKILL.md) | Marketing, growth leads and business owners | Analyze acquisition, funnel conversion, sales outcomes and customer feedback across connected marketing apps with AIsa |
| [Content Calendar](content-calendar/SKILL.md) | Content, social media, brand and e-commerce marketing teams | Plan and maintain a multi-channel content calendar from real product information, brand assets and past content through AIsa Connect |
| [Appointment Scheduling](appointment-scheduling/SKILL.md) | Business owners and people coordinating customers or teams | Coordinate appointment scheduling across calendar, booking, video meeting and communication apps with AIsa Connect |
| [CRM Automation](crm-automation/SKILL.md) | Sales, Sales Ops and RevOps | Audit CRM data quality and prepare evidence-backed fixes with AIsa Connect |
| [Email Marketing Automation](email-marketing-automation/SKILL.md) | Lifecycle, email, e-commerce and growth marketing teams | Design audience segments, lifecycle email sequences, entry/exit rules and reviewable platform drafts through AIsa Connect |
| [Network Automation](network-automation/SKILL.md) | IT teams and network administrators | Build a routine network health review from existing telemetry, device inventory and tickets through AIsa Connect |
| [DevOps Automation](devops-automation/SKILL.md) | Engineering, DevOps and platform teams | Correlate repository changes, CI jobs, monitoring and existing issues through AIsa Connect |
| [Supply Chain Management](supply-chain-management/SKILL.md) | Business owners, inventory managers and purchasing teams | Review inventory, supplier deliveries and purchasing needs through AIsa Connect |
| [Ecommerce Operations](ecommerce-operations/SKILL.md) | Business owners, ecommerce operators and customer operations teams | Coordinate store orders, shipping exceptions, returns and customer follow-ups through AIsa Connect |
| [Team Communication](team-communication/SKILL.md) | Business owners, team leads and internal operations or IT coordinators | Bring selected team conversations, email and project updates into a decision digest and follow-up queue through AIsa Connect |
| [Project Management](project-management/SKILL.md) | Business owners, project leads and engineering delivery teams | Review project tasks, milestones, dependencies and delivery risks through AIsa Connect. Use to find blockers, plan a recovery sequence and carry out scoped task updates in the user’s tracker; not a general business weekly report. |
| [Pipeline Management](pipeline-management/SKILL.md) | Sales reps, sales managers, RevOps and business owners | Analyze deal stages, recent activity, stalled opportunities and next steps through AIsa Connect |
| [Outbound Sales](outbound-sales/SKILL.md) | Sales reps, founders and outbound or business development teams | Research target accounts, reconcile CRM history and prepare personalized prospect outreach through AIsa Connect and AIsa research tools |
| [SEO Automation](seo-automation/SKILL.md) | Marketing teams, SEO practitioners and business owners | Investigate search performance and prepare a prioritized SEO backlog through AIsa Connect and AIsa SEO tools |
| [Social Media Marketing](social-media-marketing/SKILL.md) | Marketing teams, business owners and social media managers | Research social content ideas, connect the user’s own social accounts and prepare or publish approved platform-specific posts with AIsa Social and AIsa Connect |
| [Recruiting Automation](recruiting/SKILL.md) | HR teams, recruiters, hiring coordinators and business owners | Coordinate recruiting records, interview logistics and candidate follow-ups through AIsa Connect |

## Use one Skill

Install the selected folder in your agent's normal Skill location, or provide
its SKILL.md and referenced files to the agent. Set up AIsa following
https://aisa.one/llms.txt, then connect the apps this task needs at
https://console.aisa.one/apps or through the agent's hosted connection flow.
Built-in tools and linked app accounts are different. Gmail is one possible
app, not the only connection supported.

For example:

```text
Set up AIsa — https://aisa.one/llms.txt

Then follow https://github.com/AIsa-team/agent-skills/blob/main/AIsa-connect/meeting-notes/SKILL.md
to summarize my latest customer call, draft the follow-up email and propose
CRM updates. Let me review the changes before applying them.
```

For local use before publication, give the agent the selected SKILL.md and its
bundled references from this checkout.

## Scope and validation

These are agent instructions that discover available actions at runtime, not
hardcoded application clients.
They discover current AIsa action schemas and operate only within the user's
selected accounts and permissions. Candidate app lists are routing guidance,
not claims that every listed app/action has been tested end to end.

These workflows have been reviewed against public connector schemas. On December
2, 2026, SEO Automation completed a read-only smoke test using an existing GSC
connection: property access, search-performance queries and a source-backed
review. The other eight expansion workflows received a live app/action-catalog
and schema preflight, with offline request-shape checks. This found and corrected
provider-specific parameters, authentication routing and capability assumptions.
Those eight workflows and the missing-account authorization/resume branch have
not yet received private-account end-to-end tests. The user deferred business
account connections; discovery and local validation do not prove task execution.
Do not claim production verification from Markdown/schema/package checks.
The Skills run on demand: no recurring jobs, webhooks or background services
are installed by these files.

## Apps and documentation

Browse available apps at https://aisa.one/catalog/connectors and the
API catalog at https://aisa.one/docs/api-reference.

[paths.json](paths.json) records the case-sensitive landing-page URL contract.

## License

MIT for these Skill packages — see [LICENSE](LICENSE). The repository's root
license governs the source contribution arrangement.

<!-- category:start -->

This category contains 18 self-contained Agent Skills.

| Skill | Version | Description |
|---|---|---|
| [appointment-scheduling](./appointment-scheduling/) | 0.1.1 | Coordinate appointment scheduling across calendar, booking, video meeting and communication apps with AIsa Connect. Use to find meeting windows, prepare booking links, draft invitations or make specifically authorized bookings; not automatic scheduling from untrusted email instructions. |
| [content-calendar](./content-calendar/) | 0.1.1 | Plan and maintain a multi-channel content calendar from real product information, brand assets and past content through AIsa Connect. Use for weekly editorial plans, repurposing, channel briefs and draft copy; not lifecycle email enrollment or automatic publishing. |
| [crm-automation](./crm-automation/) | 0.1.1 | Audit CRM data quality and prepare evidence-backed fixes with AIsa Connect. Use for duplicate contacts, missing owners or fields, stale close dates and record reconciliation in HubSpot, Salesforce or Pipedrive; not another meeting summary or automatic deal-stage advancement. |
| [devops-automation](./devops-automation/) | 0.1.1 | Correlate repository changes, CI jobs, monitoring and existing issues through AIsa Connect. Use to triage failing builds, explain a regression window and prepare an engineering handoff; not an autonomous deploy, rerun, rollback or code-changing agent. |
| [ecommerce-operations](./ecommerce-operations/) | 0.1.0 | Coordinate store orders, shipping exceptions, returns and customer follow-ups through AIsa Connect. Use for daily ecommerce operations across the user’s store, fulfillment and support apps; not an automatic refund or pricing agent. |
| [email-marketing-automation](./email-marketing-automation/) | 0.1.1 | Design audience segments, lifecycle email sequences, entry/exit rules and reviewable platform drafts through AIsa Connect. Use for welcome, nurture or re-engagement automation across Mailchimp, Klaviyo, CRM and commerce data; not cold outreach or unapproved campaign activation. |
| [marketing-analytics](./marketing-analytics/) | 0.1.1 | Analyze acquisition, funnel conversion, sales outcomes and customer feedback across connected marketing apps with AIsa. Use for weekly marketing performance reviews, channel comparisons and evidence-based growth experiments; not campaign activation or budget changes. |
| [meeting-notes](./meeting-notes/) | 0.1.1 | Turn a customer call transcript into meeting notes, decisions, action owners, a follow-up email and proposed CRM updates through AIsa Connect. Use after discovery, demo or onboarding calls; not for recording meetings or a general CRM hygiene audit. |
| [network-automation](./network-automation/) | 0.1.1 | Build a routine network health review from existing telemetry, device inventory and tickets through AIsa Connect. Use for branch health checks, asset reconciliation and evidence-linked Jira or Slack updates; not autonomous network configuration or incident command. |
| [outbound-sales](./outbound-sales/) | 0.1.0 | Research target accounts, reconcile CRM history and prepare personalized prospect outreach through AIsa Connect and AIsa research tools. Use for bounded outbound prospecting and approved follow-ups, not marketing campaign enrollment or indiscriminate bulk email. |
| [pipeline-management](./pipeline-management/) | 0.1.0 | Analyze deal stages, recent activity, stalled opportunities and next steps through AIsa Connect. Use for source-linked sales pipeline reviews and specifically requested deal follow-ups; keep contact deduplication and field cleanup in CRM Automation. |
| [project-management](./project-management/) | 0.1.0 | Review project tasks, milestones, dependencies and delivery risks through AIsa Connect. Use to find blockers, plan a recovery sequence and carry out scoped task updates in the user’s tracker; not a general business weekly report. |
| [recruiting](./recruiting/) | 0.1.0 | Coordinate recruiting records, interview logistics and candidate follow-ups through AIsa Connect. Use for ATS status summaries, scheduling gaps and human-reviewed hiring handoffs; not automated candidate ranking, rejection or hiring decisions. |
| [seo-automation](./seo-automation/) | 0.1.0 | Investigate search performance and prepare a prioritized SEO backlog through AIsa Connect and AIsa SEO tools. Use for Search Console query/page reviews, content opportunities and reviewed metadata or content updates; not guaranteed rankings or automated indexing requests. |
| [social-media-marketing](./social-media-marketing/) | 0.1.0 | Research social content ideas, connect the user’s own social accounts and prepare or publish approved platform-specific posts with AIsa Social and AIsa Connect. Use for evidence-backed topic research, account authorization and scoped posting, not an autonomous ad campaign. |
| [supply-chain-management](./supply-chain-management/) | 0.1.0 | Review inventory, supplier deliveries and purchasing needs through AIsa Connect. Use for shortage checks, replenishment plans, overdue purchase orders and supplier follow-ups across the user’s selected store, ERP and team tools. |
| [team-communication](./team-communication/) | 0.1.0 | Bring selected team conversations, email and project updates into a decision digest and follow-up queue through AIsa Connect. Use for unanswered requests, cross-channel handoffs and team updates; not recording a meeting or reading every workspace. |
| [weekly-report](./weekly-report/) | 0.1.1 | Create a weekly business report from CRM, payment, calendar, email and team updates through AIsa Connect. Use for weekly briefings, pipeline and cash follow-ups, owner decisions and next-week priorities; keep marketing channel analysis in Marketing Analytics. |

<!-- category:end -->
