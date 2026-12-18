# Provenance

17 December 2026

How can we reason about the paths taken to create software/data, and can it be trusted?

## PROV-DM: One piece of the puzzle

Assuring safety in AI development will likely require numerous approaches - political, regulatory, technical, organizational, etc. Part of that is having not just data, processes, and buy-in but some way to have coherent discussions and a framework for progress. Today we look at [PROV-DM](https://www.w3.org/TR/prov-dm/), a data model in the W3C [family of PROV specifications](https://www.w3.org/TR/prov-overview/), a family of documents/specifications for "provenance" - information about who, what, when, where went into producing a thing which can be used to measure/assess its value (more specific terminology to come!).

As I hope these posts are establishing, we need ways to both measure and pinpoint ground truth and operations in compute scenarios, but also ways to describe, organize, and communicate them. I believe PROV-DM does this well, both in the ML domain but likely in others as well.

## Types/Core Structures

The basic types in PROV-DM are:

### Entities

An entity is a "thing" that has some fixed aspects or attributes. It can be said that an entity "exists" - physically, digitally, logically, conceptually, etc.

### Activities

An activity is something that "happens" over a period of time and acts upon or with entities - consuming, creating, processing, using, etc.

### Agents

An agent is something that "invokes" things - which bears responsibility for an activity, an entity or another agent's activity.

## Relations

Relations describe the interaction between these types:

### Generation

Production of a new entity by an activity.

### Usage

Utilizing an entity by an activity.

### Communication

Exchange of entities by two activities.

### Derivation

Transformation of an entity into another - either an update or creation.

### Attribution

Ascribing an entity to an agent.

### Association

Assigning responsibility to an agent for an activity (a role).

### Delegation

Assigning authority to an agent to invoke an activity (a representative of outcome).

In general, these relations describe a mature way to think about software or systems in general, but I particularly appreciate how this list of relations remains small (only barely exceeds the minimum of 6 possible relations between 3 types) to allow for strong categorization. The specification offers a number of [good examples](https://www.w3.org/TR/prov-dm/), but here's a simple one I can think of:

## Example: An image hosting system

- **Entities:** image content, metadata
- **Activities:** upload, edit (crop, resize), download
- **Agents:** users, synchronous/asynchronous processes (compression, caching)

Images are generated when upload activities occur as delegated by the user. An associated async job agent invokes a compression job on newly uploaded images, creating derived versions. Users use the images as part of a download activity. Users can edit a photo, and an agent is delegated to save the edited file.

## Next - Application of this taxonomy

So far, it seems that [OpenLineage](https://openlineage.io/) represents an application of this data model in compute/ML settings; that will be the next post!

## References

- Groth, P., & Moreau, L. (Eds.). (2013, April 30). *PROV-Overview: An overview of the PROV family of documents* (W3C Working Group Note). World Wide Web Consortium. https://www.w3.org/TR/prov-overview/
- Moreau, L., & Missier, P. (Eds.). (2013, April 30). *PROV-DM: The PROV data model* (W3C Recommendation). World Wide Web Consortium. https://www.w3.org/TR/prov-dm/
- OpenLineage. (n.d.). *OpenLineage: An open framework for data lineage collection and analysis*. https://openlineage.io/
