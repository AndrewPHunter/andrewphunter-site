---
title: "Three Patterns for Enterprise AI Agents"
date: 2026-12-18
draft: false
description: "How I choose between the Tool Loop, the Actor and the Orchestrator for enterprise AI applications."
image: "/images/three-patterns-for-enterprise-ai-agents/social-share.jpg"
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Enterprise Architecture"]
---

If you’ve read [Agents in Production](/series/agents-in-production/) and [Agentic Systems, Outside In](/series/agentic-systems-outside-in/), you may have noticed I made the same architectural decision twice. I started with an enterprise application, worked out what it was responsible for and then figured out where I could use a model.

I gave away my bias back in March when I [described an agent](/writing/agents-are-actors-with-intent/) as “an actor, with inference where the decision used to be.”

Quite a few teams start with a capable model and work out how to give it access to the enterprise. You can arrive at either design using the same framework and the same model. Follow the results of a tool call back through the application and you’ll see the difference.

I’ve taken to calling the three patterns I’m seeing the **Tool Loop**, the **Actor** and the **Orchestrator**. In the first, the model decides what happens next. In the second, the application does. The third is how I put them together.

<!--more-->

[![Three patterns. A model selects read-only queries through a harness. An application actor runs an established procedure. The two can work together when a model leads discovery and an actor coordinates the work.](images/who-chooses.svg)](images/who-chooses.svg)

## The Tool Loop

This is the model-first approach and often the first thing a team builds. Given a request and a set of tools, the model selects one and supplies the arguments. The harness runs it, adds the result to the working context and calls the model again. What comes back from any one of those calls can change the direction of the entire investigation.

Most of the teams I see using this pattern give the model permission to make changes as well. I think we’ve gotten into the habit of treating the coding agent as the reference architecture for an enterprise business agent. That goes a long way toward explaining why the Tool Loop dominates.

If I ask a coding agent to fix a bug, I’d be a little irritated if it came back with instructions on how to edit the file. I want it to make the change, run the tests and use what it learns to take another pass. In fact, I may learn more from the first change failing a test than I did from reading the code.

What we tend to leave behind when we borrow that architecture is the working environment. I can let the agent take a dozen passes at a change in a working copy, review the diff and throw the whole thing away.

Give a business agent a tool that issues a payment and the money may already be on its way by the time I get to review the result. I’d have much the same objection to giving my coding agent a connection to the production database.

[![The model chooses a query. The harness retrieves documents or looks up business records and returns the evidence to the model. Both paths are read-only.](images/direct-execution.svg)](images/direct-execution.svg)

For an enterprise business agent I’d start with the read-only Tool Loop shown here. It’s a good fit for the company ChatGPT, an internal expert system or an open-ended investigation. I can describe the information available to the business in considerable detail. I’d have a hell of a time anticipating all the ways somebody might go about finding an answer.

There are places where I’d accept direct execution. Sometimes the only integration between a handful of legacy applications is the person who has them all open on their desktop. If the business needs to automate that work now and the applications are due to be retired, letting the model operate them directly may be the only practical way to get there.

I’d call that a concession to existing technical debt. Every time we change the model, its instructions or its tools, we get to establish all over again that it can follow a procedure the business may not have changed in years. I’d put that cost up against the cost of implementing the procedure in code.

## The Actor

For an established business process, my preference is to start with [the actor responsible for seeing it through](/writing/the-agent-is-still-an-actor/). The actor receives a message, looks at the state of the work and decides what to do next. It may call a model several times in the course of doing that work. Each answer comes back to the actor, which knows what’s already been done, what’s outstanding and which decisions it can make at this point in the process.

[![The application actor receives a message and chooses when to consult the model, persist progress or call a business service. A later callback can resume the work independently of the model.](images/actor-first.svg)](images/actor-first.svg)

I particularly like this arrangement for work that outlives the conversation. The actor can record a reference before dispatch and use it to reconcile the outcome if a [call times out after the receiving system has done the work](/writing/the-tool-call-is-a-distributed-transaction/). It can [save its progress and resume](/writing/execution-control-and-continuity/) when the answer comes back, even if that happens to be tomorrow morning.

We have to understand the process well enough to implement it, including the interesting ways it can go sideways. For a financial transaction I’d like to be able to test the entire recovery procedure with the model turned off. I’d have a much harder time justifying the effort to anticipate every path someone might take investigating a discrepancy.

## The Orchestrator

I can have absolutely no idea which of a dozen business processes we’ll need when we start an investigation and know exactly how to execute every one of them.

The Orchestrator is itself an actor. It owns the overall request and can start any work we know needs doing while the Tool Loop investigates. As the findings come in, the orchestrator can delegate additional work to the actors that own those capabilities. It also knows who we’re still waiting on when the model decides it has a perfectly good answer.

[![An actor owns the original request. It starts required work and runs a model-led investigation. The actor uses the results to delegate further work and account for the outcome.](images/delegate-correction.svg)](images/delegate-correction.svg)

In my [AI on AWS lab](https://github.com/AndrewPHunter/ai-on-aws/blob/main/docs/architecture/orchestrator.md), the orchestrator sends every inquiry to intake for screening while the model works out what to ask a label expert. The model can read the expert’s response and ask a better question. Even if the orchestrator’s model is unavailable, [the call to intake still happens](https://github.com/AndrewPHunter/ai-on-aws/blob/main/agents/src/orchestrator/strands.ts).

I could have put “always call intake” in the prompt and spent a fair amount of time evaluating whether the model remembered to do something I knew we had to do before I’d even read the message.

The decision I’d spend time on is how much work to delegate. If the model has to walk a service through every step of a procedure, we’re still running that procedure in the Tool Loop. Give the whole procedure to an actor and I can change how we investigate a problem independently of how we correct it. The model may be quite good at recognizing the need for a correction without knowing the first thing about how to make one.

## Where I’d start on the whiteboard

I’d ask the people doing the work to walk me through it. I want to understand how much they can describe in advance, how much they have to figure out as they go and where they get the information they use to make those decisions.

I’m particularly interested in where two people go about the same job differently and whether the business cares. They may disagree entirely about where to start an investigation and agree down to the last detail about what has to happen before they can close it. That’s enough for me to start drawing the Orchestrator. The Tool Loop can follow either line of inquiry with read-only access. What the two people agree on tells me which work the Orchestrator has to see through and which actors it needs to involve.
