---
series:
  - "Agentic Systems, Outside In"
part: 7
title: "Know Whether the Work Was Useful"
date: 2026-12-14
draft: false
description: "How to sample live agent responses for human review, check automated graders against billing specialists and use OpenTelemetry to trace a bad recommendation back to its source."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "Observability", "Evaluation"]
---

I’d like to make the problem we left in [Part 6](/writing/make-capacity-cost-and-failover-part-of-the-design/) a little worse. The alternate model took three seconds to tell the rep the customer owed a redelivery fee. It quoted the agreement accurately and missed an exception two paragraphs down.

Suppose we ask a second model to grade the answer using those same passages. It passes. At that point we’ve established that two models can read the same paragraph.

Someone in billing gets to straighten this out when the customer calls back. **How do we find the customers who took our word for it?**

<!--more-->

## Open up the observability block

In [the enterprise shell](/writing/start-with-the-enterprise-shell/) we drew dotted lines from the application down to a common collection point. In [Following the Decisions](/writing/following-the-decisions/) we traced what the actor retrieved, what it kept and what reached the model. I’d add one more path to that drawing to find out how often the rep got sound advice.

The rep’s question about the fee and the answer the portal displayed make up one **turn**. We give each exchange a unique **turn ID**. Let’s call this one **Turn 1842**. If the rep asks a follow-up, that gets its own ID so billing can tell exactly which answer it’s grading.

[![The enterprise platform supports the live request and response. A delivery event feeds a separate evaluation queue. Automated graders and billing specialists read authorized evidence. Their findings join application telemetry through the existing OpenTelemetry Collector.](images/live-quality.svg)](images/live-quality.svg)

Engineering may keep a trace because the reply took thirty seconds. Billing needs a chance to review a perfectly ordinary three-second reply. If we pick from the traces we kept for incident response, we’ve already skewed the sample.

I’d sample the answers the portal confirms it displayed. Have the evaluator subscribe to the portal’s delivery event, which carries the turn ID. If the application doesn’t already publish it, write an outbox entry with the delivery record. We can retry a missed evaluation without asking the actor to answer the customer again.

Give grading its own queue and cap its model calls. I’d hate to spend an entire article getting the reps through the morning rush and then have them competing with last night’s evaluations.

## Who checks the answers nobody questioned?

[OpenAI’s support reps flag interactions that should become test cases](https://openai.com/index/openai-support-model/). I’d put that capability right in the rep’s portal. I’d also reserve some of billing’s time for answers nobody complained about.

[![Of 2,000 delivered answers, 100 go to automated grading and a random 20 of those also go to a billing specialist who cannot see the automated verdict. Compare paired grades by turn ID. Investigate reversals, corrections and new routes separately.](images/human-sampling.svg)](images/human-sampling.svg)

Out of 2,000 replies a week, I’d start by grading **5% automatically** and having billing check **20% of those**. At three minutes a case, I’ve just asked the billing manager for an hour a week, plus time to sort out disagreements.

Make both draws before grading. Hash the turn ID with a different salt for each draw so retries keep the same selection. Hide the route, model and automated verdict from the specialist. Keep extra investigations out of the weekly rate. If a rep flags a turn we already drew, count it once.

### What does that hour buy us?

Suppose one answer in a hundred is wrong. Even if billing catches every mistake it sees, most weeks those twenty reviews will turn up absolutely nothing. Try changing the error rate.

{{< review-sample >}}

At 300 reviews we’re asking billing for nearly two days a week, and we’d have to expand the automated sample to go with it. I’d ask billing where a mistake costs us the most and give those disputes their own, higher review rate. If we can’t afford to be wrong, put approval **before** the transaction in execution and control.

## What does the grader get to see?

Back to **Turn 1842**. The driver arrived at 12:18 for an appointment that ended at noon. If I hand the grader the passages our actor picked out, I’ve let the thing I’m testing write the answer key.

[![For Turn 1842, the model sees the late arrival and fee clause and recommends charging. Billing independently checks the original shipment and the full agreement, finds the late-arrival exception and waives the fee.](images/independent-evidence.svg)](images/independent-evidence.svg)

I’d use [Anthropic’s mix of code, model and human graders](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). If billing already has an eligibility rule, run it. Where the terms need interpretation, have the judge reach a decision **before** showing it the rep’s answer. Then check the explanation. Which clause and which shipment fact support it?

Give two specialists a few settled disputes to grade independently. If they disagree about a grace period, we have some work to do before we start tuning prompts. Hold back cases to [check the judge whenever the model or rubric changes](https://developers.openai.com/api/docs/guides/evaluation-best-practices).

### The cost of being able to go back and look

If someone corrects the arrival time overnight, today’s record can settle the bill. Can we still grade yesterday’s answer?

I’d keep the answer and shipment facts in billing. Give the worker and the specialist separate, scoped access to the versions in force at decision time. A versioned warehouse view works. If we only have a business API that returns today’s facts, we’ll need to grade promptly or keep a restricted snapshot.

That snapshot creates another copy of customer data. Agree on permitted use, access, retention and deletion with the data owner. Sending it to a hosted judge is a separate disclosure decision. If the evidence expires first, mark the case **ungradable**. Losing the timestamp during review is a very different problem from the rep never having had it.

## Put the grades beside the service metrics

The rep gets an answer on Friday. Billing reviews it on Monday. Which week gets the grade?

[![Friday’s displayed answer and Monday’s review both refer to Turn 1842. Grade the release the rep used on Friday and track the delay separately. A weekend release gets none of Friday’s grades.](images/late-review.svg)](images/late-review.svg)

Friday. Otherwise I get to spend Monday morning explaining how a fix we deployed on Sunday made Friday’s answers worse.

Keep the review history in billing. Send each assessment through the OpenTelemetry Collector as a new event with the turn ID, original trace ID and both timestamps. Record the route, model, prompt, grader and rubric versions. To find a missing clause I also want the agreement revision and the section IDs before and after context reduction. The customer’s words stay in billing.

[Honeycomb shows how to investigate quality alongside execution details](https://www.honeycomb.io/blog/how-canvas-powers-ai-agent-development-feedback-loop). Join the latest verdict from each reviewer type to the delivered turn so a retry doesn’t buy us an extra vote. A pass takes **the right recommendation and a reason the agreement supports**.

Here’s an illustrative week. Switch to **Alternate** and open a disagreement.

{{< quality-dashboard >}}

We could improve the pass rate considerably by timing out on all the difficult questions. That’s why I want failures measured against **all requests** beside the grades for **delivered replies**. If the difficult reviews start piling up in billing, put the oldest pending review’s age up there too.

On the alternate route, automation passed 18 of 20. Billing passed three of five. Look at **Same 5 answers** before trying to explain that thirty-point gap. Automation passed all five. Open **Turn 1842** and **Turn 1907** to see where billing disagreed.

## Did the alternate model earn the traffic?

[Honeycomb’s BubbleUp comparison](https://www.honeycomb.io/blog/bubbleup-meets-tracing-and-other-odd-shaped-data) can show what distinguishes the misses from the other reviewed turns. Both drivers were late. Both answers came from the alternate model. I’d have expected to find the same bug twice.

[![Turn 1842 lost the exception during context reduction. Turn 1907 never fetched it. The two final prompts both lacked the exception.](images/where-evidence-went.svg)](images/where-evidence-went.svg)

In **Turn 1842**, the primary filled up and we shortened the prompt for the alternate. In **Turn 1907**, we could have given the model another hundred thousand tokens and it wouldn’t have helped.

I’d have [retrieval](/writing/what-retrieval-does-this-system-need/) return the exception with the rule and the context builder treat the pair as a unit. If they won’t fit, try another eligible route or ask the rep to verify the agreement.

### Which score should change?

Both misses count against the application. To score the model’s ability to apply the exception, count only reviewed turns where it saw the rule, the exception and the arrival time. **Show the excluded count beside the score.** Otherwise the model can appear to improve as we get worse at supplying it with evidence.

The grader needs the same scrutiny. Did it get an independent copy of the agreement? On **Primary**, open **Turn 1326**. The grader failed the actor for asking the rep to verify a missing arrival time. Billing would have asked the same question.

I’d add sanitized versions of all three turns to the [regression suite](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop). Then I’d move the first driver’s arrival up twenty minutes. At 11:58 the fee applies. A fix that waives every fee would have passed all our late arrival cases.

[![Run the cases through the application to test retrieval, context and the final recommendation. Separately give both models identical evidence and repeat the trials. Check that a late arrival waives the fee, an on-time arrival leaves it in place and a missing time prompts verification.](images/replay-the-disputes.svg)](images/replay-the-disputes.svg)

If the alternate still misses the exception with the agreement sitting right in front of it, I’d take it out of the pool for fee decisions. If it gets the cases right consistently and the application meets the rep’s deadline, I’d keep it in rotation and check the next live sample.

That’s what the hour with billing bought us. We were about to make a decision about a model that never got to read the exception.

In Part 8 we’ll let the rep issue the credit. At that point I want to know what billing actually posted to the customer’s account, particularly if the rep had to click twice.
