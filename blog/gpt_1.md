# GPT Part 1

13 December 2026

## Stages

Until now, I haven't devoted much time/effort to understand the internals of language model/transformer mechanisms that represent the newest evolution in AI, so I'm working through Andrej Karpathy's ["Let's build GPT"](https://www.youtube.com/watch?v=kCc8FmEb1nY) and ["Let's reproduce GPT-2"](https://www.youtube.com/watch?v=l8pRSuU81PU) videos and their associated repos ([ng-video-lecture](https://github.com/karpathy/ng-video-lecture) and [build-nanogpt](https://github.com/karpathy/build-nanogpt)) to give myself enough depth here. First up - tokenization, embeddings, and the beginnings of self-attention.

## Tokenization

Working with a dataset requires representing it in suitable ways for processing - for language models this boils down to tokens as part of a vocabulary. In the bigram example this uses a character level encoding - the unique characters in a dataset are mapped to integers that comprise the set of elements (the vocabulary). A vocabulary of this size on english language texts can be in the tens or hundreds of elements. Other encodings use "sub-words" - groups of characters rather than single characters. OpenAI's [tiktoken](https://github.com/openai/tiktoken) tokenizer has a substantially larger vocabulary as a result. It seems to me that the choice of tokenizer may be important for some domains, but in situations with overwhelmingly large datasets it may be a wash, and the most common choice may also be the best.

## Embeddings

For a language model to generate results/predictions, the input batches (of size B * T where B is batch size, and T is block size/context) map to a particular row in an embedding table, returning logits/character results of size (B * T * C, where C is vocabulary size). It is this mapping which is trained - in the example the exact method is encapsulated in the choice of the AdamW optimizer, but I imagine the gradients generated from backprop are adjusted in an optimizer-specific way distinct from SGD like the micrograd example. 

## Self-Attention - premise

The approach so far has only generated and been evaluated on bigram mappings - the generated outputs are only derived from the token that preceded them. LLMs take a next step with "attention" - where predictions are generated from tokens where "communication" occurs between them. Concretely, the generation of a token depends on an aggregate weighted sum of the tokens that came before it including the current one. These then map to the embeddings/logits which should produce a better prediction than just of one prior token. This is implemented either by: 1. iterating over all blocks in all batches and generating the average of all preceding tokens, 2. doing an equivalent matrix multiplication using the normalized lower triangular, or 3. doing softmax - all 3 apply the "history" of prior tokens to the current one, and produce a new value. 

In the next post we'll go over an added linear layer which allows us to better "interact" with independent weights from the embeddings with further dimensionality and fully implement an "attention head" with the above behavior.

## Takeaways

Time to revisit some linear algebra! At this level keeping track of which layers have what dimensionality can be a challenge and I'd imagine this will continue with more sophisticated architectures. I'm also noticing a number of implementation-specific "tricks" and conveniences that represent "taste" on the part of Karpathy - this is super valuable because any element of added insight into how this actually works in real ML research settings is useful past just what an LLM may suggest without much rationale or background. The "why" of LLMs is something I don't fully grasp yet, and I'm looking forward to see what more depth I can gather from the attention mechanism in particular, and how this maps directly to measurable model capabilities.

## References

- Karpathy, A. (2023). *ng-video-lecture* [Computer software]. GitHub. https://github.com/karpathy/ng-video-lecture
- Karpathy, A. (2023, January 17). *Let's build GPT: from scratch, in code, spelled out.* [Video]. YouTube. https://www.youtube.com/watch?v=kCc8FmEb1nY
- Karpathy, A. (2024). *build-nanogpt* [Computer software]. GitHub. https://github.com/karpathy/build-nanogpt
- Karpathy, A. (2024, June 9). *Let's reproduce GPT-2 (124M)* [Video]. YouTube. https://www.youtube.com/watch?v=l8pRSuU81PU
- OpenAI. (2022). *tiktoken* [Computer software]. GitHub. https://github.com/openai/tiktoken
