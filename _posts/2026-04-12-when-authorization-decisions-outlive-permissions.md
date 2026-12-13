---
title: "When Authorization Decisions Outlive Permissions"
description: "How stale permissions in tokens, replicas, and caches can outlive revocation, and how to define and test a revocation deadline."
topic: Application Security
publication_type: Technical Analysis
permalink: /2026/04/12/when-authorization-decisions-outlive-permissions.html
last_modified_at: 2026-12-12
redirect_from:
  - /2026/04/12/Why_Authorization_Fails_Before_Enforcement.html
  - /2026/05/08/Why_Authorization_Fails_Before_Enforcement-ES.html
---

Consider a user who loses administrative privileges at 10:00 but still holds an access token issued at 09:55. At 10:01, a service accepts the token and allows an administrative operation. The signature is valid, the token has not expired, and the service has evaluated the role required for the operation. Every check it was designed to perform has passed.

Is that a vulnerability? It depends on what the system promised when those privileges were removed. If the change must take effect within 30 seconds, the service has already violated a security requirement. If the system explicitly tolerates stale authorization decisions for up to five minutes after a permission change, and that exposure is acceptable for the operation in question, the same behavior may be intentional.

This is something I pay particular attention to when reviewing authorization. A service can evaluate the correct role, enforce the expected policy and still make a decision using information that is no longer current. In a distributed system, the age of that information may depend on which component handles the request. That makes permission freshness a security property worth examining in its own right.

## A valid token can carry stale permissions

A signed access token can carry a subject, an audience, an expiration time and claims that a service uses to make authorization decisions. Verifying the signature, issuer, audience and expiration establishes that the token meets those validation requirements. It does not establish that a role embedded in it still reflects the subject’s current permissions.

Suppose the token in the opening example expires at 10:10. If the service relies exclusively on the embedded administrative role and has no other revocation mechanism, removing that role at 10:00 does not change the token. The remaining ten minutes are potentially usable, subject to the other access controls in place. Shortening the token lifetime reduces that particular window, provided the issuer cannot continue issuing tokens with stale entitlements. Any permitted clock skew also matters when calculating an upper bound.

Revoking a refresh token can prevent subsequent token issuance through that grant, but does not by itself guarantee that every resource server will immediately reject an existing access token. [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009) discusses the propagation and implementation trade-offs involved in token revocation. Disabling an account at the identity provider is likewise effective at the resource only when the relevant consumers observe and enforce the change. Server-side sessions can make revocation easier to coordinate, but stale replicas and cached session lookups can reproduce the same problem.

For a security review, credential validity and permission freshness are separate properties. A system can satisfy one without satisfying the other.

## How caching extends the revocation window

Consider a service that checks permissions through an authorization service. The authorization service reads a local replica of the policy store, while the application caches successful decisions for 60 seconds. An administrator removes a user’s access at 10:00, but the replica does not observe the update until 10:00:20.

A request arriving at 10:00:19 could still receive an allow decision from the replica. If the application caches that result for another 60 seconds, with no invalidation or earlier expiry, it may continue honoring it until approximately 10:01:19. The replication delay and decision cache have combined to extend the exposure. A cache TTL of 60 seconds does not necessarily mean that permissions can be revoked within 60 seconds.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/when-authorization-decisions-outlive-permissions/revocation-cache-timeline.png' | relative_url }}" alt="Timeline showing a replica stale for 20 seconds and an allow decision cached at second 19 for 60 seconds, expiring at second 79." width="1500" height="390" loading="lazy">
  <figcaption>Figure 1. Hypothetical timeline: a stale decision is cached at 19 seconds and expires at 79 seconds after revocation.</figcaption>
</figure>

This is an illustrative timeline, not a universal formula. Actual bounds depend on cache population, invalidation, retries, token expiry, clocks and the behavior of each component during failure. Some delays overlap; others accumulate. A sliding expiration or a refresh from another stale source can extend the window further. A finite TTL only limits exposure if there is also a limit on how long stale information can be used to populate the cache.

A single authoritative policy store does not mean every consumer observes the same version at the same time. A centralized policy engine can also make decisions from old membership data, and applications may retain those decisions after the engine has updated. The relevant guarantee is end to end, from the committed permission change to the last component capable of honoring the old permission.

Nor does every internal service need to repeat the same check. A system can deliberately entrust an upstream component with authorization, provided the downstream operation cannot escape the scope and lifetime of that decision. All paths to the protected resource need to respect the required freshness.

## When old permissions expose new data

Imagine a shared document that Alice is allowed to read. At 10:00 her access is removed. At 10:00:05 another user adds confidential information that Alice should never see. The update occurs after the revocation has been acknowledged. A content service serves the new version, but the access check is evaluated against the permissions from before 10:00.

The problem here is more specific than delayed revocation. The content was created after Alice’s access had been removed, but the authorization decision reflects an earlier state. Assuming she has not been granted access again, the system is allowing her to read information she was never intended to see.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/when-authorization-decisions-outlive-permissions/content-authorization-revisions.png' | relative_url }}" alt="Revision 41 grants access; revision 42 revokes access; new content requires authorization at revision 42 or later. The older revision is incompatible with the new content." width="1500" height="495" loading="lazy">
  <figcaption>Figure 2. A hypothetical content update causally following a revocation must not be authorized using a revision that precedes it.</figcaption>
</figure>

This is the new enemy problem described in Google’s [Zanzibar paper](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/). One approach is to associate the content update with a consistency token that identifies a minimum acceptable revision for subsequent authorization checks. The content-serving path must actually enforce that lower bound, and the authorization revision must cover the relevant policy inputs. A version number attached to a request accomplishes little if nobody checks it.

A system can tolerate bounded staleness for routine operations while requiring causal consistency for particular content updates. Reducing the TTL of every cache may shorten an exposure window, but cannot on its own establish the ordering between a revocation and a later update. These requirements solve different problems.

## Designing for a revocation deadline

### Define the guarantee first

Removing access to a low-impact internal dashboard and removing the ability to approve a financial transaction may justify different consistency requirements. The choice should be explicit rather than inherited from a default token lifetime. I would define a revocation contract for each important class of operation: the event that starts the clock, the affected permissions and resources, the maximum acceptable delay, and what happens to operations already in progress or when fresh state is unavailable.

Four useful guarantees illustrate the differences. They are not a maturity ladder, and a system may need more than one of them:

| Guarantee | Required behavior |
| --- | --- |
| Bounded revocation | After the deadline measured from a committed permission change, new decisions must not grant the removed permission. |
| Read-after-revocation | A request that must observe a particular revocation cannot be authorized using a revision older than that change. |
| Causal consistency | Content that causally follows a permission change must be checked against authorization state that includes the change. |
| Commit-time enforcement | Where required, a previously approved operation cannot commit a protected effect after the effective revocation. |

A 30-second deadline for new administrative requests, for example, does not necessarily cancel work approved during those 30 seconds. If the business also requires that no privileged write can commit after revocation, that is a separate and potentially much stricter requirement. Define both before deciding how to implement them.

### Choose mechanisms that meet the requirement

Short-lived claims can bound the time an independently validated token carries old permissions, assuming the issuer stops issuing stale claims and the verifier enforces expiry. This avoids a lookup on every request, at the cost of a residual window unless another mechanism intervenes.

Online state validation is useful for sensitive operations. Confirming that an access token is active, however, does not necessarily establish that its subject still holds the permissions required for the operation. The service must evaluate sufficiently current authorization data; caching introspection responses or policy decisions must respect the required freshness guarantee. [RFC 7662](https://www.rfc-editor.org/rfc/rfc7662) discusses the security implications of caching introspection responses.

Event-driven invalidation can reduce the normal revocation delay by notifying consumers when permissions change. Delayed or missed events, disconnected consumers and out-of-order delivery need a recovery strategy. A durable revision checkpoint and a bounded cache lifetime can help prevent a consumer from continuing indefinitely with obsolete state.

Revision-aware decisions let a consumer require sufficiently recent policy state where an operation demands it. They are useful when ordering matters, but revision tracking must cover all relevant authorization inputs and the enforcement path must honor it.

### In-flight operations and degraded dependencies

Even an online authorization check may leave a race between the decision and the operation it authorizes. If a permission changes during that interval, a previously approved write may still complete. When the requirement is that no such write may commit after revocation, authorization and execution need stronger coordination. Depending on the architecture, that might involve a transactionally enforced policy revision or an equivalent serialization mechanism, with revocation and the protected write ordered consistently. Repeating the check immediately before the write can reduce the race, but does not necessarily eliminate it.

Availability belongs in the same discussion. If a policy service is unreachable, should an application keep serving cached decisions, reject requests or permit only a restricted set of operations? For sensitive actions, continuing with an unbounded stale allow is difficult to justify. A bounded fallback may be reasonable for lower-risk actions. The behavior should be explicit, observable and tested; the deadline cannot depend on a dependency that the system silently ignores during an outage.

## How I would test it

I would approach this as a state-transition test rather than a conventional role matrix. A role matrix tells me whether an administrator can access a resource and a regular user cannot. It does not tell me what happens while that administrator becomes a regular user.

Before testing, I would establish precisely what the system is expected to guarantee. For example, a privileged request initiated more than 30 seconds after a permission change has been committed must be denied. A separate requirement determines whether operations authorized before that deadline are still allowed to complete. Without that distinction, even a carefully executed revocation test can produce an ambiguous result.

### Exercise the transition

In a controlled, authorized environment, establish a successful baseline, remove the privilege and repeat the same harmless operation using the existing session or token. Record the time the change was committed, the times of allow and deny decisions and the outcome at the resource itself. The first denial is not enough: another replica may still permit access, or a restarted consumer may reload stale state. Repeat the test across relevant instances, regions and enforcement paths with warm and cold caches, and obtain a fresh credential after the change to distinguish stale issued claims from stale entitlement data at issuance.

The following matrix is an example of what I would include in a test plan. The expected results assume the corresponding guarantee has been specified; they are not measurements from a deployed system.

| Test condition | Expected result / evidence |
| --- | --- |
| Existing token or session | No new privileged request succeeds beyond the agreed deadline. |
| Credential issued after revocation | After the applicable freshness deadline, newly issued claims do not retain the removed privilege. |
| Decision cache populated from a stale replica | The combined delay stays within the end-to-end bound. |
| Invalidation event delayed or lost | Fallback limits stale decisions; the failure is observable. |
| Consumer disconnected or restarted | Recovery does not reintroduce an obsolete permission after the deadline. |
| Content updated after revocation | The protected new version is not delivered under an incompatible authorization revision. |
| Previously approved write | The commit outcome respects the specified in-flight operation guarantee. |

For the ordering case, update the protected content after the removal has been committed and verify that no response returns the new version under the earlier authorization state. For a write with a commit-time requirement, introduce a controlled synchronization point between authorization and commitment, revoke the permission during that interval and verify the resulting resource state. These are distinct tests from checking the lifetime of an access token.

### What the test results actually prove

The evidence I want is a timeline of the committed change, credential issuance and expiry, policy or entitlement revision where available, the enforcement decision and the resulting operation. Correlation identifiers and synchronized clocks help tie those records together; there is no need to log raw access tokens. Measure the latest observed successful operation after revocation relative to the defined deadline, and investigate the first success beyond it. A finite set of passing tests cannot prove a hard upper bound across every possible failure condition. One counterexample can refute the guarantee; establishing it also requires understanding the architecture and its failure assumptions.

The severity of a finding should reflect the authority that remains usable, how long it remains available and what can happen during that interval. A brief delay on a low-impact read is different from a revoked administrator retaining the ability to approve a payment. I would report a violated security requirement or a material exposure for which the system has no defensible requirement, rather than treat every delay as a vulnerability.

For me, a useful authorization review should establish when a permission change becomes effective, which components can continue honoring an earlier decision, and whether that behavior is acceptable for the resources involved. Those questions provide a much stronger basis for evaluating the architecture than checking token expiration or cache configuration in isolation.

If the system has never defined an acceptable revocation window, establishing one may be the most valuable outcome of the review.
