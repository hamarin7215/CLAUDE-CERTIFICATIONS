# CCAR-P migration and study plan — December 2026

## Source policy
Use the [December 7 official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf), effective 2026-12-07, v1.1. The November guide shares its version number. Track effective date, not version alone. Consult current Claude API, Claude Code, Agent SDK, Managed Agents and MCP documentation for implementation claims. Distinguish exam scope from live feature availability.

## Migration checklist
- [x] Update Professional README with current blueprint and exam format.
- [x] Sync complete upstream tree; current and November PDFs in `architect-professional/`, July PDF in `custom-study/archive/`. Direct official binary comparison remains pending.
- [x] Create 39-skill [objective index](objectives-2026-12.md) mapped to labs.
- [ ] Map every existing practice item to the current skill and independently verify each answer.
- [x] Use synced upstream notes, cheat sheet, practice and three short mocks; item-by-item validation pending.
- [x] Add [hands-on curriculum](hands-on.md), local reliability lab, and [seven-item diagnostic](diagnostic-2026-12.md).
- [ ] Complete item-by-item review and full mock.
- [ ] Independently audit synced root question-bank.json, flashcards.tsv, guide, README, generated PDFs and command templates for stale Professional facts; sync alone does not validate individual items.
- [ ] Verify Japanese terminology against an edition explicitly effective December 7; do not assume November translation is current.
- [ ] Rebuild full practice exam: 70 items, 120 minutes, current domain weights. Independently verify every answer; no score equivalence claims.
- [ ] Verify links, consistency and source dates before merging.

## Proposed 80-hour plan (not official)
8 weeks x 10 hours, adjustable after diagnostics.
1. Parallel calls, task decomposition, delegation, subagent setup and diagnosis.
2. Orchestrator/worker patterns and runtime/deployment trade-offs.
3. MCP scopes, authentication, structured outputs, CLI and permissions.
4. Official prep courses and architecture review.
5. Enterprise retrieval, reliability, idempotency and observability.
6. Evaluation, human-calibrated judges, regression tests and performance.
7. Governance, injection defenses, approval boundaries, ADR and handoff.
8. Timed scenario mocks and targeted review.

Use synthetic Linux/DB incident data only. Build a small read-only incident investigation agent, compare sequential and parallel execution, introduce configuration faults, validate structured output, test retries and evaluate results; never connect to real production data. Add deterministic authorization and approval for side effects. Suggested time split: hands-on 32h, sources 24h, difficult practice 16h, review 8h.

## Item quality
Use long realistic scenarios, conflicting constraints and actual configuration/code/log/trace artifacts. At least two plausible alternatives where possible; explain why each fails a specific constraint. Verify exact identifiers, scope and behavior using current official documentation; do not invent options. Include source URL and section plus current objective in answer key, not in the question. Track confidence separately from correctness. No reproduction of confidential live exam questions.

## Study records
Personal scores, detailed score reports and personal learning logs belong in private storage, not this public repository. Track weak objectives and repeat with changed scenarios before marking resolved. Batch updates after ten items, mock completion or session completion.
