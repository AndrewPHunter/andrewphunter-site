---
series:
  - "Agentic Systems, Outside In"
part: 1
title: "Agentic AI Is Still Enterprise Software"
date: 2026-12-11
draft: false
description: "What does 'it depends' actually depend on? Designing agentic systems around the enterprise, the team and the work, with a probabilistic core inside familiar architecture."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Distributed Systems", "Enterprise Architecture"]
---

It depends.

Give an experienced technical architect a standard problem statement and you will hear that before you hear a solution. Ask how to build an application that helps customers reschedule deliveries, or an agent that works through a project intake, and the questions start arriving. What already exists? Who will build it? Who will keep it running? How much work does it need to handle, and what does a mistake cost?

Those answers can change the architecture considerably. Two companies can hand us almost identical problem statements and need different solutions. One has a platform team, reliable business interfaces and an established way to operate asynchronous work. The other has a small application team, a collection of scheduled jobs and a vendor system that only exchanges files overnight. Both need the delivery moved. They have very different starting points.

That is what I want to explore in this series: what the answer depends on, how we make the choice, and what we take responsibility for when we make it.

<!--more-->

## The organization has to live with the answer

A whiteboard is a forgiving place to introduce a new platform. It does not show the engineer learning how to recover it at two in the morning, the team maintaining another deployment pipeline, or the integration that turns out to have three different meanings for “customer.” Those things become quite visible once we try to deliver the application.

Architecture has to account for the existing estate, the team's skills and technology focus, and the organization's ability to deliver and operate what we design. A technically sound choice can still be a poor fit if it commits the business to work it cannot sustain. Equally, an existing platform can be the wrong place to force a new workload. We need to understand both the value of reusing what is there and the cost of working around its limits.

Consider recovery. We already know the application needs a way to recover its work and state. The interesting decision is how much interruption and lost work the business can tolerate, what recovery capabilities already exist, and whether the team can actually carry out the plan. An internal process that can rerun tomorrow has different needs from a customer service that has to keep working throughout the day. A second region might be justified. It might also buy us a complicated operating problem without solving a meaningful business one.

These are the choices that get a system into production and keep it useful there. The return on the investment depends on the application surviving contact with ordinary work, ordinary failures and the people who will maintain it after the original project ends.

## Agents find the gaps

Enterprise AI brings a remarkable number of these concerns together. An agent may need information from several systems, carry work across multiple exchanges, call services with different failure behavior and decide what to do with an incomplete result. That makes it an effective stress test for the organization's technical maturity.

If nobody knows which source owns the current delivery date, the agent inherits that uncertainty. If the integration can update an order but cannot tell us whether a timed-out request succeeded, the agent inherits that problem too. A successful demonstration can conceal both until the application encounters the conditions people deal with every day.

In [Agents in Production](/series/agents-in-production/), I worked through the engineering underneath that behavior: distributed systems, data ingestion and ETL, actor patterns, observability and evaluation. We need to prepare information, coordinate work, recover partial failures and understand whether the result was useful. Putting those pieces together takes us through some of the hardest parts of enterprise architecture.

Software making decisions is familiar territory. We have been building systems that route work, evaluate conditions and take actions for decades. The useful questions concern the work this application needs to do, the information available to it and how reliably the whole arrangement can deliver the intended result. That gives us somewhere practical to start.

## Three layers, with a probabilistic core

My starting point is an enterprise system with a **probabilistic core** inside it. I want a name that lets us discuss the capability without making “AI” stand in for every component and every decision.

That core might use a large language model, a small language model, a zero-shot classifier or a prediction model. It may interpret a request, classify an item, estimate something or help choose the next step. We could put a fuzzy-logic expert system from the 1990s in that position and much of the surrounding architecture would still hold. The useful common ground is the work of interpreting information and reaching a usable judgment, with results we need to evaluate in the context of the task.

The particular mechanism matters when we choose and implement it. At this level, I want enough room to ask what capability the application needs before deciding that every problem requires a conversation with a large language model.

![Three nested layers: the enterprise system surrounds execution and control, which contains the probabilistic core. Enterprise capabilities include identity, interfaces, delivery and recovery. Execution includes actors, state and coordination across synchronous, asynchronous and batch work. The core includes context, models, classification, prediction and interpretation. Dotted lines from all three layers lead to shared observability and evaluation below.](images/three-layers-probabilistic-core.svg)

The **enterprise system** is the environment we are designing into. It includes the business interfaces and shared capabilities the application relies on: identity, delivery, connectivity, data access and recovery. We begin by understanding what is available, what is dependable and what we will need to add. The team's ability to operate those additions belongs in the same conversation.

The **execution and control system** carries the work. Actors receive requests, maintain the state needed to handle them and coordinate with other components. Work can be synchronous, asynchronous or batched. If the customer has not supplied a new delivery date yet, something has to remember where the request stands. If a service fails halfway through, something has to establish what completed and what remains. Those needs shape our framework, persistence and hosting choices.

The **probabilistic core** contributes within that execution. It could interpret “after I get back,” recognize the kind of request being made or estimate a useful outcome from the available information. The application supplies what it needs and uses its result to continue the work. We can then ask whether the chosen model does that job well enough, how long it takes, what it costs and what happens when it cannot provide a useful answer.

Observability crosses all three layers. We need to follow a piece of work through the application and understand where it spent time, which information it used and what happened as a result. Evaluation gives us a way to examine the quality of the core's contribution and the outcome of the task. The collection path belongs in the first drawing; we can deepen what we collect and assess as the design develops.

## What we will work through

We will start outside and work inward, using a connected example to make the decisions concrete. We will look at what belongs in the enterprise shell, how much of the application a framework should own, where the actors run and how we preserve useful options as the tooling changes.

Then we will work through the core: choosing models and providers, deciding what information needs to be retrieved, and understanding the consequences of hosting or customizing a model ourselves. Capacity, cost and failure recovery will bring those choices back together. An alternate provider only helps if it can accept the work and produce a result the application can use. A smaller model only saves us something if it still completes the task well enough.

I will use general architectural models and specific examples throughout. I will choose clarity and insight over pedantic terminology. The point is to understand how a decision changes the system and the work required to support it. We will spend time on distinctions that change the answer and use familiar patterns as a foundation we can build on.

By the end, you should be able to take a problem statement, identify the constraints that matter and explain a coherent solution: why it fits this organization, what the team will have to own and what would make you choose differently. You should also be able to recognize when more complexity is earning its place and when a simpler arrangement will do the work.

That is the confidence I want this series to build. Enough understanding of the system, the people and the consequences to say “it depends,” then have a useful conversation about exactly what it depends on.

Next, we will start with the enterprise shell and the capabilities we can inherit before adding anything new.
