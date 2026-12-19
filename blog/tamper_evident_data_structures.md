# Tamper-Evident Data Structures

19 December 2026

Going a bit more academic today - once we've measured and stored something, how can it be reliably and repeatedly checked for integrity after the fact?

## Overview

What I've read and written about so far has the implicit notion that compute governance/monitoring/accounting has to be _carried out_ at some point with some level of rigor. This process could be very cumbersome given the scale of data that could be involved - and even the best monitoring ceases to be useful if metrics/evidence are infeasible in practice.

The [Crosby and Wallach (2009) paper](https://www.usenix.org/conference/usenixsecurity09/technical-sessions/presentation/efficient-data-structures-tamper-evident) presented at the USENIX Security Symposium outlines how a "history tree" and aggregation therein can be used to represent an append-only log that needs to be checked on request - both for content and consistency with past versions of the log. Two extensions to this make it more useful - commits (the tree's state) can be hashed and compared against later commits for consistency, and the data-bearing content (leaf nodes) can also include attributions that can be aggregated or searched against. In this way, the log doesn't say "I'm correct" but allows for inspection by third-party auditors.

## History Tree

A "history tree" is a Merkle tree - the data of the tree is stored on the leaf nodes and the root node stores a hash of the subtree - which forms the basis for this tree to be **tamper-evident**. As with all trees - paths to leaf nodes for access are `O(log n)` and efficient. How is this tamper-evident? Let's say at `t1`, one event has occurred and that event is stored at leaf node I1, and the state is "committed" as C1, hashed, and stored as a "snapshot". At `t2` another event is stored at leaf node I2 and committed/hashed at C2. At this commit, we can now hash the subtree at I1 and verify it matches the hash we got before at the previous snapshot. Any data tampering for the content of I1 would be evident in the hash when computed.

## Aggregation

At any time on a commit or snapshot, we can use the otherwise inert internal nodes to indicate important additional details. Let's say that node I1 or others in its subtree are "important", and we want to search for them later. We can mark an internal parent node of I1 with an attribute (say a boolean flag), and allow the commit/hash process to aggregate and store this flag - so when we query the snapshot later we can see that that subtree's nodes have certain content or attributes.

## Applications

The authors provided a `syslog` implementation of this which performed well (~2k events/s) on a single core CPU, and they mention they'd expect to see improvements from concurrently and transactionally handling this as a modern logger would today. I'm personally most interested in how this is/could be represented in a database system - most databases are centered around similar notions of transactions, commits, and ongoing asynchronous processes to manage/optimize state. If a database could natively show *proof* of data consistency rather than have it be implicit, I'd be interested to see how far that concept could go - which could make compute verification an easier problem to solve/integrate with existing systems.

## References

- Crosby, S. A., & Wallach, D. S. (2009). Efficient Data Structures for Tamper-Evident Logging. *Proceedings of the 18th USENIX Security Symposium*. https://www.usenix.org/conference/usenixsecurity09/technical-sessions/presentation/efficient-data-structures-tamper-evident (PDF: https://www.usenix.org/legacy/event/sec09/tech/full_papers/crosby.pdf)
