---
series:
  - "Agentic Systems, Outside In"
part: 6
title: "Make Capacity, Cost and Failover Part of the Design"
date: 2026-12-13
draft: false
description: "Size an agent by the business work it finishes. Revisit model routing and document retrieval when live and batch traffic compete, a provider goes down, or the standby index falls behind."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Capacity Planning", "Reliability"]
---

At 9 a.m. a rep takes a call about a redelivery fee. The overnight job is still reviewing ten thousand similar charges. Both use the same model to read the carrier agreements, and the customer is waiting. Would a second region help?

Maybe. Another GPU fleet could take the overnight work. A second endpoint on the same exhausted account quota buys us nothing. I’d start by finding out what the rep is waiting for.

<!--more-->

## Capacity within one deployment

Suppose 60 disputes arrive in the busiest minute and each takes two model calls. That gives us 120 calls to serve. With a managed model, check that burst against both the request limit and the token allowance. With our own GPUs, replay it against the fleet. In either case, time the dispute from the moment the rep asks. Time spent in a queue counts for the customer.

In [Part 4](/writing/which-models-through-which-providers/) the actor chose a model that could do the job. The missing piece in that drawing is what happens when a hundred actors choose the same one.

![The actor prepares context and selects an eligible model. A provider adapter sends the call.](/writing/which-models-through-which-providers/images/task-and-provider-routing.svg)

### Which call goes next?

I’d give the scheduler two queues. It takes live calls from the **priority queue** in deadline order and uses spare capacity for the oldest job in the **standard queue**. I’d also cap the number of batch calls in flight. Putting a rep first in line does little good if the overnight job already occupies every slot.

![Priority and standard queues feed one scheduler. The admitter reserves capacity before dispatch. If input tokens are scarce, the scheduler can ask the actor for a smaller request.](images/model-admission.svg)

What happens to the waiting call depends on which limit it hit. If every slot is busy, wait for one to open. If the call needs more input tokens than we can admit before its deadline, the scheduler can give the actor a smaller budget. Only the actor knows it can drop three copies of a search result and keep the clause that explains the fee. It sizes the revised prompt and submits it again. When all the evidence is necessary, the scheduler can reserve the next refill for that call. Otherwise a stream of small batch jobs can keep a large live request waiting all morning.

### Who gets the last slot?

Two workers can pick different requests and both see one slot free. That’s why there’s an admitter between the scheduler and the model. The scheduler chooses which call should run. The admitter makes the reservation that allows it to run.

![Worker A locks the pool and commits its reservation. Worker B waits for the lock, reads zero remaining slots and keeps its call queued.](images/last-capacity-slot.svg)

I’d keep the capacity ledger in the existing transactional database. Worker A [locks the pool row](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS) and records its reservation. If A commits, B sees zero slots. If A rolls back, B can take the slot. A call that needs both a slot and a token allowance reserves both in that transaction, with every worker taking the locks in the same order.

The lock lasts until commit. The reservation lasts until the model call finishes. That distinction matters on a timeout. Our worker may have stopped listening while the provider is still generating. Confirm completion, or wait out the provider’s known execution limit, before giving the slot to another caller.

### Protect retrieval capacity

Before buying more model capacity, check the other place the rep can be waiting. In [Part 5](/writing/what-retrieval-does-this-system-need/), one path publishes the agreements and another searches and reads them. A bulk rebuild can slow the rep down even when the model has capacity to spare.

![Part 5 retrieval path. Preparation publishes versioned, access-scoped sections. The actor searches and reads the applicable revision.](/writing/what-retrieval-does-this-system-need/images/preparation-and-retrieval.svg)

I’d slow the rebuild first and protect live reads. Access revocations and amendments that take effect today still need to get through. If query planning, embeddings or reranking use a model, count those calls against the pool serving them. For disputes where full-text search alone reliably finds the clause, we can use that path while an optional stage is saturated.

## Where can we buy the next unit of capacity?

If moving batch work out of the morning peak gets the reps their answers on time, I’d stop there. If live traffic alone exceeds capacity, expand where we can get more of the resource we ran out of.

| Where to expand | We operate the models | We use a managed model service |
| --- | --- | --- |
| **Same region** | Add a serving replica if the GPUs are available. Test it with our prompt lengths and batch sizes. | Raise the quota we hit or buy provisioned throughput. Check whether endpoints share an allowance. |
| **Another region** | Load the model where GPUs are available. Send batch work first if network latency matters to the reps. | Check the model version and the region’s usable quota. [Azure’s limits](https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits) depend on the deployment. |
| **Another cloud or provider** | Run the same weights on a second fleet. Price the idle GPUs, data transfer and work of operating it. | A new provider may mean a different model. Test that it can call the tools and find the right clause within the deadline. |

### Route a turn to another region

I’d keep the scheduler with the application’s queues and put an admitter beside each serving pool. The actor and its case history stay in the home region. The scheduler can send an individual model call elsewhere if the data may travel there and the call can finish on time, including the round trip.

![The application’s home queues feed one placement scheduler. It offers a turn to one of two regional admitters. An account budget owner allocates bounded shares in advance. Each region checks its remaining share and its local limits before dispatch.](images/regional-placement.svg)

The rep’s dispute stays in A, but the next model call can run in either region. In the drawing, A has 2,000 tokens left and the rep’s prompt needs 4,000. The scheduler sends that call to B. B reserves 4,000 from its own share, runs the call and returns the answer to the actor in A.

Why split a shared quota? Giving A 70,000 tokens and B 30,000 lets each region approve calls locally while keeping their combined use within the provider’s 100,000-token limit. If A runs short every morning while B has tokens to spare, I’d give A a larger share next window. If each region already has its own provider quota, there’s nothing to divide. To use spare GPUs in B, send the work to B.

### Route a turn to another cloud

The scheduler can use the same arrangement across clouds. What changes is the offer. If B serves a different model, the actor must size the prompt with B’s tokenizer and tool definitions. I’d compare the **cost per correctly resolved dispute** on each route. A model with cheaper tokens can cost more if it takes several extra calls to find the exception.

![The same home scheduler chooses one eligible cloud. A shared application spend budget delegates dollar allowances. Each cloud admits against its share and its own managed quota or self-hosted GPU capacity.](images/cross-cloud-placement.svg)

In this design the business sets one spend ceiling across both clouds. B reserves an upper bound on the call’s cost from its share, alongside its own serving capacity, then settles the actual charge on completion. If both clouds call the same vendor account, its quota is shared too. If both later host the application itself, let the scheduler where the turn originated own it until completion. Either scheduler can make an offer, but only the destination can grant its last slot.

## What has to survive a region loss?

A second model endpoint can take a call. If the region that owns the dispute goes down, the rep needs somewhere to finish it. I’d keep a warm standby sized for the live caseload and let the overnight batch wait. If reps can wait through a restore too, backups and a redeployable application are the cheaper choice.

![Region A normally owns the queues and dispute state. A standby in B receives replicated state and has its own serving capacity. After A loses write authority, B takes ownership, receives traffic and resumes the priority queue.](images/regional-capacity.svg)

The harder decision is what “accepted” means. If the rep can hang up as soon as we accept a dispute, I’d acknowledge it only after the case is durable in a second region. That adds a network round trip to intake. A local acknowledgment is reasonable if we can reconstruct cases accepted during replication lag.

![In the surviving region, agreement lookup checks the caller’s current access and opens the contract revision in force on the delivery date. A case can wait if that evidence is unavailable.](images/retrieval-recovery.svg)

Recovery also depends on where a turn stopped. A dispute waiting on a contract clause can stay open until we can verify the applicable revision and the rep’s current access. A credit sent to billing just before the outage may already be on the customer’s account. I’d persist the operation ID before sending the credit and have billing deduplicate on that ID. Then the standby can retry safely. If billing offers neither deduplication nor a reliable status lookup, that case goes to reconciliation before anyone issues a second credit.

## Back to the morning rush

Would I buy a second region for the 9 a.m. rush? I’d first cap the overnight job and measure how long reps wait. If that gets customers an answer while they’re still on the phone and the batch still finishes on time, I’d keep the one-region design for capacity. I might still pay for a standby because the business needs to keep taking calls through an outage. Those are two different reasons to spend the money.

There’s one word doing a lot of work in *cost per correctly resolved dispute*. Suppose the alternate model answers in three seconds and quotes the clause that permits a redelivery fee. Two paragraphs later there’s an exception that applies to this customer. The rep got a fast, well-sourced, wrong answer. In Part 7 we’ll follow that dispute through the trace to see which passages the model received, then use the agreement to evaluate the decision. That’s how we can tell whether the alternate earned its place in the design.
