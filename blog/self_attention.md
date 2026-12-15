# GPT Part 2 - Self-Attention

14 December 2026

## Picking back up

In the [last post](/blog/gpt_1) based on Karpathy's ["Let's build GPT"](https://www.youtube.com/watch?v=kCc8FmEb1nY) walkthrough, I laid out some of the central language model constructs that comprise GPT - tokenization, vocabulary, embeddings, and a brief mention of self-attention. The GPT architecture is centered around self-attention as the mechanism upon which coherent predictions are made that perform much better than simpler MLP-like operations. This post will further investigate those key constructs as foundational to how GPT works.

## Key elements

Each of these constructs support the idea of self-attention - that tokens in a batch of blocks influence each other or communicate between each other intrinsically, a characteristic of language that can be leveraged for an architectural approach.

- **Key**: A (B, T, head_size) tensor produced by an input (B, T, C) tensor that represents the _intrinsic_ "content" of a given input
- **Query**: A (B, T, head_size) tensor produced by an input (B, T, C) tensor that represents the _desired_ related "content" of a given input
- **Value**: A (B, T, head_size) tensor that represents the input tokens in the native dimension of the head's size, rather than operating on direct token values
- **Attention "Head"**: The collection of layers that produce key, query, and value tensors - and crucially performs a dot product between keys and queries to establish token relationships. Each of the key, query, and value layers are updated during training.

## "Interaction" between tokens 

The key and query tensors represent semantically important concepts. Let's assume that the output key and query vectors for two different token positions are similar (the vectors themselves point in a similar direction). The central operation in the attention head is a *dot product* - a multiplication of the magnitude of each vector and the cosine between them; high positive values indicate very similar "meanings". For these key and query vectors, "dotting" them produces a (T, T) matrix that will produce a high value for related tokens in the output of the attention head, which is richer than an aggregation/average of tokens. This output aggregation is then multiplied against the value tensor and transformed into logits to produce an additional level of depth.

This key concept of communication between tokens being data-dependent is further optimized with cross-attention, multi-head attention, and various optimizations around the full transformer architecture (which I likely will not define further in this blog).

## Model depth and other characteristics

Self-attention adds depth to what is otherwise a simple set of direct layers - and creates both challenges for optimizing forward/backward passes but also opportunities for measuring model/compute operations. The distinct choices of hyperparameters, how data is batched, and how layers are constructed are high-level choices that appear to be valuable ways to mention the characteristics of a model for further investigation/identification. This sounds similar to approaches from the aforementioned (see my [Prologue post](/blog/prologue) from 11 Dec) [Shavit (2023)](https://arxiv.org/abs/2303.11341) which attempt to "fingerprint" training runs for verification - it will be interesting to follow up and see if we can "profile" ML operations the same way we can profile other processes.

## References

- Karpathy, A. (2023, January 17). *Let's build GPT: from scratch, in code, spelled out.* [Video]. YouTube. https://www.youtube.com/watch?v=kCc8FmEb1nY
- Shavit, Y. (2023). *What does it take to catch a Chinchilla? Verifying Rules on Large-Scale Neural Network Training via Compute Monitoring*. arXiv:2303.11341. https://arxiv.org/abs/2303.11341
