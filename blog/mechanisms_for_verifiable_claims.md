# 3 Views on Verifiability

20 December 2026

Today's post - centered wholly on [*Toward Trustworthy AI Development: Mechanisms for Supporting Verifiable Claims*](https://arxiv.org/abs/2004.07213) (Brundage et al., 2020).

## Direction

This paper is the first I've seen that attempts to unite what I'm seeing as 3 pillars of AI/compute verification/accounting/governance (one of these days I'll decide on the right umbrella term here... AI safety is too broad, but the aforementioned terms are each only one piece). These pillars are: institutions, software, and hardware. Each has its own parts to play in this effort, and most papers I see either live fully within or bias heavily towards one or the other. As I read this I certainly found myself identifying with the software portions and less so with the institutional/hardware pieces just because I know less about how the parties/individuals there think about the problem space.

I did also notice that there are dozens of authors on this paper, and different sections read pretty differently - I'm hoping there's been continued work by the folks involved to synthesize the calls to action here into something unified. It doesn't seem like the calls have been answered in full by the labs, at least not to the degree that the paper's concerns have been addressed.

## Structure

The paper is cleanly divided into the three aforementioned sections, with tangible recommendations and supporting details given for each:

### Institutions

- **Third-party auditing**
- **Red teaming**
- **Bias and safety bounties**
- **AI incident disclosure**

### Software

- **Auditability**
- **Interpretability**
- **Privacy-preserving development**

### Hardware

- **Hardware security features**
- **High-precision compute measurement**
- **Distribution of compute to academia**

## Takeaways

I won't go into detail on all of these; I find auditability and security/privacy to be pretty table stakes and these mostly come down to implementation (subject of past/future posts) but I was surprised to see how things have developed since these recommendations were penned.

On bias/safety bounties I don't think we've seen anything like this other than for jailbreaks - it's as if the labs primarily do this adversarial testing themselves, include relevant findings in the system card and allow the user base to find the rest. My guess is this comes from the pressure to get to market and compete - and FWIW with the amount/breadth of data LLMs are being trained on, it seems like bias is less discussed than it was in the 2010s. I remember the concern about racial bias for biometrics-oriented models and the importance of quality data being discussed at length. Is the larger internet-scale dataset a fix for this or is bias still an issue?

I am hoping to have distinct posts about interpretability, but I was somewhat saddened to see that this was raised as a concern in 2020 and we still don't have much ground truth on what models are really doing internally. I also noticed [Neel Nanda's recent departure](https://x.com/NeelNanda5/status/2134011578966216936) from Google DeepMind, and as one of the most visible interpretability researchers, his position of needing to "buy time" for AI safety measures rather than working on interpretability is something I consider a warning shot. When I've been most hopeful about interpretability it's been along the lines of the implications of the [Platonic Representation Hypothesis](https://arxiv.org/abs/2405.07987), which indicates models of different modalities converge in their latent representations and maybe this is useful for understanding how models work. It doesn't seem like this has played out but I'm still hopeful.

The last piece I was surprised by was disclosure of AI incidents. We've seen public disclosures garner much industry and media attention (for example, [Hugging Face's security incident disclosure](https://huggingface.co/blog/security-incident-july-2026)). In some ways this exceeds the recommendations of this paper, but in other ways it hasn't necessarily created the _community_ of oversight that the paper encourages. It doesn't seem to me like there's a dedicated group of people from the labs working together to look at these incidents - I would imagine within the labs many folks are concerned but it's the industry knowledge that would be more beneficial here. The [AI Incident Database](https://incidentdatabase.ai/) doesn't appear to be the locus of discussion around these incidents as intended.

## References

- Brundage, M., Avin, S., Wang, J., Belfield, H., Krueger, G., et al. (2020). *Toward Trustworthy AI Development: Mechanisms for Supporting Verifiable Claims*. arXiv:2004.07213. https://arxiv.org/abs/2004.07213
- Hugging Face. (2026, July 16). *Security incident disclosure — July 2026*. https://huggingface.co/blog/security-incident-july-2026
- AI Incident Database. (n.d.). Responsible AI Collaborative. https://incidentdatabase.ai/
- Huh, M., Cheung, B., Wang, T., & Isola, P. (2024). Position: The Platonic Representation Hypothesis. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 20617–20642. https://arxiv.org/abs/2405.07987
- Nanda, N. [@NeelNanda5]. (2026, December 18). *I resigned from Google today. I ran the interpretability team for 3 years...* [Post]. X. https://x.com/NeelNanda5/status/2134011578966216936
