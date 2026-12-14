---
series:
  - "Agentic Systems, Outside In"
part: 3
title: "Execution, Control and Continuity"
date: 2026-12-12
draft: false
description: "Choosing an agent framework, separating the agent loop from business workflow, and designing hosting, context, tools and session continuity around the team and the work."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Distributed Systems", "Enterprise Architecture"]
---

An agent framework supplies machinery. Our job is to fit it to the application and the team that will maintain it. Having established [the enterprise shell](/writing/start-with-the-enterprise-shell/), we can choose the loop, business coordination, hosting and persistent state without letting one product silently choose all four.

The foundation is [the actor from Agents in Production](/writing/the-agent-is-still-an-actor/): receive a message, work from state, use the probabilistic core and invoke operations through code. Now we need to make that actor runnable, replaceable and able to continue tomorrow's conversation.

<!--more-->

## What are we choosing when we choose a framework?

My default is a framework that supplies the model/tool loop, in a language the team already supports. We supply the business behavior, context selection and tools. There needs to be a concrete gap in that loop to justify writing our own.

For a .NET team, I would begin in its existing ecosystem; the same applies to Python or TypeScript. Familiar libraries, tests and deployment practices count for more than the framework currently getting the most attention. Then compare how its loop exposes tool dispatch, context construction and execution hooks, and whether we need explicit branches and waits around it.

| Framework | What it supplies | Where the choice matters |
| --- | --- | --- |
| **Semantic Kernel** | Model connectors, plugins exposing application functions, and filters around invocation; SDKs for C#, Python and Java | Fits existing application services and libraries, particularly where the team already uses its plugin model. The surrounding business process still needs an explicit implementation. |
| **Microsoft Agent Framework** | Agent sessions, tools, middleware and workflow composition, including .NET and Python implementations | A candidate when the team wants both agent and workflow abstractions in the Microsoft ecosystem. Compare the capabilities needed in the chosen language, rather than selecting it solely because the deployment is on Azure. |
| **LangChain** | A supplied agent loop, provider/tool integrations and middleware, built on LangGraph | Useful when the standard loop fits and integrations remove substantial work. Application behavior participates through the framework's extension points. |
| **LangGraph** | Explicit state, nodes, transitions, checkpoints and interrupts | Useful when branching, pauses and coordination need to be visible in the execution structure. The team takes on defining that graph and its state transitions. LangChain is not required. |
| **Strands** | A supplied model/tool loop, tool registration, hooks and session-management interfaces | Useful when the actor mainly follows a model-selected sequence of tools. Hooks connect application behavior to the loop; explicit business sequencing still belongs in code or a coordinating workflow. |
| **Custom loop** | Exactly the model calls, tool dispatch and state handling the application implements | Fits a small, well-understood loop or unusual execution requirements. The team maintains provider integration, streaming, tool-message handling and stopping behavior itself. |

The [Semantic Kernel plugin model](https://learn.microsoft.com/en-us/semantic-kernel/concepts/plugins/), [Microsoft Agent Framework overview](https://learn.microsoft.com/en-us/agent-framework/overview/), [LangChain loop](https://docs.langchain.com/oss/python/langchain/overview), [LangGraph execution model](https://docs.langchain.com/oss/python/langgraph/overview) and [Strands loop](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/agent-loop/) show those differences in their actual APIs.

A supplied loop handles the model/tool exchange. Put explicit branches, joins and waits in a graph or state machine around it when the business process needs them. A graph node can run an agent loop; we do not have to express every business transition as a model decision.

Keep business behavior in ordinary libraries called by framework hooks, plugins or nodes. That gives us independently testable code and keeps a framework change from becoming a rewrite of the business rules.

## Which choices require a managed runtime?

**None of the code frameworks above requires a managed agent host.** Semantic Kernel is an application SDK. Microsoft documents [self-hosting Agent Framework in an application or container](https://learn.microsoft.com/en-us/agent-framework/hosting/self-hosting/). [LangChain](https://github.com/langchain-ai/langchain) and [LangGraph](https://github.com/langchain-ai/langgraph) can run as libraries in our own process. [Strands](https://strandsagents.com/docs/learning/deploying-agents-to-the-cloud/index) can run in our own deployment or on AgentCore. A managed model endpoint may still be called from any of these arrangements.

Service-defined agents are a different choice. A [Foundry prompt agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/capabilities) is a server-side definition of instructions, model and tools, executed by the service. Its client SDK does not contain that execution engine. Foundry hosted agents instead run code we supply. That distinction determines whether we are deploying an application or configuring a provider's agent service.

![Code-based frameworks execute in the application we deploy. Existing application hosting or a compatible managed agent host can run that code. A separate path shows service-defined agents whose execution engine belongs to the provider.](images/framework-and-hosting.svg)

I would reserve service-defined agents for bounded capabilities where the supplied behavior is sufficient and accepting the provider's constraints reduces support work. For an enterprise application whose behavior we expect to develop, I would retain control through code. That leaves hosting free to follow the team's operating model.

## The agent loop and the business workflow

For a bounded enterprise process, I would use one explicit state machine to coordinate business progress and an agent loop where interpretation is needed. The coordinator records completed work, waits and valid transitions. One step may contain several model/tool exchanges.

A workflow can combine synchronous calls with asynchronous commands and callbacks. Its request handler can finish while the workflow remains open in persistent state. A later message restores that state and continues.

![A business workflow can persist a wait and resume on a callback. Its interpretation step contains an agent loop; compensation is a defined business operation.](images/loop-and-workflow.svg)

Use the team's existing coordination machinery. That may be application code with persistence and messaging, or a PaaS offering such as [Azure Durable Functions](https://learn.microsoft.com/en-us/azure/azure-functions/durable/durable-functions-overview), which supplies durable orchestration. When a process spans related service changes, a [saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) defines their sequence and compensating operations. Implement that pattern using the platform the team can support.

Introduce a workflow engine when timers, callbacks, recovery and process visibility become substantial recurring work across applications. Choose choreography when independently owned services already respond to stable domain events. For ordered effects and compensation, a central coordinator makes the dependencies easier to follow.

Compensation remains a business operation, such as releasing a reservation after a later step fails. Record effects and resume from them. Asking the model to reconstruct progress or invent an undo action is not recovery.

## Where the actor runs

The starting question is the one we established in the enterprise shell: **who owns the operating work, and can this team support it?** The fact that the workload contains an agent does not change that decision.

For a team that already operates a strong IaaS platform, including Kubernetes, I would deploy the actor there using a familiar framework with a supplied loop. The team already knows how to package applications, release them, manage capacity and recover failed workers. We retain control over dependencies, networking and execution lifetime. We also retain the responsibility for keeping that platform healthy. Adding an agent runtime needs to remove identifiable work or supply a capability we lack.

For a team built primarily around PaaS, I would start with managed hosting for our agent code. A managed agent runtime can take on session placement, isolation and compute lifecycle as well as hosting. Existing managed application hosting can also be sufficient when those extra capabilities are unnecessary. The tradeoff is accepting the service's supported protocols, limits and recovery behavior in exchange for less platform work. Choose a service that runs the framework we need; do not change the application's language merely to fit the host.

An actor running on Kubernetes can still use a managed database. These decisions assign operating responsibilities component by component. They do not require putting the entire application on VMs or buying every component from one managed service.

Then fit execution to the work. A short interactive turn can run on the request path. Work that must survive a disconnect goes through durable job or workflow execution. A batch uses the same actor with bounded concurrency. Function hosting is useful for short, intermittent steps when it fits the team's platform; long-running turns, persistent connections or expensive startup favor a longer-lived worker or managed agent session.

In either arrangement, my default is to save progress and release execution between turns. Keep an environment warm when restoring a workspace or connection is materially expensive. A workflow waiting for a person does not need to occupy a worker.

## Where the state actually lives

I would start with durable application state outside the actor's process, accessed through the framework's supplied session or checkpoint machinery. A replacement actor must be able to load the same conversation and continue. That is the architectural requirement; the database engine follows the estate, the access pattern and the framework's supported integrations.

There are three storage concerns:

| State | Storage pattern | What matters |
| --- | --- | --- |
| **Execution and business progress** | Transactional state store, or a managed checkpoint/workflow service | Save the current step, pending actions and confirmed outcomes consistently. Detect stale updates when ownership changes. |
| **Conversation and retained memory** | Ordered message records and scoped facts, in the same store or a managed history/memory service | Load by conversation, user or project ID. Retain source messages so summaries can be rebuilt. |
| **Large artifacts** | Object storage, with durable version references in execution state | Recover the referenced files along with the checkpoint. Avoid copying large payloads into every state update. |

For an application-owned state store, I would normally begin with the enterprise's established relational database service. It is a good fit when progress and operation records must change together. A document or key-value store can be equally suitable when a conversation's state forms one bounded record and the store supports the conditional updates we need. Use an existing, supported arrangement that meets those requirements before introducing another database.

These concerns can share storage. They do not imply three new services. Conversation history can live beside execution records; a framework checkpoint can already contain the business progress we need. Add separate records only when the business needs something that checkpoint does not retain or guarantee. The agent application's state belongs in its own storage namespace, separate from the operational systems it reaches through business APIs.

![Actor execution uses framework or runtime persistence to save and restore structured progress, ordered conversation history and artifact references. Transactional databases or managed state services hold progress; history and scoped memory can share that storage. Object storage holds large artifacts. Operating ownership follows the existing estate or managed service choice.](images/context-and-state.svg)

The framework should supply serialization, checkpoint boundaries and restoration. We define the business fields, connect the supported store and configure retention and recovery. If a managed runtime supplies durable sessions and execution state, use that service instead of adding a parallel persistence layer. Verify what it retains: message history, a resumable workflow and a live compute session are different capabilities. Choose the combination that lets the application recover its work.

Here are concrete examples of how that pattern maps to the frameworks above. Hosting the actor ourselves does not require hosting its database ourselves; either column can support agent code running on our own platform.

| Loop framework | Storage we operate | Managed storage or service |
| --- | --- | --- |
| **LangChain / LangGraph** | PostgreSQL through the supplied checkpoint and store integrations. SQLite suits local development. | Managed PostgreSQL through the same integrations, or LangSmith cloud Agent Server with persistence supplied by the service. |
| **Strands** | Session snapshots on a persistent filesystem through its session manager. Multiple workers need a shared backend and coordinated access. | S3-backed session persistence, or an AgentCore Memory integration for conversation history and retained facts. Memory does not replace business-workflow checkpoints. |
| **Microsoft Agent Framework** | File-backed workflow checkpoints for a single host; a storage-provider implementation for a shared database. Session history uses its configured history provider. | Azure Cosmos DB has a supplied Python workflow-checkpoint provider. Session history can use a managed database through its history provider. |
| **Semantic Kernel** | The application saves and reloads chat history in its SQL or document store, then restores the chat-history thread. | The same integration can use Azure SQL, Cosmos DB or another managed database. A ChatCompletionAgent does not supply that database integration for us. |

The implementation references are [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence), [LangSmith's data plane](https://docs.langchain.com/langsmith/data-plane), [Strands session management](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/session-management/), [Agent Framework checkpoints](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints) and [Semantic Kernel chat-history threads](https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/agent-types/chat-completion-agent). Check the selected language's integration before committing to a backend.

**AgentCore Memory is a managed AWS service.** Its SDK or framework adapter can run alongside a self-hosted actor, but the memory resource and stored data remain in AWS. Moving the actor's container does not move Memory with it. Replacing that dependency means changing the integration and migrating the history and retained facts the application needs. That is a service dependency to choose deliberately, even when it saves us substantial implementation work. [AWS documents its short-term history and long-term memory capabilities separately.](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html)

The context builder selects exact task state, recent exchanges and current evidence from these stores. Use the framework's trimming and summarization facilities, preserving identifiers, constraints and pending actions exactly. Start retained memory with facts keyed by user or project; add semantic retrieval when searching by meaning is actually needed. Worker memory and caches hold working copies, so releasing the actor does not discard the conversation.

## Act, persist and release

The lifecycle is still accept, restore, act, checkpoint and release. **These are responsibilities to map onto the chosen stack, not five components to write.**

![A turn is accepted and dispatched using supplied server or application machinery. Framework session/checkpoint support restores and saves execution state. Application tools implement business behavior. The result returns to the caller and the host manages idle compute; later turns resume through the same logical conversation ID.](images/session-continuity.svg)

Use the platform's existing turn queue or actor mailbox to coordinate one active writer per conversation, and the framework's session or checkpoint support to restore and save its state. A managed execution service may supply both. A library deployment may need the surrounding application platform to supply coordination. Implement only the missing capability.

Keep the same logical conversation or thread identifier across turns. The framework restores state through its configured backend. Our tools perform the business work; the framework saves at its documented checkpoint boundaries. When the turn finishes or waits, execution can return. A managed host may retain the environment until its idle timeout; releasing application execution does not require forcibly stopping the session after every message.

For work that must outlive a request, use the platform's durable-run facility or the team's existing job/workflow system. An [outbox](https://microservices.io/patterns/data/transactional-outbox.html), custom lease or recovery scan belongs here only when we own a dispatch path with those gaps. Do not build a parallel scheduler beside one the platform already supplies.

For an ordinary conversation, I would let any available worker restore the next turn from durable state. That keeps placement flexible and makes replacing a failed worker straightforward. Sharing a conversation ID does not require returning to the same process.

I would choose **session affinity** when the environment itself is expensive to reconstruct: a coding workspace with initialized tools, a live browser session, or a large dataset already loaded for analysis. Affinity routes later turns back to that environment, avoiding repeated setup and preserving useful live resources. Use the runtime's session routing when it supplies this capability. We can still finish a turn and return control while keeping the environment warm.

The cost is retaining capacity between turns and having less freedom to distribute work. Set an idle lifetime based on the value of avoiding that setup. Durable checkpoints and workspace artifacts still provide the recovery path when the environment disappears; any live resource we cannot restore needs an explicit restart path. Affinity improves continuity and latency while the environment survives. It does not replace persistence.

## Tool calls connect the loop to business effects

I would start with a small set of task-specific functions backed by typed clients for existing business APIs. The framework exposes their schemas and dispatches calls; application code validates arguments and applies the established identity boundary. Keep application-owned calculations local. Business effects go through the owning service, never direct access to its operational database.

Move a capability into a separate service when ownership, releases, scaling or isolation need to be independent. Introduce MCP when several agent applications need shared tools or discovery, and reuse it where the enterprise already provides it. A few fixed integrations do not need another protocol server by default.

**Retry the accepted operation, not the model decision.** Retain its identifier and arguments before dispatch. On a timeout, reconcile or repeat that same operation under the downstream service's idempotency contract. A confirmed business rejection may require a revised decision; an unknown delivery outcome does not.

![Persist the accepted operation and its arguments before dispatch. A confirmed outcome updates progress. A missing response is reconciled with the same operation identifier, without asking the model to generate another action.](images/tool-outcomes.svg)

I would begin with explicit tool sequencing. Parallelize independent reads when their combined latency matters and the services can support the concurrency. Order dependent operations and conflicting writes. Keep delivery retries inside the operation handler, accounting for model calls separately; an outer retry must preserve the request's consumed budget. [The Tool Call Is a Distributed Transaction](/writing/the-tool-call-is-a-distributed-transaction/) covers the contracts in detail.

## Recovery follows the persistence owner

Start with the shell's recovery objectives and map them to each store we actually use. Framework checkpoint storage, managed conversation history, application operation records and artifact versions must have a compatible recovery path. A surviving checkpoint is insufficient if the file it references is gone.

![Recovery responsibilities depend on the deployment. For team-operated storage, configure backup or replication and restore the framework backend, business records and artifacts. For managed storage, use the provider's documented recovery path. Resume through the supplied framework or platform after reconciling uncertain business effects.](images/state-recovery.svg)

For a deployment we operate, my baseline remains one active region, database high availability and tested off-region backups. Configure these on the framework's supported backend along with any application stores. If restoration misses the recovery target, use a standby with replicated state and prepared capacity.

For managed persistence, use the service's documented recovery guarantees and available restore/export mechanisms. We cannot draw a replica beside a provider-owned store and assume we can promote it. If its recovery contract misses the requirement, that changes the platform or backend choice. Managed operation reduces implementation work; we still need to know what can be recovered.

**Checkpoint recovery cannot establish every downstream outcome.** An external action may succeed before its result is saved, or its checkpoint may fall within a replication gap. Resume through the framework's supported mechanism, then reconcile that operation using its retained ID and the owning service's records. Do not repeat an uncertain business action merely because the framework can replay the step. [Replication guarantees](https://www.postgresql.org/docs/current/warm-standby.html) determine which local records survive; the business API determines how effects are reconciled.

Use supplied retries and waiting states for ordinary dependency outages, with application deadlines. Scale against active turns, queue age and dependency capacity. Provider failover and shared capacity scheduling come later in the series.

## The execution layer inside the shell

![Shared enterprise capabilities sit above the application path. Session coordination locates and owns work; actor execution constructs context, calls the probabilistic core and handles tools. Durable state supports resumption, and dotted telemetry paths feed the existing observability system.](images/execution-in-the-shell.svg)

The baseline is a supplied loop, supported persistence and the hosting model the team can operate. Reuse the framework and platform for session mechanics; write the business behavior and integrations they cannot supply. Each turn restores, acts, checkpoints and releases. Expensive restoration, long-running work or an unmet recovery target gives us a concrete reason to change that design.

Next we can choose the models and providers behind the probabilistic core, with a clear place for their results, costs and failures in the application.
