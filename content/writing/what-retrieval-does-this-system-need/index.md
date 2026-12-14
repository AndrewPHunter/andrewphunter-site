---
series:
  - "Agentic Systems, Outside In"
part: 5
title: "What Retrieval Does This System Need?"
date: 2026-12-13
draft: false
description: "Choosing the information path an agent needs: business APIs, enterprise analytics, supplied context or document retrieval, and how much preparation and search the team should operate."
type: application
category: applications
tags: ["AI", "Architecture", "Agents", "RAG", "Search", "Data Engineering"]
---

For most business processing, I would expect to get about 80 percent of the way there with business APIs and BI. Ask whether Friday has an open delivery slot and the scheduling API has the answer. Ask how often we miss Friday deliveries and the BI layer already has the definition of a missed delivery. The agent can use both through the interfaces we drew in the enterprise shell.

Now ask why a customer was charged for a second delivery attempt and whether they qualify for an exception. Billing owns the charge. If it also owns the eligibility decision, call billing. If the exception is written into a carrier agreement, the rep needs the applicable clause as well as the charge. That is the point where I would add document retrieval.

For most enterprise document retrieval, I would expect a capable model with access to BM25 full-text search to be enough. The reason has as much to do with who writes the query as it does with how the index ranks a passage.

<!--more-->

## Give the actor two operations

The customer says, “I was at work when the driver came. Can they charge me for coming back?” The actor already has the shipment reference. Give it a search operation that accepts that reference and terms the model chooses. The retrieval service uses the shipment to resolve the applicable agreement and effective date, checks the caller’s access, and uses [BM25](https://learn.microsoft.com/en-us/azure/search/index-similarity-and-scoring) to rank the eligible sections against the model’s search terms. Each hit carries the heading, an excerpt and a reference to the section in that revision.

Suppose the model searches for *redelivery fee* and finds a clause headed *Reattempt charges*. The excerpt says “subject to the exceptions in Schedule B.” The second operation is a read by section reference under the same access checks. The actor can open Schedule B directly. If the first search turns up only a heading, the model can use the agreement’s own term, *reattempt*, to narrow the next query.

What I take from [Anthropic’s account of how Claude Code searches a repository](https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start) is that the first result can teach the model what to look for next. In our application the hosted actor calls a scoped search API. The model supplies the vocabulary, reads what comes back and decides whether it has enough evidence. Once it uses that evidence to explain the charge, we have retrieval-augmented generation. BM25 supplies the retrieval in this design.

## Publish sections the actor can read

Those two operations tell us what ingestion has to produce. For the agreement, I want each clause addressable by document, revision and section, with its heading and any references intact. A short policy can travel whole. A table row needs its units, column headings and qualifying footnote. Let the source layout do most of the work of choosing chunks. The preparation mechanics are in [Before the Model Can Answer](/writing/before-the-model-can-answer/).

Start by asking the agreements team where a signed amendment goes. If enterprise search already follows that repository, try searching for the revised clause and opening Schedule B under a rep’s permissions. If both work and the superseded revision drops out of current searches on time, expose those operations through the existing service. Where the team needs a new ingestion path, I would choose it on operating responsibility.

| Arrangement | Where I would use it |
| --- | --- |
| Managed text index | My starting choice for a new index on Azure. An Azure AI Search indexer can pull from Blob Storage. If the standard parser drops the table footnotes, our pipeline can prepare the sections and push them into the same managed index. [Azure AI Search indexers](https://learn.microsoft.com/en-us/azure/search/search-indexer-overview) |
| Fully managed knowledge base | Bedrock Managed Knowledge Bases operates ingestion through retrieval and includes embeddings and reranking by default. I would buy that bundle when it handles our sources well and the operating work saved earns its price. [Bedrock managed knowledge bases](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) |
| Self-hosted search | For a team already operating Elasticsearch, a worker can extract sections with a format-specific parser or Apache Tika and publish revisions to the cluster. The team controls parsing and ranking and owns upgrades, capacity and recovery. [Apache Tika](https://tika.apache.org/) · [Self-managed Elasticsearch](https://www.elastic.co/docs/deploy-manage/deploy/self-managed) |

![Agreement revisions become versioned, access-scoped sections in a full-text index. The actor issues a search, inspects hits and reads a section or refines its query. Both paths report to shared observability.](images/preparation-and-retrieval.svg)

## Change the architecture where it misses

I would ask reps for real fee disputes and the clauses they use to settle them. Run the actor on those questions with the call budget and response time we can afford. A correct answer after six searches may be perfectly acceptable for a contract analyst and too slow for a rep with a customer on the phone. Trace the terms the model tried, which clauses search returned and which sections the actor actually read.

If Schedule B is missing even when we request it by reference, fix publication. If it’s present but gets buried because two carriers use the same terms for different rules, check the agreement scope. Both failures survive an upgrade to semantic search.

Embeddings earn a trial when the applicable section is indexed and eligible, yet repeated searches miss it because the language of the request stays too far from the language of the document. Run vector and lexical search together on those cases and see whether the combined candidates recover the clause within budget. Adding that path means embedding document revisions as they arrive and embedding queries when they run. Reranking solves a different observed problem. If BM25 routinely puts the clause in the shortlist but related sections crowd it out of the few passages the actor sees, score that shortlist against the question. We can test a reranker on BM25 results alone.

For the fee workflow, the design I would take into production is billing for the charge, versioned agreements behind a BM25 search-and-read API, and a model that can follow a reference through to the exception. The rep gets the charge, the explanation and the clause they can open with the customer on the line. If that path handles the team’s real disputes within their deadline, the retrieval design is complete. In Part 6 we will size that path in searches, section reads and model calls per completed dispute.
