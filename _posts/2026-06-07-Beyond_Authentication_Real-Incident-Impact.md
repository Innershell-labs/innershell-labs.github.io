---
title: "Beyond Authentication: Where Real Incident Impact Begins"
description: "How delegated authority shapes incident impact, illustrated by a report export that crosses services, workload identities, and tenant boundaries."
topic: Application Security
publication_type: Technical Analysis
permalink: /2026/06/07/Beyond_Authentication_Real-Incident-Impact.html
last_modified_at: 2026-12-13
redirect_from:
  - /2026/06/07/Mas_Alla_De_La_Autenticación_Donde_Comienza_El_Impacto_Real_De_Un_Incidente.html
---

A successful login tells me relatively little about the potential impact of an account compromise. What matters next is the authority that account can exercise, including operations performed on its behalf by internal services, background workers and third-party integrations.

Consider a user who can export financial reports for their company. The application accepts the request, schedules a job and produces a file using a service identity with access to the data of multiple customers. The user has no direct access to those customers’ records. If the application fails to constrain what the worker can do on the user’s behalf, the distinction between direct access and delegated access becomes a security problem.

This is one of the areas I find most useful to examine in offensive security reviews. A service may be correctly authenticated and legitimately privileged, yet perform an operation that the initiating user should never have been able to cause. Understanding how that authority moves through a system is essential to assessing the consequences of compromised credentials, business logic flaws and failures in tenant isolation.

## Follow the authority, not just the request

An API inventory describes where a system accepts requests. It doesn&#x27;t necessarily describe everything those requests can cause. An endpoint that creates an export may invoke a reporting service, create a job, read from a database, write to object storage and make a file available to the requester. Each component may operate under a different identity and enforce a different part of the security policy.

I use authorization surface to describe the parts of a system that determine which actions a principal can cause, including indirect actions. It is useful to distinguish the original requester, the identity executing the operation, the resource being affected and the authority under which the operation is performed. These are not always represented by the same credential.

For example, a reporting worker may need permission to read records across tenants because it serves the entire platform. That is a legitimate infrastructure permission. It does not mean every customer is entitled to ask the worker to read every record. The application must preserve the difference between what the worker can technically access and what a particular job permits it to access.

This is the essence of a confused deputy problem: a more privileged component is induced to use its own authority for an operation that the requester is not entitled to perform. The weakness may lie at the endpoint, in the construction of a delegated operation or at a later enforcement point. Treating service authentication as sufficient proof that an operation is authorized leaves that distinction unresolved.

## A report export across tenant boundaries

Take a hypothetical multi-tenant SaaS platform that produces financial reports. Users authenticate through SSO, an API gateway validates their access tokens, and a reporting service creates export jobs. A background worker processes those jobs under a workload identity with access to source data and result storage. A download service makes the completed files available, potentially through short-lived signed URLs. The diagram separates the initial request, asynchronous execution and delivery stages.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/beyond-authentication/delegated-report-export-workflow.png' | relative_url }}" alt="Illustrative export flow: authenticated user through gateway and reporting service, queue and worker, source data and result storage, then separately authorized release through a scoped download link." width="1800" height="940" loading="lazy">
  <figcaption>Figure 1. A hypothetical export workflow. Submission, execution and delivery are separate operations; the worker acts under its own workload identity.</figcaption>
</figure>

### Where the authorization context is lost

Assume that a user belonging to Tenant A is allowed to export reports for that tenant. The reporting service verifies the user&#x27;s identity and membership but does not establish that the requested report belongs to an authorized tenant. The resulting job carries a report reference and an organization identifier; the worker treats them as sufficient instructions to read the source data.

If those references can describe a report outside the user&#x27;s permitted scope, the worker&#x27;s broader data access may turn an object-level authorization defect into a cross-tenant disclosure. The file can then be associated with the initiating user&#x27;s job and offered through a legitimate download workflow. Every component can appear to be doing its job, even though the operation violates tenant isolation.

This example combines two distinct problems: insufficient authorization of the requested resource and a downstream component that can act on a broader set of resources than the initiating identity. A correctly authenticated job producer does not make every message it creates authorized for every tenant. Likewise, a worker&#x27;s successful storage access establishes that its cloud identity had permission; it doesn&#x27;t establish that the customer was entitled to the exported records.

The hypothetical outcome depends on the actual data-access path, the worker&#x27;s permissions and whether the result can be retrieved by the initiating user. If the data layer independently enforces tenant isolation or the delivery stage prevents access to an incorrectly generated result, the observed impact may differ. Those controls matter when assessing the complete path.

### Bind the job to the authorization decision

The reporting service should resolve the requested report and authorize the export against its canonical identity and relevant tenant or ownership relationships. That goes beyond validating that the user belongs to some organization. The resource must be within the scope of the specific operation the user is permitted to perform, including explicitly authorized cross-tenant access where the product supports it.

For a deferred operation, the service can persist a trusted job record containing the authorized subject, tenant, action, resource reference, job identity and any necessary restrictions. The queue can carry a reference to that record instead of treating arbitrary message fields as the source of authority. The worker authenticates the job source and loads the record from trusted state. It must enforce the permitted scope when accessing data and producing the result. Protecting the queue and job store from unauthorized modification is part of the same design.

A job record is not automatically an authorization grant because it contains these attributes. Its creation, integrity, permitted use and lifetime must be enforced. The worker also needs to handle retries and duplicate deliveries without broadening the job&#x27;s scope or producing additional unauthorized effects. Those details become especially important when processing is distributed across several services.

Whether a job can finish after a permission change is a separate requirement. A product might authorize an export at submission and deliberately allow it to complete, or require a fresh authorization decision at execution or delivery. I discuss the temporal side of that problem in [When Authorization Decisions Outlive Permissions](https://innershell-labs.github.io/2026/04/12/when-authorization-decisions-outlive-permissions.html). Here, the central concern is that a job never gains authority outside the scope that the product has granted it.

## Designing boundaries for delegated authority

### Constrain what services can do on behalf of users

There are several ways to preserve scope across service boundaries. A service can rely on a trusted upstream authorization decision and enforce a protected, narrowly defined operation. Another option is to issue a delegated credential with an appropriate audience, permitted actions and lifetime. A third is to perform a resource-level authorization decision at the point where the data is accessed, using trustworthy context for the original subject and the executing workload.

The right choice depends on where the authoritative resource relationships are available, which components are trusted and how costly additional coordination would be. Repeating the same role check in every service is not necessarily stronger than establishing a well-defined enforcement boundary. The important condition is that no reachable path can expand the authorized operation simply because it crosses into a more privileged component.

In OAuth-based architectures, [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) provides token exchange semantics for representing delegation and impersonation, including the actor claim. That can help a receiving service distinguish the subject from the component acting on its behalf. It does not, by itself, implement resource authorization or prevent privilege expansion. The token issuer and resource server still need policies governing who can delegate, which audience can receive the token and what operations it permits.

I would also look at isolation independently of application-level checks. A worker that can access every tenant increases the potential consequences of an error or compromise. Tenant-scoped data access, separately scoped workload credentials or a data service that enforces tenant predicates can reduce the reachable resources. These approaches have different operational costs; the objective is to restrict the effects of a failure rather than assume the application&#x27;s first check will always be correct.

### Treat delivery as another authorization boundary

Generating a file and releasing it to a user are different operations. The output should remain associated with the authorized job, resource and tenant, and the application should decide who may retrieve it. That association must describe the data actually used to generate the file: labeling an export as belonging to Tenant A does not make the contents safe to release if they were read from Tenant B. A storage key or an unpredictable filename is not a replacement for an authorization decision.

A signed download URL introduces another form of authority. With Amazon S3 presigned URLs, for example, possession of a valid URL can grant access to the specified object without an additional application login. Its validity is constrained by the signature, signing credentials and applicable storage policy. The application&#x27;s user-specific permissions are not automatically evaluated again by S3. See the [S3 documentation on presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html).

If the product requires the recipient&#x27;s current access to be checked at download time, a direct bearer URL may not satisfy that requirement on its own. An authenticated download endpoint can authorize the release and serve the content, or issue a sufficiently narrow and short-lived link when the remaining sharing and revocation exposure is acceptable. A short lifetime reduces exposure but does not make the link specific to the intended recipient.

## How I would review the complete path

For an authorized security assessment, I would start with the sensitive business operation rather than a list of routes. In this example, the operation is exporting a financial report. I&#x27;d establish the expected security property: a user must not be able to cause data to be read, generated or released outside the scope that the product authorizes, irrespective of which internal identity performs the work.

A useful review would exercise the normal workflow with controlled accounts and synthetic records across at least two tenants. The following cases are illustrative acceptance criteria, not findings from a deployed platform.

| Condition under review | Expected security behavior |
| --- | --- |
| Export request for a report outside the user’s authorized scope | No executable grant for an out-of-scope report; no unauthorized read of source data. |
| Job execution using the worker’s broader infrastructure privileges | The worker reads only data permitted by the approved job. |
| Job retries or duplicate delivery | No expansion of authorized scope or unintended additional effects. |
| Result retrieval by an identity outside the approved scope | The result is not released to that identity. |
| Direct download links | Object, method and validity are constrained; any bearer-link exposure meets the product’s requirements. |

The distinction between a denied request and a denied operation matters here. A worker may have already performed the sensitive read before the application discovers a problem and refuses to deliver the file. Conversely, a job may have been queued successfully but never produced unauthorized effects. An assessment should trace the actual state changes and resource access instead of drawing conclusions from a single HTTP response.

### Preserve the chain of evidence

When a request crosses multiple identities, an audit event containing only the worker&#x27;s service account is insufficient to reconstruct the original operation. I would want correlated records for the initiating subject and tenant, the authorized resource and action, the job identifier, the workload executing it, the relevant decision and the final resource or file access. The records should be protected from tampering and should not contain raw tokens, signed URLs or sensitive report contents.

This helps distinguish a permitted export, a workload acting outside the expected job scope and an anomalous use of otherwise valid authority. A valid authorization decision does not prove that activity is benign; for example, an attacker with a legitimately privileged account may be allowed to export sensitive data. Detection, transaction controls and response remain important even when authorization behaves correctly.

In incident analysis, I would separate how access was obtained, which operations that access made possible, and which effects actually occurred. Evidence that a worker could read multiple tenants is not evidence that their data was stolen. A controlled test demonstrating an unauthorized export supports a different conclusion from an incident investigation establishing actual exfiltration. Keeping those distinctions clear makes both severity assessment and remediation more defensible.

The most valuable outcome of this kind of review is a clear account of which authority the system grants, where that authority is constrained, and which consequences remain possible if a trusted identity or component is compromised. That gives engineering teams a concrete basis for reducing incident impact without relying exclusively on preventing the initial compromise.
