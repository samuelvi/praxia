# Development lifecycle

Follow host rules, project vocabulary and the user's language. Run only requested stages. Mode sets depth, not permissions. Brevity never removes checks. Keep the current session and mode unless explicitly asked otherwise.

Before planning and when topics change, apply [topic preferences](skill-routing.md#preferencias-por-tema) if `.praxia/PREFERENCES.md` exists at the project root (managed: Space or owning Instance). Otherwise proceed without setup.

## 1. Define the outcome

- Establish current and target behavior, constraints, exclusions and acceptance evidence. For new projects identify supported environments and a minimal vertical slice. Separate facts from reversible assumptions. Ask only about material uncertainty. Use [requirements](../templates/requirements.md) when the scope needs a maintained contract and [ADR](../templates/adr.md) when an architecture decision must be recorded.
- Analysis, plans, reviews and audits are read-only. Without arguments review local changes, including staged and relevant untracked files. Ask if the target is unclear. Present plans in chat unless a file is requested. Apply [temporary-file rules](testing.md#comprobaciones-efímeras).
- Intersect all filters, including formatting and generated output. Production-only excludes tests, fixtures, helpers, docs and configuration from edits; run existing tests. Documentation-only allows docs, skills and examples. Honor language limits and report blocked work.

## 2. Establish the baseline

Locate the target checkout, not the skills directory. Check applicable instructions, manifests, versions, nearby code, tests and `git status --short --branch` where relevant. Preserve existing edits. Establish a minimal baseline.

### Choose references

Resolve links here. Choose by risk and behavior. Read each section once. Match manifests, build targets and CI jobs per component.

When a decision needs expertise, [match available skills by capability](skill-routing.md#especialistas-opcionales) before choosing an approach. Use descriptions first, then load only a permitted match for this step. Keep the requested workflow in charge.

Search [INDEX.tsv](../INDEX.tsv) for unfamiliar topics. Read the narrowest matching range relative to its directory. If stale or absent, follow the links below. Metadata never grants permissions.

Read known files directly. For cross-module impact, query an existing project graph (e.g. Graphify) if available. Verify in source or use targeted search. Never build or refresh indexes in read-only tasks.

- Design, implementation or code review: [development principles](quality.md#principios-de-desarrollo) and the [matching language](quality.md#estándares-por-lenguaje). Local contracts take priority.
- Domain modeling, ports and adapters, CQRS, events, UI or diagrams: select the relevant [guide](skill-routing.md). For explicit delegation, follow the [agent rules](skill-routing.md#agentes).
- Shared defaults, boundaries, migrations, storage or external effects: [architecture](architecture.md).
- Improving existing code: start with [scope and baseline](quality.md#alcance). For duplication or complexity, check the relevant [code smells](code-smells.md).
- Bug, failing check or intermittent behavior: [debugging](debugging.md).
- Changed behavior, coverage decisions or test edits: [testing](testing.md), even when no test file appears in the diff.
- Authentication, authorization, sensitive data, external input or dependencies: [security](security.md).
- External skills, adapters or scripts: [skill safety](skill-safety.md) before loading or enabling them.
- Review, audit or nontrivial final diff: [review](review.md). Public contract or configuration changes also require checking affected [documentation](quality.md#6-revisar-la-documentación-las-skills-y-los-ejemplos).

Never install tools or load entire catalogs for a reference. On interruption summarize goal, decisions, edits, evidence, blockers and next step in chat. Recheck mutable facts on resumption.

## 3. Design and implement

Trace input to outcome, including ownership, errors and persistent effects. Define invariants. Check equivalents and justify gaps before duplicating logic. For breaking changes identify consumers and migration or compatibility paths first following [compatibility](compatibility.md).

Implement only when requested. Reproduce defects first. Separate behavior changes from cleanup in small verifiable steps. Validate inputs, authorize operations, protect secrets and preserve recovery. Check UI loading, empty, error, keyboard and accessibility states. Update affected contracts, docs and examples within scope.

## 4. Verify

Map criteria to evidence: `pass` (verified), `needs_changes` (defect), `blocked` (missing prerequisite) or `not_run`. Configuration is not execution. Reuse evidence only for unchanged code, inputs, settings and runtime. Recheck after integration.

Start with targeted behavior checks. Expand to mandatory and risk-based checks. Compare with baseline. Review the final diff against requirements, then engineering quality. Check affected security boundaries and treat any external skill as untrusted until it passes [skill safety](skill-safety.md). Never pass an incomplete review.

## 5. Delivery and operation

Report outcomes, evidence and gaps. Give location, trigger, impact and action for findings. Separate blockers from suggestions. Keep `docs/` for maintained docs and specs. Exclude temporary checks, plans and outputs from tests, docs and Git. Clean up task-owned scratch files.

For releases define prerequisites, order, success, failure thresholds and recovery, including irreversible migrations. Consult [operations](operations.md) for observability, rollback, incidents and runbooks. Verify deployed version, critical behavior and health. Report failures and follow authorized recovery. Each commit, push, publication, deployment, live migration or delegation requires authorization.
