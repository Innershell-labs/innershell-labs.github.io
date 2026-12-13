---
title: "A Security Control Is Not Real Until It Can Be Operated"
description: "A framework for evaluating security controls through coverage, operational evidence, failure and recovery, and the risk that remains."
topic: Security Engineering
publication_type: Technical Framework
permalink: /2026/07/22/A_Security_Control_Is_Not_Real_Until_It_Can_Be_Operated.html
last_modified_at: 2026-12-13
redirect_from:
  - /2026/07/22/Un_Control_de_Seguridad_No_Es_Real_Hasta_Que_Pueda_Operarse.html
---

Imagine a company reporting 98% endpoint detection and response (EDR) deployment. The figure could be entirely accurate. I would still want to know which machines make up the remaining 2%, whether the installed agents can enforce the expected policy, and what happens when an agent stops reporting. If the missing machines include the systems used to administer the rest of the environment, the deployment figure tells us very little about the remaining attack paths.

There is nothing wrong with measuring deployment. The problem is treating it as evidence for a different claim: that the organization can prevent, detect or contain a particular threat. A detection rule can be correctly written and receive incomplete telemetry. A patching process can meet its SLA while leaving an exposed production service vulnerable. A control can reduce risk in some circumstances and offer substantially less protection in others.

In an offensive assessment, I want to understand which of those circumstances made the difference. In an architecture review, I want to know whether the same problem will return after a change in the environment. Both questions require looking at the control as something that has to be operated, rather than only at the technology implementing it.

The argument here is not that a partially implemented control has no value. It is that we should be precise about the protection we are prepared to rely on. The following model connects a security objective with its operational dependencies, the evidence supporting it and the decisions that follow when the evidence is insufficient.

## Start with the outcome you need

A useful control description should make it possible for an engineer to design a test and for a risk owner to understand what remains exposed. “Deploy EDR” describes an activity. “Detect unauthorized execution on privileged administration endpoints and contain the affected host before it can be used to reach critical infrastructure” describes a possible outcome. It still needs a defined threat scenario, a scope and a measurable response requirement, but it gives the team a starting point.

The distinction also prevents us from asking a control to do something outside its purpose. A preventive mechanism can block an operation; a detective mechanism can produce evidence of suspicious behavior; a response capability can limit subsequent damage. Each may contribute to the same objective, but an alert alone does not establish that an attack was contained. I would evaluate the individual control against its own purpose and then evaluate the combined capability against the loss scenario.

### Define an operating contract

I find it useful to capture the expected behavior as an operating contract: a concise agreement about what the control protects, how it works, what evidence is required and how the organization handles departures from normal operation. The term is a practical organizing device, not a formal standard or a new compliance framework. The detail should be proportional to the consequence of losing the control.

| Dimension | What the contract should establish |
| --- | --- |
| Objective and threat | The asset, security property or loss scenario, and the outcome expected from the control. |
| Scope and enforcement | Relevant resources, identities and paths; where decisions take effect; dependencies and exclusions. |
| Operational health | How policy is distributed, how failures or stale data become visible, and what limits are acceptable. |
| Ownership and exceptions | Who can maintain or change the control, approve temporary deviations and escalate unresolved risk. |
| Failure and recovery | What may continue during degradation, what must stop, and how restoration is verified. |
| Evidence and review | Acceptance criteria, test scope, evidence freshness and changes that trigger reassessment. |

The same approach can be applied to an endpoint prevention policy, an IAM guardrail, a backup control or a detection pipeline. Some controls have no distinct policy decision point; others depend heavily on human intervention. The operating contract should describe the mechanism that actually exists rather than force every control into a single technical architecture.

## A detection rule is only one part of the capability

Consider a hypothetical cloud environment in which the SOC monitors unexpected creation of long-lived access credentials for privileged identities. The organization wants to identify suspicious activity and contain the affected identity within 15 minutes of the triggering event. That target is illustrative, not a universal recommendation or a measured result.

The analytic may correctly identify the activity in a test account, yet production coverage depends on other systems: cloud audit logging, event forwarding, parsing, enrichment, the detection engine, alert routing and the response mechanism. The analytic itself can meet its requirement while the end-to-end capability fails to meet the containment objective.

### Measure the complete response interval

Suppose an event occurs at 10:00, becomes available to the SIEM at 10:09, generates an alert at 10:11 and results in containment at 10:19. The detection engine took two minutes from ingestion to alert generation, but the organization took 19 minutes from activity to containment. Reporting only the two-minute detection interval would hide the missed objective. These times describe a constructed example, not telemetry collected from a real environment.

I would establish how each timestamp is captured, including source-event time, arrival, alert creation, acknowledgement and verified containment. Clock skew, retries and late arrivals can distort the intervals. Containment also needs a meaningful end condition: issuing a response command is not necessarily the same as confirming that the affected credential or session can no longer perform the relevant privileged operation.

To operate that capability, the SOC needs a dependable telemetry contract with the platform team. It should establish the accounts and event types covered, required fields, expected delivery latency, handling of schema changes and missing data, and escalation when collection falls outside those limits. The response team also needs sufficient authority to act on the affected identity, with a defined path for decisions that could disrupt production.

This changes the remediation decision. Improving the query will not resolve delayed forwarding; increasing analyst staffing will not recover events that were never collected. If an alert reaches the wrong queue because its ownership data is stale, the relevant fix belongs at the enrichment or routing boundary. A control owner needs to see those dependencies even when other teams operate them.

### Coverage is a separate question

Two shorter examples illustrate why a healthy mechanism should not be mistaken for a healthy capability. An application allowlisting engine may correctly enforce its current policy while a broad development exception permits activity the security objective was supposed to restrict. A patch management platform may achieve a high SLA-compliance rate while the remaining vulnerable assets include externally reachable services that support critical operations.

These are different failure modes. The first may require narrower policy semantics, explicit exception review and a validation of the actual execution property. The second requires exposure-aware prioritization and evidence that compensating controls genuinely protect the unpatched services. Neither problem is necessarily solved by deploying more agents or increasing the percentage shown on a dashboard.

## Measure what the evidence supports

I would keep the main evidence dimensions separate. Deployment describes whether a mechanism is present. Coverage describes which parts of the relevant risk surface it reaches. Health describes whether it can currently perform its function. Policy integrity concerns whether the configured behavior matches the intended property. Efficacy concerns the outcome of relevant tests. Recovery and operational friction describe whether that protection can be sustained. Residual risk describes what remains possible given the evidence and its limitations.

Each answers a different question. A control that passes functional tests can still have incomplete coverage. A healthy endpoint agent can be enforcing an insufficient policy. Good coverage and a recent test may justify confidence in a particular scenario, but neither establishes a general probability of stopping attacks.

### Use a denominator that represents the risk

Consider another illustrative environment with 100 production cloud accounts. Ninety have verified audit-event delivery, five are known to lack the required collection and five have no reliable recent evidence. Reporting coverage as 90 out of 95 would silently exclude the unknown accounts. Reporting 90% verified coverage, 5% known gaps and 5% unknown is more useful, provided the inventory of 100 accounts is itself reasonably complete.

Even that breakdown can hide concentration risk. The five uncovered accounts might contain workloads with little access to sensitive resources, or they might host the identity and deployment infrastructure for the entire platform. I would report coverage by relevant exposure and criticality, including privileged paths and shared dependencies. If weights are used to produce an aggregate coverage figure, their basis must be documented; an arbitrary weighting scheme does not turn coverage into a quantitative estimate of risk reduction.

Detection efficacy requires equal care. A result of 8 successful detections in 10 selected adversarial test cases describes the test set, conditions and acceptance criteria. It does not establish an 80% likelihood of detecting a future intrusion. Track the cases individually, including legitimate actions that should remain possible, alert noise and what happened after detection.

For operational reporting, include the evidence timestamp, tested policy or software version, relevant scope and excluded or unknown populations. A previously passing test can become stale after a platform change. Similarly, a missing heartbeat is not evidence of healthy enforcement. It should be represented as degraded or unknown until there is sufficient evidence to make a more specific determination.

## Controls can drift without changing configuration

Configuration drift is relatively easy to describe: a deployed setting diverges from its approved baseline. Control drift is broader. I use the term for changes in the environment or threat assumptions that weaken the intended protection even when the mechanism remains configured exactly as approved.

Return to the cloud detection example. Assume the logging configuration is unchanged and all enrolled accounts continue to report normally. A new production account is created outside the onboarding process. The SIEM can remain healthy and every existing configuration check can pass, even though the organization has lost coverage of part of its current production environment. Nothing in the old policy needed to change for the assurance claim to become incomplete.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/security-control-operability/cloud-audit-coverage-drift.png' | relative_url }}" alt="Two rows contrast disabling logging in an enrolled account with creating a new production account outside an unchanged collection policy. Both produce missing audit coverage." width="1550" height="650" loading="lazy">
  <figcaption>Figure 1. Two illustrative failure paths: configuration drift changes the approved setting; control drift can follow a change in the protected environment while the original setting remains intact.</figcaption>
</figure>

This matters whenever security mechanisms are assessed independently of the systems they protect. A new integration may introduce a route around an existing network restriction. An application release may change the event schema consumed by a detection. A recovery procedure may begin relying on a service that shares the same failure domain as the protected system. Configuration compliance alone cannot establish whether the original security objective still holds.

Continuous monitoring should therefore use independently maintained sources of scope, as well as signals from the control itself. For the cloud example, reconcile the authoritative account inventory against the telemetry inventory and investigate mismatches. Use test events to check the ingestion path and reassess the analytic when event semantics or permissions change. The appropriate frequency depends on how quickly the environment can change and how long the organization can tolerate undetected loss of coverage. This is consistent with the emphasis on ongoing control visibility in [NIST SP 800-137](https://csrc.nist.gov/pubs/sp/800/137/final).

### Treat exceptions as part of the effective policy

An approved exception may be entirely justified, especially in production systems with safety, compatibility or continuity requirements. But its presence changes what the organization can claim about the control. If a specific system is excluded from prevention, the effective policy for that system is different from the documented default.

I would record the affected assets and operations, the newly viable loss scenario, the reason for the deviation, the compensating measures and the people responsible for reviewing it. A temporary exception should have an expiration or a clear review trigger; a permanent exception should be explicitly modeled as part of the intended policy, with its residual risk accepted at the appropriate level. Whether compensating measures exist is less important than whether they work for the specific exposure.

This is also why ownership cannot stop at the product administrator. Someone must be able to coordinate changes across the control’s dependencies and escalate risk when the security objective cannot be met. The engineering owner can own the capability without personally accepting all the business risk; the latter belongs to an appropriately authorized risk owner.

## Design for failure and recovery

A control can introduce its own availability and operational risks. If a network dependency fails, the choice between allowing and denying activity should follow the security and continuity requirements of the affected operation. Some operations must fail closed; others can continue under a bounded degraded mode with explicit restrictions. Neither choice is inherently correct for every environment.

In the cloud detection example, losing the forwarding pipeline does not necessarily justify shutting down every workload. It does mean that the affected scope can no longer be treated as fully monitored. Operators should know which accounts are blind, how long the blind interval has lasted and whether an alternative source or temporary restriction can reduce exposure. High-risk administrative changes may warrant additional safeguards during the outage, while essential business operations can continue if the remaining risk is acceptable.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/security-control-operability/cloud-audit-pipeline-recovery.png' | relative_url }}" alt="Four states: normal, degraded, recovery, verified normal. A failed recovery check loops back to degraded, maintaining compensating measures." width="1550" height="670" loading="lazy">
  <figcaption>Figure 2. An illustrative recovery sequence for the cloud audit pipeline. Restoring the dependency starts recovery; verifying telemetry and response is what supports returning to normal operation.</figcaption>
</figure>

The recovery check should distinguish a working connection from a restored security capability. In this example, verify that new events arrive within the required interval, confirm the detection and response path with an approved test, and reconcile the backlog where available. If events were lost rather than delayed, record the blind interval explicitly. Restarting the forwarder does not reconstruct missing evidence.

Rollback deserves the same attention. A policy change that causes unacceptable operational disruption may need to be reversed, but the previous policy could reopen a known exposure. Staged deployment, a restricted operating mode or temporary compensating controls can be preferable to an unmanaged bypass. The decision depends on the affected security property, service criticality and available alternatives. Recovery ends when those conditions have been verified, not when the incident ticket is closed.

## What I would validate before relying on a control

A useful assessment begins with an agreed objective and scope. Reviewing architecture, configuration and operational documentation can establish whether the control has been designed and implemented as intended. Interviews can reveal undocumented dependencies or ownership conflicts. Functional and adversarial testing can then challenge the behavior that the design claims to provide. These forms of evidence complement each other; [NIST SP 800-53A Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) provides established assessment procedures that can be tailored to the relevant controls.

For a high-impact capability, I would exercise both expected and unexpected operating conditions, with authorization and appropriate safety constraints. Testing a detection pipeline only when all dependencies are healthy leaves the most important failure assumptions untouched. Testing a prevention mechanism only against prohibited actions also leaves its effect on legitimate business activity unknown.

| Review condition | Evidence or decision required |
| --- | --- |
| Design and baseline | Map the loss scenario to actual enforcement, dependencies, scope and approved configuration. |
| Functional behavior | Show that required legitimate activity works and that defined negative cases are blocked, detected or otherwise handled as intended. |
| Adversarial challenge | Exercise representative threat scenarios in an authorized environment and identify which control changed the outcome, if any. |
| Missing or degraded dependency | Verify that the loss of coverage becomes visible, escalation occurs and the agreed restricted behavior is maintained. |
| Recovery and regression | Verify restoration end to end, including critical exceptions, and repeat relevant tests after material changes. |

In a red team exercise, I would connect the observed result to the control that was expected to interrupt the scenario. Was the action prevented? If it was allowed, did the activity produce the necessary telemetry? Did the SOC recognize it and act within the required time? Was containment verified? The point is to locate the first failed assumption and any downstream compensating controls, not to declare the entire security program ineffective because one attack path was viable.

Passing a set of tests is evidence for the tested conditions and version. It does not establish that the control will withstand every future adversarial technique or dependency failure. The strongest assurance comes from combining a sound design, operational evidence and tests that target its material assumptions, then reassessing those assumptions when they change.

### Make the result useful for the risk owner

The practical output I want from this assessment is a decision that engineering and management can act on. It should state the protection observed, the limits of that evidence, the remaining exposure and the action needed. A maturity score or a single green status can obscure those details; a system can be well managed in general and still fail a critical requirement.

For example, a concise assessment record for the hypothetical cloud capability might read as follows. The numbers below are illustrative and reuse the preceding examples; they are not results of an executed exercise.

| Assessment field | Illustrative record |
| --- | --- |
| Objective | Identify suspicious privileged credential creation and verify containment within 15 minutes of the triggering event. |
| Observed scope | 90 of 100 known production accounts have verified event delivery; 5 are known gaps and 5 are unknown. Inventory completeness remains an assumption. |
| Test outcome | One constructed end-to-end case reaches verified containment in 19 minutes. The 15-minute objective is not met in this case. |
| Remaining exposure | Unmonitored accounts and delayed response may allow privileged activity to continue. Impact depends on affected identities and account criticality. |
| Decision and follow-up | Prioritize high-impact collection gaps; investigate forwarding latency and response delays. Assign corrective actions and a retest deadline. Escalate any interim risk for explicit acceptance. |

That record is more actionable than a statement that the detection is deployed or a numerical maturity score. It makes clear what needs investigation, which teams need to act, and what evidence would support a different conclusion. A follow-up assessment should test the specific failure condition rather than merely verify that the original remediation ticket has been closed.

I would apply the same reasoning when deciding whether to buy another product, widen deployment or invest in engineering. Sometimes the missing capability is an additional mechanism. Sometimes it is better coverage of the existing one, a narrower policy, more dependable telemetry, or a recovery process that people can actually execute. The useful security decision depends on knowing which of those problems the organization has.

The next time a critical control is reported as healthy, ask its owner to describe one material scenario it is expected to change and the evidence that it does so today. If the answer exposes an unknown dependency, an untested exception or a recovery assumption, there is a concrete engineering problem to work on. That is a much better starting point for improving security posture than adding another green indicator to the dashboard.
