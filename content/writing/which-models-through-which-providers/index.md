---
series:
  - "Agentic Systems, Outside In"
part: 4
title: "Which Models, Through Which Providers?"
date: 2026-12-13
draft: false
description: "Choosing the capabilities inside the probabilistic core: managed models, direct APIs, self-hosting, task routing and when fine-tuning earns its ongoing cost."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Models", "Enterprise Architecture"]
---

“Which model should we use?” sounds like a question we can answer from a leaderboard. By the time we have worked through the enterprise shell and execution layer, we have enough information to give a more useful answer. We know what the application must accomplish, what information it can obtain and who will be responsible for keeping it running.

My starting point for enterprise language-model work is the organization's established managed model service, with an unmodified model that meets the task. That can include closed or open-weight models. I would want a concrete reason to introduce another provider, operate model serving ourselves or take responsibility for a fine-tuned derivative.

The interesting work is establishing what meets the task, and recognizing when that starting point stops being the right answer.

<!--more-->

## Choose the capability before the model

In the introduction, I called this layer the **probabilistic core** because it can contain more than a language model. An application may interpret a conversation, classify a document and predict a quantity during the same workflow. Those jobs do not have to use the same mechanism.

For the delivery example, interpreting “sometime after I get back next week” may suit a language model that can ask for clarification. Estimating the probability of a delivery arriving late may suit an existing prediction service trained on operational history. Once the customer has selected a date, checking it against available slots belongs in the business service we already have.

| Work the core needs to do | My starting choice | What would change it |
| --- | --- | --- |
| Interpret requests, resolve ambiguity and choose among tools | A capable managed language model with the required tool and output support | A smaller model demonstrates equivalent task quality, or a specialist capability is required. |
| Assign text to a bounded set of categories | An existing classifier; otherwise compare a zero-shot classifier with the language-model baseline | Categories overlap, require substantial context or change too often for the simpler approach to remain reliable. |
| Predict a quantity or likelihood from structured history | An established statistical or ML prediction service | The existing model lacks the relevant inputs or no longer performs adequately on current work. |
| Extract fields from documents | The enterprise's document-processing capability, with a language model where interpretation is needed | Layout, language or document variation defeats the existing extraction path. |

These are starting choices to evaluate. [Zero-shot classification](https://huggingface.co/docs/inference-providers/tasks/zero-shot-classification), for example, can score supplied labels without task-specific training, but the label wording and the actual documents still affect its usefulness. An agent does not need a conversation with a large model to obtain every intermediate result.

## Establish a useful baseline

I would begin the language-model comparison with a capable model already available through the enterprise platform. Establish whether the application can do the work with good context and well-defined tools. Then compare smaller or cheaper candidates against that baseline. Starting with an underpowered model makes it harder to distinguish a model limitation from missing evidence or an unclear task.

Use representative inputs, including ordinary cases, ambiguous requests, incomplete records and the cases where a wrong answer is expensive. Define success in business terms: the correct disposition, required fields preserved, an appropriate clarification, or the right tool with valid arguments. A plausible paragraph is not an acceptance criterion for updating a delivery.

Measure the whole turn as well as individual calls. A candidate might produce text quickly but need more exchanges to reach a valid operation. Another might cost more per call and finish the task sooner. Record task success, correction or escalation rate, end-to-end latency and cost per completed task. Repeat cases where variability matters, and keep a held-out set for comparing changes without tuning everything to the test.

The candidate is a model version plus its prompt, context preparation, tool definitions and execution settings. Keep that combination identifiable. If we change all of them while comparing two providers, we will have very little basis for explaining the result.

## Start with managed access, then justify the departure

Using the enterprise's model service lets us inherit an established operating relationship: access management, billing, support and a place to investigate failures. Services such as [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html) and [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/deployments-overview) provide access to model catalogs, although deployment options and capabilities vary by model. Select the actual model and deployment combination against the requirements.

![Three model-access arrangements. An enterprise model service operates model serving within the existing platform relationship. A direct vendor API introduces a separate service relationship. Team-operated serving adds responsibility for the engine, capacity and model rollout. All return results to the same application boundary.](images/model-operating-choices.svg)

I would move to a model vendor's direct API when a needed capability, version, service arrangement or measured economic advantage is unavailable through the existing platform. The vendor still operates model serving. We take on another integration and operating relationship: credentials, network access, usage tracking, incident escalation and the relevant data-handling terms. A feature gap that materially improves delivery can justify that work; a preference for a particular SDK usually cannot.

Open weights give us another set of options without requiring us to run GPUs. A managed provider can serve an open-weight model. Before selecting it, I want a clear source, license, version, documented limitations and enough evaluation evidence to support this use. The depth of that evidence and the available support vary considerably. A catalog listing does not settle those questions. [Model cards](https://huggingface.co/docs/hub/model-cards) are a useful starting point for provenance and reported evaluations.

I would consider operating the serving stack when required isolation, disconnected operation, unusual runtime control or measured sustained demand makes managed access a poor fit. Then the platform team needs to own model loading, capacity, serving-engine updates, rollout, recovery and performance under the expected mix of requests. Running Kubernetes already helps with deployment; it does not supply experience tuning a model-serving workload. The choices exposed by engines such as [vLLM](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) illustrate that additional work.

For the economic comparison, include idle capacity, headroom, recovery capacity and engineering time. Cheap hardware at full utilization is not a useful estimate for a service that is mostly quiet and must absorb a morning surge. A specialized, steady workload with a capable platform team can produce a different answer. That is the evidence I would want before taking on the serving stack.

## Route known tasks before trying to predict difficulty

My initial design uses an explicit model choice for each known task. The workflow already knows whether it is classifying an incoming item, interpreting a conversation or generating a final explanation. Use that information before adding another model to decide what kind of work this is.

Keep this selection in application configuration or a small library at the model-call boundary. It does not need to become a separate routing service. The actor supplies its context and task; a provider adapter handles the selected endpoint's request format and returns a result the actor can use.

![Actor and context builder call a task selector and provider adapter. The selector uses known task types by default, with an optional evaluated classifier for mixed inputs. Adapters reach an enterprise model service, direct API or team-operated endpoint. Results return to the actor, and all stages feed shared observability and evaluation.](images/task-and-provider-routing.svg)

A classifier becomes useful when genuinely mixed work arrives through the same path and separating it changes cost or quality enough to matter. Start with clear categories and an explicit uncertain outcome. Evaluate mistakes at that boundary: sending a complex request down a cheap path may cost more in corrections than the routing saves. A score or a model saying it is confident is not enough; thresholds need evidence from representative cases.

For uncertain cases, route to the more capable evaluated path or ask for the missing information. Escalation from a smaller model can also work when we have a dependable signal, such as failed field validation or an explicit unsupported category. Silent errors are harder. Running a cheap model first and a stronger one after it only helps when enough work safely finishes on the first path.

[Anthropic's routing pattern](https://www.anthropic.com/research/building-effective-agents) describes this separation of task categories and specialized handling. Our architectural decision is whether the application has categories reliable enough to make the additional route useful.

Provider adapters should preserve the capabilities we selected the model for. A shared request interface can normalize authentication, errors and basic message handling while still exposing needed provider features. Switching endpoints does not establish equivalent behavior: prompts, tool schemas, context limits and result handling need to be checked against the replacement.

This gives us a place to use more than one provider when necessary. In Part 6, **Make Capacity, Cost and Failover Part of the Design**, we will return to this drawing and ask which endpoint can perform the task acceptably under load or during an outage. That can change the model shortlist, provider mix, routing placement and capacity we reserve. We will need to establish that fallback models preserve the required behavior, that alternate endpoints have usable capacity and sufficiently independent failure paths, and that interrupted work can resume without repeating business effects. The choices here establish task suitability; capacity and recovery requirements will help determine the final arrangement.

## Improve the context before changing the weights

When the baseline disappoints, inspect a failed task before proposing training. Missing current information calls for better context or retrieval. Ambiguous instructions call for clearer instructions and examples. An overloaded tool interface calls for better tools. Fine-tuning does not repair a stale delivery record or make a timed-out business operation safe to repeat.

My first optimization pass would remove irrelevant context, keep useful examples, select only relevant tools and test a smaller model where the task allows it. For repeated prompt material, evaluate the provider's caching support. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) can reduce repeated processing cost and latency, but its economics depend on reusable prefixes and actual cache hits. It does not remove that content from the model's context requirements.

Fine-tuning can reduce the examples and instructions needed in each request. That is a legitimate potential benefit, particularly at substantial volume. Compare it against the best untuned baseline, including caching, and include preparing the data, training, evaluating, hosting and maintaining the derivative. [Microsoft's training guidance](https://learn.microsoft.com/en-us/azure/foundry/fine-tuning/overview) describes both prompt-overhead reductions and the additional lifecycle costs.

I would consider fine-tuning for a recurring, well-defined behavior that remains inadequate after those improvements, or when measured volume supports a material lifecycle saving. Examples might include specialized extraction conventions, consistent tool selection or moving a stable task to a smaller model. We need suitable examples and an evaluation set that exposes regressions beyond the narrow behavior we are improving.

That choice makes us responsible for evidence about the changed model. Retain the base model's documentation as provenance, and document the derivative's data, behavior, limitations and results. The original model card cannot establish what our changes did. Managed training can remove infrastructure work, but someone still owns the dataset, regression checks, releases and the next update.

Hosting and customization remain separate decisions. We can use an unmodified open-weight model on our own infrastructure or a fine-tuned model served by a managed provider. Choosing one does not require choosing the other.

## What changes on the drawing

We now have specific capabilities inside the probabilistic core, an evaluated model and configuration for each task, and a deliberate route to whoever operates it. The surrounding actor still owns context construction and execution. Business effects still pass through the interfaces established in the shell. The shared telemetry records which model and configuration contributed to the outcome.

For the initial enterprise design, I would expect a small set of task-specific choices using existing managed services. New providers, learned routing, self-hosting and fine-tuning each need to solve an identifiable problem worth their continuing cost. The useful answer to “which model?” includes why it fits, how we established that, and what evidence would make us replace it.

Next we will examine the information we supply to that core: when existing business interfaces are enough, when we need retrieval, and how to build a retrieval path the team can keep useful.
