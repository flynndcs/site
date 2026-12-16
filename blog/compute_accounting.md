# Compute Accounting

15 December 2026

## Why count compute?

Today, AI model capabilities correspond roughly to the amount of work done to train them. The sources I read for today's post - Epoch AI's ["Estimating training compute of deep learning models"](https://epoch.ai/blog/estimating-training-compute) and the EU's ["Guidelines on the scope of obligations for providers of general-purpose AI models under the AI Act"](https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models-under-ai-act) - bolster these assumptions. It seems reasonable that future improvements in deep learning algorithms ([direct weight-space programming](https://en.wikipedia.org/wiki/Weight-space_programming)?) may make an individual operation more valuable than an operation of today, but for now the unit of compute as a FLOP (floating point operation) seems apt enough to measure/compare models and begin to assess risk.

## Two approaches to measuring compute

### Hardware Based

As a coarse measure with a few key chip/system-specific assumptions a training run can be measured in GPU time (hours or days, often denoted in `<chip>-<time unit>` units like "H100-days"). At minimum, someone reporting this estimation would need to know:

- Number of chips used
- Peak FLOP per unit time
- Utilization rate
- Training time (unit time)

Given this you can multiply them up and get an amount of unit time for that GPU or equivalent. GPU datasheets can provide some guidance here on these parameters (what numeric precision is used, variance in peak rates, etc) and Epoch AI also provides a table with some guidance.

#### Limitations

Unfortunately, GPU hours aren't spent equally and the valuable operations aren't the whole story:

- Often, GPUs are limited on memory processing speed, not FLOPs
- Training runs can use multiple GPUs whose operations can be limited by network bandwidth
- GPU clock speeds are improving more than memory clock speeds (processor-memory speed gap)
- Not all workloads are equally parallelizable, so FLOPs and utilization can vary widely.

### Operation Based

A more common measure is the number of operations, or FLOPs. It can be more straightforward to estimate how many FLOPs a given training run carried out based on the architecture of the model itself.

The Epoch AI formula/heuristic is 
```
training_compute = (ops_per_forward_pass + ops_per_backward_pass) * n_passes
```

Simple enough - and given that forward passes roughly map 2:1 to backward passes and n_passes can be defined as n_epochs * n_examples, we can define more in terms of common hyperparameters:
```
training_compute = ops_per_forward_pass * 3 * n_epochs * n_examples
```

Epoch AI's post also provides a table with a more detailed breakdown for certain model architectures as well as references to somewhat-useful profiling tools (which are more suited to inference, and can misreport based on optimizations).

## FLOPs as a (rough) measure

Are all FLOPs created equal? From my quick refresher on micrograd and GPT it seems clear that improved model architectures and improved algorithms make a marginal FLOP more valuable. At extreme scales (the [EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-51) classifies a model with 10^23 FLOPs as a candidate for "systemic risk") this may not matter, but I do wonder in the future if optimizations with number representations (FP8 or fewer), attention mechanisms, and inference-time compute makes training FLOPs less indicative of model capabilities. The exponential scaling that OpenAI described in 2018's ["AI and Compute"](https://openai.com/index/ai-and-compute/) still continues, with RL and inference also scaling for frontier models. There are other resources I'll be looking into that go into more detail about including wider measures of both training and inference compute, but for now measuring FLOPs is a useful enough blunt object.

The EU AI Act also specifies the use of FLOPs, both in its threshold and recommendations for what to use in estimation - specifically "parameter updates" and "cumulative compute". This regulation is trying to account for all operations unless specifically not part of a normal training run (diagnostics, auxiliary activities, etc.). Ultimately the model providers are the ones reporting these values and the rationale behind them, so there is interpretation built into the regulatory process here.

## References

- Amodei, D., & Hernandez, D. (2018, May 16). *AI and compute*. OpenAI. https://openai.com/index/ai-and-compute/
- European Commission. (2025, July 18). *Guidelines on the scope of obligations for providers of general-purpose AI models under the AI Act*. https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models-under-ai-act
- European Parliament & Council of the European Union. (2024). *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*, Article 51: Classification of general-purpose AI models as general-purpose AI models with systemic risk. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-51
- Sevilla, J., Heim, L., Hobbhahn, M., Besiroglu, T., Ho, A., & Villalobos, P. (2022, January 20). *Estimating training compute of deep learning models*. Epoch AI. https://epoch.ai/blog/estimating-training-compute
- Weight-space programming. (n.d.). In *Wikipedia*. Retrieved December 15, 2026, from https://en.wikipedia.org/wiki/Weight-space_programming
