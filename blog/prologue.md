# Prologue

11 December 2026

Hi everyone - thanks for visiting my blog. Among other things, I'm a software engineer who's interested in lifelong learning and what that means as the world changes rapidly - particularly in regard to machine intelligence.

## What this blog is (maybe) going to be about

Lately I've been interested in following the progress of AI capabilities more closely than before. This intersects with personal and public concerns like AI governance, geopolitical competition, domestic economic impacts, and more - but the core issue and challenge of understanding the trajectory of progress as it occurs seems under-defined to me. My impression is that our current reported measures around models and their effects are inadequate. Benchmarks on narrow tasks/domains give insight into how AI will perform on defined tasks, and public reveals of AI milestones mark AI on a measuring stick next to humans, but don't tell the whole story.

What would be more valuable is a multi-faceted view of how AI is developed, trained, and used. At the frontier, opportunities for this seem hidden within the labs, making it difficult for people and decision makers to understand what's happening. We need a transparent look into the stages of AI development in order for everyone to reason about the implications of this technology.

## What I've found so far (compute verification)

What's out there on understanding AI capabilities is interesting - I've read mostly in the nascent area of compute verification/governance/monitoring. It seems that a small group of researchers are working towards better measurement of and response to AI development. [Shavit (2023)](https://arxiv.org/abs/2303.11341) and [Ord (2025)](https://arxiv.org/abs/2503.05705) reason about the challenges of verification of training and inference, and how interventions at various points along the journey are not necessarily comprehensive. Auditing/verifying declared compute in training runs is one thing, but how do we ensure that 1. there's no undeclared compute and 2. inference is accounted for? Inference is increasingly valuable in model development where pretraining isn't the only thing scaling - do the compute thresholds (in FLOPs) that represent the early attempts at regulation still hold water? (See [Rosenthal-Larrea and Finn (2026)](https://jolt.law.harvard.edu/digest/beyond-flops-shortcomings-of-flops-as-a-model-classification-metric-in-ai-regulation-1).) 

Dean and Larsen from The AI Futures Project published [*Pacing AI via Compute Reallocation*](https://pacing-ai.com/) (2026), which outlines a strategy about how allocating compute could represent a way to pace the frontier and defines main components of what would power this - logging, classification, and disclosure. My thought is there's a lot riding on "classification" here - we likely need lots of measures to be able to reliably classify what is capabilities R&D vs. other uses, which puts a lot on the proposed third-party auditors to verify.

The labs have a vested interest in remaining closed, and any oversight will require accomodations for secrecy for their business interests and for national security. How can they prove that they're acting responsibly and how can others verify in a closed environment? Dongming (Merrick) Hua's overview on zero-knowledge proofs in this [Fields Institute/UofT presentation](https://www.fields.utoronto.ca/talks/Lecture-16-Guest-lecture-Dongming-Merrick-Hua-Compute-Verification-Mathematics-AI-Safety) caught my attention - I'm hoping to spend some time with [Sun, Li, and Zhang (2024)](https://arxiv.org/abs/2404.16109) and [Thaler (2022)](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.pdf) soon to dig in further, but the idea of efficiently verifying compute in ways that are palatable to the labs seems like table stakes to me.

## What's next

I'll be digging deeply into this compute verification subfield to understand what the most promising areas are today, get an idea of which need more attention, and to determine how I can contribute in some individual capacity. I also want to understand broadly what the landscape is - revisiting my past notes on ML basics (Karpathy's [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html), 3Blue1Brown, etc.) will help, but I imagine some more resources about ML research and AI safety will be grounding in helpful ways.

My goal is to post something every day - no promises as to particular insight or depth as I'm learning - but hopefully this is a real view into picking up some new skills and knowledge.

## References

- Dean, R., & Larsen, T. (2026, November 17). *Pacing AI via Compute Reallocation*. https://pacing-ai.com/
- Hua, D. (2026, November 18). *Compute Verification* (Lecture 16, guest lecture). Fields Academy Shared Graduate Course: Mathematics for AI Safety, Fields Institute, University of Toronto. https://www.fields.utoronto.ca/talks/Lecture-16-Guest-lecture-Dongming-Merrick-Hua-Compute-Verification-Mathematics-AI-Safety
- Karpathy, A. (n.d.). *Neural Networks: Zero to Hero* [Course]. https://karpathy.ai/zero-to-hero.html
- Ord, T. (2025, February 12). *Inference Scaling Reshapes AI Governance*. arXiv:2503.05705. https://arxiv.org/abs/2503.05705
- Rosenthal-Larrea, S., & Finn, L. D. (2026, April 26). Beyond FLOPs: Shortcomings of FLOPs as a Model Classification Metric in AI Regulation. *Harvard Journal of Law & Technology, JOLT Digest*. https://jolt.law.harvard.edu/digest/beyond-flops-shortcomings-of-flops-as-a-model-classification-metric-in-ai-regulation-1
- Shavit, Y. (2023). *What does it take to catch a Chinchilla? Verifying Rules on Large-Scale Neural Network Training via Compute Monitoring*. arXiv:2303.11341. https://arxiv.org/abs/2303.11341
- Sun, H., Li, J., & Zhang, H. (2024). zkLLM: Zero Knowledge Proofs for Large Language Models. *Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security (CCS '24)*, 4405–4419. https://doi.org/10.1145/3658644.3670334 (preprint: https://arxiv.org/abs/2404.16109)
- Thaler, J. (2022). Proofs, Arguments, and Zero-Knowledge. *Foundations and Trends in Privacy and Security*, 4(2–4), 117–660. https://doi.org/10.1561/3300000030 (draft manuscript: https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.pdf)
