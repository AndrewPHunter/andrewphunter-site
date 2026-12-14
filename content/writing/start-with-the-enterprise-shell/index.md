---
series:
  - "Agentic Systems, Outside In"
part: 2
title: "Start with the Enterprise Shell"
date: 2026-12-12
draft: false
description: "Before choosing an agent framework, establish who owns the operational work and whether the team can support it. Hosting, identity, enterprise data and observability make the choices concrete."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Enterprise Architecture", "Observability"]
---

An architect can introduce a surprising amount of work with a rectangle. Draw a cluster, a database and a queue, connect them, and the application has somewhere to run. Someone now has to deploy it, patch what needs patching, find out why it stopped working and recover the work it was carrying. The rectangle is the easy part.

In [the introduction](/writing/agentic-ai-is-still-enterprise-software/), I argued that the useful part of “it depends” is understanding what changes the answer. For the enterprise shell, I start with two questions: **who owns the operational work, and can the team support it?** Those questions connect the architecture to the organization that will have to live with it.

We will use the delivery-rescheduling request from [Agents in Production](/series/agents-in-production/). A service representative asks, “The customer will be away next week. Can we move the delivery until they are back?” We want to help resolve that request through the existing order and scheduling systems, then give the representative an accurate account of what happened. The probabilistic core will help interpret the request. First, we need a dependable application around it.

<!--more-->

## Start with what is already there

The existing estate gives us much of the first design: the caller's working environment, enterprise identity, business interfaces, data products and supported application platforms. I want to know which of those we can depend on and who maintains them.

For the worked example, assume an internal service portal, an application team familiar with managed .NET hosting and relational databases, and a small platform team supporting deployment, identity and telemetry. Order and scheduling services own their records and expose supported APIs. The request may outlive a browser session. These are illustrative assumptions, not a description of a client engagement.

Discovery should change the design. Walk through the existing operation with the people who perform it: which source is authoritative, how current is it, and how do they resolve an uncertain outcome? If the only scheduling interface is an overnight file, we can offer an accepted request and a later result, or fund a better interface. Choosing a different model does not resolve that dependency.

## Where the operating work lands

People often begin with on-premises versus cloud. I find it more useful to establish how much of the application platform we intend to operate ourselves. Maintaining operating systems, runtimes and database engines creates similar work whether the VMs run locally or in a cloud provider's account.

In this conventional IaaS arrangement, our organization operates the guest systems and installed software. The provider supplies the underlying infrastructure. Microsoft's [shared-responsibility overview](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) describes that division.

![IaaS application flow with provider-operated infrastructure in blue and team-operated guest systems, runtimes and database software in amber.](images/iaas-operating-work.svg)

**The decision is whether the extra control earns its operating cost.** An experienced platform team, maintained VM images and software requiring host-level control can make this a sensible choice. We should be able to name the people responsible for patching, runtime upgrades, database failover and restoration. Assigning those duties to the two people building the application is a different proposition from using an established platform service.

PaaS transfers more of that machinery to the provider while leaving application behavior, configuration and data with our teams.

![PaaS application flow with managed hosting and database services in blue, and retained application, configuration and data responsibilities in amber.](images/paas-operating-work.svg)

Azure App Service and Azure SQL Database are familiar examples. Container hosting on [Fargate](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html) also transfers server management while leaving application packaging, networking and permissions with the team. We gain operating capacity by accepting service constraints around runtimes, connections, scaling and recovery. The application still has to behave correctly within them.

Kubernetes belongs in this same discussion. A dependable internal Kubernetes platform can give us a supported deployment path. Purchasing a managed cluster without the people to maintain workload configuration, images, networking and incident response leaves substantial work unassigned. The team's capability matters more than the product label.

For our example, I would start with the managed services the team already operates. I would revisit that choice for a requirement those services cannot meet, or a demonstrably better supported platform elsewhere in the estate. Familiarity is useful evidence; it should not become an excuse to ignore a poor fit.

## Maturity shows up in what the team can do

Ask the team to walk through its last deployment, difficult incident and recovery exercise. Can someone other than the original developer deploy the application? Can they reconstruct a failed request across services? Have they restored the database and verified the application could use it? Those answers establish which promises the architecture can make.

A missing capability needs an owner and delivery time. We can build it, reduce scope, or use an existing service that supplies it. Introducing a new platform because the current team lacks operational capacity usually makes that capacity problem worse.

Recovery makes the tradeoff concrete. The business must establish acceptable downtime and state loss. Tested backup and manual restoration may satisfy an internal workflow; tighter requirements may justify automated failover, multiple zones or another region. Each step adds cost and coordination that the team has to sustain.

Recovery also includes work already in flight. Restoring a database, resuming an actor and reconciling a change accepted by another system are different responsibilities. A second region does not resolve an unknown transaction outcome. The plan has to cover both the infrastructure and the work it was carrying.

## IAM is a prerequisite

IAM has to be established and mature before we deploy agentic applications. Enterprise sign-in alone does not get us there. We need workload identities, deliberate delegation and services that enforce access when an operation happens.

The familiar weakness is the reusable service account. Several integrations act as one principal, accumulating permissions and losing distinct attribution. Putting its credential in a vault protects storage; it leaves that shared authority intact. An agent inherits the whole problem, with more opportunities to exercise it.

Give each workload an owned, scoped identity. Use managed identity or federation to obtain short-lived tokens for the intended downstream resource. Execution code handles those tokens outside the probabilistic core. Microsoft's [workload identity federation documentation](https://learn.microsoft.com/en-us/entra/workload-id/workload-identity-federation) gives a concrete implementation.

![Workload identity and the enterprise token service supply scoped credentials to execution code. Delegated and autonomous authority are separate paths; downstream APIs enforce access.](images/enterprise-identity.svg)

**The first decision is whose authority the work uses.** A user-initiated operation needs delegated access that preserves the person's limits, such as the [on-behalf-of flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow). Autonomous work needs explicit application grants for its job. It cannot borrow authority from a user who is no longer present. Separate identities let us isolate and disable capabilities, at the cost of provisioning and maintaining more identities and grants.

Downstream APIs validate tokens and enforce operation, resource and tenant access. A model selecting a tool does not grant permission to use it. For long-running work, persist authorization context and use a supported mechanism to reacquire authority, checking access when execution resumes. Decide whether loss of authority stops the job or requires renewed approval; do not leave that behavior to an expired token discovered halfway through an operation.

Legacy systems may force a compromise. If a downstream product only accepts a fixed service account, put that integration behind a narrowly scoped adapter that validates callers and exposes specific operations. Keep its credential and reach confined to that adapter. This creates an integration component someone has to maintain, and the legacy service still has limited attribution. It is a contained dependency to manage, not an identity pattern to copy across the agent estate.

![A scoped workload calls an adapter that validates identity and resource access. Only the adapter can retrieve the legacy credential and reach the legacy service for this integration. It records caller and execution attribution; the legacy service still sees its fixed account.](images/legacy-identity-adapter.svg)

The compromise trades adapter development and maintenance for a usable boundary around a system we cannot immediately modernize. Its permissions and network reach must be restricted, and its records must preserve the caller and execution identity the legacy service cannot see.

IAM owns trust and identity lifecycle; platform engineering supplies runtime identity; service owners enforce access. The application team chooses the authority path and handles its loss. [Whose Authority Is the Agent Using?](/writing/whose-authority-is-the-agent-using/) explores the consequences in more detail.

## Data readiness means a dependable enterprise data path

We do not give agents direct access to production databases. Business transactions belong behind their owning services. Analytical questions need a supported data surface with known meaning, access rules and operating limits.

Start with the enterprise data warehouse, or EDW. Does one exist, and is it dependable? Look for owned ingestion pipelines, reconciled identifiers, tested transformations and a response when refreshes fail. Above the curated datasets, the semantic or BI layer establishes what measures such as revenue and active customer actually mean. Agents should inherit those definitions rather than recreate them from column names.

![Owned pipelines publish curated EDW datasets and semantic models. Agents use an authenticated analytical interface; current operational state and commands follow a separate business API path.](images/enterprise-data.svg)

Expose the underlying BI capability through a supported query API or service, returning structured results with units, source and freshness. **The main choice is how much query freedom to provide.**

| Access design | What it buys | What the team takes on |
| --- | --- | --- |
| Named, parameterized operations | Predictable behavior and straightforward testing | Adding operations as questions change |
| Queries over a curated semantic model | Exploration using established business definitions | Maintaining the model and bounding query access and cost |
| Generated SQL over approved analytical views | Greater flexibility | Query validation, execution limits and more correctness testing |

All three require caller-appropriate read access and service-enforced row or tenant restrictions. A prompt describing which customer the agent may inspect does not provide that boundary.

A managed capability such as [Fabric data agent](https://learn.microsoft.com/en-us/fabric/data-science/concept-data-agent) can expose warehouses and Power BI semantic models using read-only connections and user permissions. A custom service gives the team more control over the interface and behavior, with implementation and maintenance to match. Choose based on the access model and data contracts the organization can support.

**Freshness is the other major decision.** A nightly refresh may suit trend analysis. Near-real-time analytics may justify change-data capture and the accompanying replay, schema-evolution and reconciliation work. Current operational checks belong with the business API. A warehouse result about capacity is not a reservation; the command must validate conditions when it executes.

If the data foundation is missing, begin with a bounded data product with named owners and tested transformations. Data engineering owns the pipelines and their recovery; BI or domain owners maintain business definitions; the interface owner maintains access and query limits. We can narrow the domain, but we cannot remove those responsibilities by asking a model to interpret raw tables.

None of this requires vector search. Structured business questions often have structured answers. We will introduce document retrieval when the task needs information held in documents.

## Observability needs an architecture of its own

A framework's execution viewer only covers part of the application. Work continues through identity, data services, queues and business APIs. The support team needs connected evidence across that path.

I use the approach Charity Majors has argued for: rich, structured events that let us investigate questions we did not anticipate. Honeycomb's [BubbleUp comparison](https://www.honeycomb.io/blog/debugging-faster-enhancements-to-bubbleup) illustrates the method: compare problematic executions with a baseline and investigate the differences. Aggregate error counts cannot supply the missing context afterward.

Use OpenTelemetry instrumentation and [context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) across service calls, with a stable job identifier connecting pauses, retries and separate traces. Capture the application and dependency versions, step, attempt, duration and outcome, plus data freshness and model or prompt versions where relevant. Those fields help distinguish a deployment defect, stale input and a slow dependency without labeling all three “the AI is unreliable.”

![Correlated execution telemetry flows through an OpenTelemetry collection gateway to the investigation backend. Optional evaluation findings join the evidence using execution and trace identifiers.](images/enterprise-observability.svg)

**Choose the collection arrangement the team can operate.**

| Arrangement | What it buys | What the team takes on |
| --- | --- | --- |
| Export directly to a managed backend | Fewer collection components to run | Export configuration and source-side controls in applications |
| Shared collection gateway | Central filtering, enrichment and destination changes | Gateway capacity, availability and configuration |
| Local collectors feeding a gateway or backend | Host collection and a local processing point | Collector deployment and upkeep alongside workloads |

OpenTelemetry's [Collector architecture](https://opentelemetry.io/docs/collector/architecture/) and [gateway pattern](https://opentelemetry.io/docs/collector/deploy/gateway/) describe the machinery. Reuse the enterprise collection path where it is capable of supporting the work. Introducing a separate agent observability product should solve a specific gap, not create another place to search during an incident.

Sampling trades diagnostic coverage for storage and processing cost. Sampling at the start is cheaper but can discard an execution before we know it matters. Sampling after observing the trace can retain selected failures and slow paths, at the cost of buffering and coordination. The [sampling overview](https://opentelemetry.io/docs/concepts/sampling/) explains those options. Keep required business records independently of sampled telemetry.

Capture useful metadata without routinely copying raw prompts, customer documents or tokens. Apply [sensitive-data controls](https://opentelemetry.io/docs/security/handling-sensitive-data/) at the source and collection boundary. Bounded buffers and retries keep a slow backend from exhausting application resources, and collection failures or dropped exports must themselves be visible.

Application teams own instrumentation and field meaning. Platform engineering owns shared collection health and capacity; the backend owner maintains retention and query access. The test is whether the people supporting the application can investigate an unfamiliar failure with the evidence available.

Optional live evaluations can add findings linked to the execution, evaluated step and evaluator version. Asynchronous evaluation avoids request latency but cannot stop an action already taken. A check that must block an action belongs in execution and control. That choice determines whether we are observing quality or enforcing a condition before proceeding.

## The shell we can now draw

We can now place execution and control inside an enterprise environment with supported hosting, identity, recovery and observability. Its downstream interfaces include both **business APIs and enterprise EDW/BI**: current operational state and commands on one path, curated analytical information on the other.

![Enterprise shell with shared capabilities above a left-to-right application and response flow. Execution and control connects to business APIs and supported enterprise EDW/BI interfaces. Dotted telemetry paths collect below the application.](images/delivery-enterprise-shell.svg)

The EDW/BI connection uses the supported analytical interface we just discussed, not a direct production-database connection. These are available enterprise capabilities; a particular task uses the ones it needs. Our rescheduling example starts with the business APIs. A task needing historical patterns or cross-business analysis can use the analytical path without inventing a second data estate.

For the illustrative team, managed hosting fits its established delivery and support capability. A stronger VM platform team could change that choice. Missing delegated access, unreliable data refreshes or disconnected telemetry would create explicit delivery work before expanding what the actor can do. Recovery requirements determine how much redundancy and automation we need to operate.

That is the architectural discussion I want the shell to support: what we can inherit, what we must build, and which additional capabilities justify their ongoing cost. Next, we will open execution and control and ask how much of that work a framework should own.
