# HSMART Ecosystem Economics & Sustainability Model

**Document ID:** HSMART-ECON-001  
**Version:** 0.1.0  
**Status:** PROPOSED — draft on a dedicated remediation branch; not merged, ratified, operational, or independently accepted.  
**Date:** 2026-12-29 (Asia/Makassar)  
**Owner:** HSMART economics and platform architecture domain  
**Scope:** EDCI-13-001, EDCI-13-002, EDCI-13-003, EDCI-13-004, EDCI-13-005, and EDCI-13-007.  
**Authority boundary:** This document proposes the shared economic measurement contract. It does not create an accounting ledger, replace provider invoices, create a second HSO Action Ledger, or claim that HSMART/HSO has production spend, customers, revenue, or measured ROI.

## 1. Purpose and governing rules

This model establishes one traceable method for classifying, attributing, measuring, and evaluating the lifecycle economics of HSMART–HSO capabilities and supporting infrastructure.

The model separates five evidence classes:

1. **Actual:** reconciled provider invoice, payroll/time record, payment, metering record, incident record, or other source-owned observation.
2. **Committed:** contract, subscription, reserved capacity, or approved purchase order that creates a future obligation.
3. **Forecast:** scenario calculation using stated assumptions and a defined horizon.
4. **Hypothesis:** expected benefit, expected demand, or proposed design value not yet measured.
5. **Unknown:** missing, inaccessible, unallocated, or insufficiently reliable evidence.

Actual, committed, forecast, hypothesis, and unknown values MUST NOT be combined without an explicit label and reconciliation rule. Missing data MUST NOT be silently treated as zero.

### 1.1 Non-negotiable accounting controls

- Every monetary amount carries a currency, source, period, owner, cost center, and evidence reference.
- Every non-monetary driver carries a unit, measurement window, source, and collection method.
- Direct costs are assigned once. Shared costs use an explicit allocation driver. The same amount MUST NOT be charged as both direct and allocated cost.
- Cash cost, non-cash allocation, opportunity cost, and risk exposure are reported separately.
- Estimates MUST show their assumptions, range, confidence, and sensitivity. An estimate is never relabelled as actual.
- Provider invoices and statements remain authoritative for amounts billed by that provider. HSMART defines classification and allocation; it does not rewrite provider billing evidence.
- HSO remains the owner of Action orchestration and execution records. HSO execution telemetry may supply attribution drivers, but this document does not create a second Action Ledger or make HSMART the owner of HSO operational events.
- HSAR remains the identity/anatomy reference. A capability's stable identity and lifecycle are obtained from the relevant registry, not inferred from a cost label.
- CEKES is an evidence and traceability projection, not the accounting source of truth.
- No production cost, utilization, revenue, savings, or ROI value is asserted by this draft.

## 2. Canonical cost-center taxonomy (EDCI-13-001)

A cost center identifies the economic responsibility to which a cost or benefit is attributed. A cost center is not itself a vendor, system, repository, or payment account.

| Cost-center ID | Cost center | Included categories | Typical attribution key |
|---|---|---|---|
| CC-PLATFORM | Platform foundation | Shared control-plane, registry, gateway, common platform services | platform, environment, period |
| CC-RUNTIME | Runtime substrate | Compute, memory, GPU, worker, container/sandbox capacity | runtime ID, resource class, time window |
| CC-EXECUTION | Capability execution | Per-action or per-job execution cost | action ID, capability ID, outcome |
| CC-DATA | Data and persistence | Database, object storage, backup, retention, transfer | datastore, tenant, GB-month, query volume |
| CC-MODEL-API | Model and external API | Token, request, inference, embedding, API fees | provider, model, tenant, capability |
| CC-OBSERVABILITY | Observability and evidence | Logs, traces, metrics, scans, artifact storage | telemetry service, retention, volume |
| CC-SECURITY | Security and assurance | Scanning, signing, verification, incident response | control, scan, artifact, incident |
| CC-ENGINEERING | Engineering and evolution | Build, test, migration, integration, product engineering | work item, component, capability |
| CC-OPERATIONS | Operations and support | Routine maintenance, support, on-call, reliability work | service, incident, support case |
| CC-LICENSE | Licensing and procurement | Software, data, model, marketplace, support contracts | license, publisher, entitlement |
| CC-COMPLIANCE | Legal and compliance operations | Qualified review, audit, privacy/security obligations | jurisdiction, activity, review |
| CC-EXIT | Portability and exit | Migration, export, replacement, decommissioning, data return | provider, workload, exit plan |
| CC-RESILIENCE | Reliability and recovery | Backup, restore, redundancy, disaster recovery | service, recovery tier, test |
| CC-SUSTAINABILITY | Environmental/resource externalities | Measured energy or provider-reported emissions where available | workload, provider, period |

The taxonomy is extensible only through a versioned change that states the new category, owner, inclusion/exclusion rules, and double-counting controls. Cost-center IDs are stable; display names may evolve.

### 2.1 Required cost record

Each cost record SHOULD contain:

- `cost_record_id`, `cost_center_id`, `cost_type` (direct, shared, committed, one-time, recurring);
- `amount`, `currency`, `tax_treatment` (where known), `period_start`, `period_end`;
- `source_system`, `source_record_id`, `source_uri`, `source_revision_or_statement_date`;
- `owner_system`, `payer_or_account_owner`, `tenant_id` where relevant;
- `allocation_driver`, `allocation_formula`, `allocation_share` for shared costs;
- `evidence_class` (actual, committed, forecast, hypothesis, unknown);
- `reconciliation_state`, `confidence`, and `known_limitations`.

Personal data, credentials, payment secrets, and unnecessary customer payloads MUST NOT be copied into the shared economic record. Use opaque identifiers and access-controlled source references.

### 2.2 Direct and shared allocation

Direct cost is assigned to the uniquely attributable consumer when the source evidence supports that assignment.

Shared cost is allocated only when a measurable causal or operational driver exists. Permitted drivers include metered CPU-seconds, GB-hours, storage GB-months, API requests/tokens, job count weighted by resource class, or an explicitly approved engineering time record. Revenue share, equal split, or raw request count MUST NOT be used by default when it does not reflect consumption.

For cost pool (P), consumer (i), and measured driver (d):

`AllocatedCost(i,P) = PoolCost(P) × d(i) / Σ d(all eligible consumers)`

If the driver is unavailable or denominator is zero, retain the cost as **unallocated shared cost**. Do not manufacture an allocation percentage.

## 3. Total Cost of Ownership (EDCI-13-002)

TCO is measured for a named system, capability, workload, tenant, or provider boundary over a defined time horizon. State whether the view is cash-only or fully loaded.

`TCO(H) = DirectCash(H) + AllocatedShared(H) + LaborAndSupport(H) + LicenseAndContract(H) + SecurityAndCompliance(H) + ResilienceAndData(H) + MigrationAndExit(H) + IncidentAndFailure(H) - VerifiedCredits(H)`

The same labor or incident cost MUST appear only once. Opportunity cost is reported in a separate companion view, not added to cash TCO unless the chosen reporting convention explicitly includes it.

### 3.1 Horizon and scenario requirements

Every TCO comparison defines:

- entity and boundary being costed;
- start/end dates and horizon (monthly, annual, or multi-year);
- currency and FX source/date for any conversion;
- actual, committed, and forecast components separately;
- expected usage profile, capacity headroom, retention, service level, and support assumptions;
- migration, export, transition, dual-running, decommissioning, and vendor-exit costs;
- low/base/high scenarios and sensitivity drivers.

For multi-year comparisons, discounted and undiscounted totals may both be shown. A discount rate is an input, never an implicit constant; disclose source, rationale, date, and sensitivity. Taxes, refundable credits, commitments, unused reservations, and minimum-spend obligations are shown separately when source evidence permits.

### 3.2 Provider-neutral comparison

A provider comparison MUST use a common workload profile and equivalent scope: workload demand, availability target, geography/residency, data transfer, retention, security controls, support, and exit requirements. A nominal compute price alone is not a TCO comparison.

The source of provider charges is the provider's own invoice/usage export. The source of internal labor is the approved time/cost system. The source of execution demand and resource use is the applicable runtime/host evidence. If a required source does not exist or is inaccessible, the corresponding result is **NOT_COMPUTED**.

## 4. Capability unit economics (EDCI-13-003)

Unit economics is calculated only after defining the unit and its successful-outcome condition. Raw invocation counts are not a substitute for verified outcomes.

Required measures may include:

- **Cost per verified capability:** attributable engineering, validation, packaging, and verification cost for the capability over its development window. Report the single capability total and, where portfolio comparisons are valid, a normalized portfolio statistic.
- **Cost per execution attempt:** execution-attributable cost divided by all attempts, including failed, cancelled, and timed-out attempts.
- **Cost per successful execution:** cost attributable to the defined execution cohort divided by successful executions in that same cohort.
- **Cost per active user:** attributable period cost divided by users meeting a declared activity definition in that period.
- **Cost per published package/release:** attributable build, verification, signing, storage, and distribution cost divided by released package count.
- **Cost per successful outcome:** attributable cost divided by independently or contractually verified outcomes, with the outcome oracle and failure treatment stated.

A useful decomposition is:

`UnitCost(u) = DirectCost(u) + AllocatedSharedCost(u)`

`CostPerSuccessfulOutcome = TotalAttributableCost(cohort) / VerifiedSuccessfulOutcomes(cohort)`

The cohort, time window, capability version, tenant, and success criterion MUST match between numerator and denominator. If there are no verified successful outcomes, the ratio is undefined, not zero.

Revenue, gross margin, contribution margin, or payback MUST NOT be reported unless revenue/price, refunds, payment fees, taxes, and cost attribution are supported by authoritative transaction records. Marketplace listing, usage entitlement, or hypothetical demand is not revenue.

## 5. Utilization, efficiency, and resource budgets (EDCI-13-004)

Capacity and consumption are measured by resource class and workload boundary. At minimum, consider CPU core-seconds, RAM GB-hours or peak working set, GPU-seconds/VRAM where applicable, storage GB-months, ingress/egress bytes, API requests, model input/output tokens, concurrency, queue time, and execution duration.

For resource (r) in period (t):

`Utilization(r,t) = MeasuredConsumption(r,t) / AllocatedCapacity(r,t)`

Consumption and allocated capacity MUST use compatible units and time windows. Report average, peak, p95 (or another declared percentile), saturation duration, and rejected/throttled work where the source supports them. Do not average away bursts or failed workloads.

### 5.1 Budget contract

A resource budget records:

- resource class and unit;
- service/capability/tenant/environment scope;
- steady-state budget, burst budget, and hard maximum;
- measurement window and percentile target;
- owner, alert threshold, and exhaustion behavior;
- source of measured consumption and source revision;
- cost mapping, where an authoritative rate exists.

CPU, RAM, storage, bandwidth, model tokens, API calls, concurrency, and queue budgets are independent dimensions. A quota is a policy ceiling, not evidence of actual consumption. Low-resource device constraints and cloud capacity limits are separate profiles and MUST NOT be conflated.

Efficiency metrics SHOULD pair resource consumption with a verified output, for example CPU-seconds per successful execution or GB-hours per retained artifact. A lower utilization ratio is not automatically better if it reflects failed service, idle reserved capacity, or unmet demand.

## 6. ROI and benefit realization (EDCI-13-005)

ROI is a measured comparison between a defined intervention and a defensible baseline. The benefit ledger separates realized cash savings, avoided costs, capacity/productivity gains, quality improvements, risk reduction, and unmonetized strategic benefits.

`NetBenefit(H) = VerifiedBenefits(H) - AttributableInvestmentAndOperatingCost(H)`

`ROI(H) = NetBenefit(H) / AttributableInvestmentAndOperatingCost(H)`

If investment cost is zero or unavailable, ROI is undefined. Never divide by zero or present a percentage based on hypothetical savings.

Each benefit claim records:

- baseline period, post-change period, affected population, and intervention;
- benefit hypothesis and measurement oracle;
- counterfactual or comparison method;
- adoption and exposure, quality, rework, failure, and displacement effects;
- gross benefit, implementation cost, recurring cost, and net benefit;
- actual/forecast/hypothesis classification, uncertainty range, and confidence;
- evidence owner, provenance, review status, and potential confounders.

Time saved is not automatically cash saved. Monetize productivity only when the conversion basis is explicit and approved. Avoid double-counting the same benefit as time saved, cost avoided, and revenue gained. Correlation alone does not prove that an intervention caused a benefit.

Where an NPV or payback period is calculated, state the cash-flow schedule, horizon, discount rate, timing convention, and sensitivity. Keep qualitative benefits visible but outside the monetary ROI numerator unless a defensible conversion method has been approved.

## 7. Maintenance burden and technical-debt economics (EDCI-13-007)

Technical debt is recorded as an identified engineering liability with a source location, affected capability/system, owner, risk, and remediation option. A debt label alone is not a cost measurement.

The register SHOULD capture:

- debt item and source path/symbol at an immutable revision;
- category (architecture, dependency, security, data, testing, operational, documentation, or portability);
- principal/remediation estimate, evidence class, assumptions, and estimate range;
- recurring maintenance premium relative to an explicitly stated baseline;
- repair/rework hours and rates from approved time records;
- incident frequency and attributable incident cost;
- change lead-time or delivery delay where measured;
- risk exposure separately from realized loss;
- remediation cost, expected avoided cost, dependencies, and payback evidence.

A useful decomposition is:

`DebtCost(H) = MaintenancePremium(H) + AttributableIncidentCost(H) + VerifiedReworkCost(H) + MeasuredDelayCost(H)`

Risk exposure and hypothetical opportunity cost are reported separately unless a documented expected-loss method is used. Do not assign arbitrary interest rates or infer debt cost solely from code complexity, lint warnings, repository size, or issue count.

A remediation case compares the cost of remediation with the evidenced future maintenance and failure costs it is expected to avoid. If the baseline or time records are absent, report the debt as identified but its monetary burden as **NOT_COMPUTED**.

## 8. Source ownership, collection, and reconciliation

| Data class | Authoritative source | Economic use |
|---|---|---|
| Provider charges, credits, commitments | Provider invoice, billing export, purchase contract | Actual/committed external cost |
| Runtime consumption | Runtime/host metering at exact workload and period | Resource allocation and unit cost |
| HSO action lifecycle | HSO Action/execution evidence | Workload, attempt, outcome, duration attribution |
| Capability identity and version | Canonical capability/component registry and release artifact | Stable attribution key |
| Engineering time | Approved time/cost record owned by the responsible operator | Labor and maintenance burden |
| Incidents and support | Incident/support record owned by the service operator | Failure, recovery, and support cost |
| Revenue and refunds | Authoritative payment/accounting records, if such a service exists | Realized revenue/benefits only |
| FX and external rates | Dated, named authoritative rate source | Currency conversion |
| Knowledge/evidence links | CEKES and Atlas projections | Discovery and traceability, not monetary authority |

A source binding records: CDO ID, source role, owner system, repository or provider, exact revision, path/symbol, blob or statement digest, measurement period, source record identifier, verification date, and limitation. Multi-source CDOs have multiple bindings; a single repository field MUST NOT be overloaded with several repositories.

Source absence, unreadable billing, unmetered runtime, missing time records, or conflicting ownership leaves the affected measure **UNKNOWN / NOT_COMPUTED**. Never synthesize a value to make a dashboard appear complete.

## 9. Reporting and acceptance requirements

Every economic report includes:

1. scope, boundary, owner, version, period, and currency;
2. cost-center and allocation rules;
3. actual/committed/forecast/hypothesis/unknown split;
4. source lineage and exact revision or statement evidence;
5. formulas, units, denominator, assumptions, exclusions, and sensitivity;
6. reconciliation state, unallocated costs, and double-counting checks;
7. limitations and explicit NOT_COMPUTED fields.

This model is a framework, not a populated cost ledger. Acceptance requires source-backed inputs, tested calculation fixtures, reconciliation and duplicate-allocation controls, independent review, and the responsible domain owner's approval. A merged source document alone does not prove measured economics, runtime operation, commercial readiness, or ROI.

## 10. EDCI mapping

| EDCI Object ID | Covered obligation | Sections |
|---|---|---|
| EDCI-13-001 | Cost Model & Cost-Center Taxonomy | 1–2, 8–9 |
| EDCI-13-002 | Total Cost of Ownership & Infrastructure Economics | 1, 3, 8–9 |
| EDCI-13-003 | Capability Unit Economics | 1, 4, 8–9 |
| EDCI-13-004 | Utilization, Efficiency & Resource Budgets | 1, 5, 8–9 |
| EDCI-13-005 | ROI & Benefit Realization Model | 1, 6, 8–9 |
| EDCI-13-007 | Maintenance Burden & Technical Debt Economics | 1, 7–9 |

**Explicit exclusion:** Vibe Coding Mentor's `stack-cost-advisor` may be cited as an optional comparative method, but it is not the canonical source or the evidence basis for HSMART–HSO TCO, utilization, unit economics, ROI, or technical-debt cost.

## 11. Initial data readiness

At this document version, no provider billing export, approved labor-cost source, production runtime metering, verified commercial revenue stream, or audited benefit baseline is attached. Accordingly, all monetary outputs and measured ROI/utilization outputs remain **NOT_COMPUTED**. This is an explicit data-readiness limitation, not a value of zero and not a claim that such systems are deployed.

## 12. Change and approval boundary

This draft is proposed for HSMART main through a reviewable pull request. Until that source change is accepted and merged under the repository's governance, this branch commit is a candidate source identity only. No HSMART main, HSO source, production configuration, accounting record, provider account, or operational ledger is changed by this document.
