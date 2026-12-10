# System Design

Notes on designing systems: the principles I work from, reusable building blocks such as load balancing, caching and rate limiting, storage internals, worked case studies from ad tech and real-time bidding, and notes on testing and cost.
* [My system design principles](system-design-principle.md)

## Building blocks

* [Load balancing (L4 vs L7)](building-blocks/load-balancing-l4-vs-l7/README.md)
  * [Power-of-Two Choices Load Balancing](building-blocks/load-balancing-l4-vs-l7/power-of-two-choices-load-balancing.md)
* [Caching - few bullet points](building-blocks/caching-few-bullet-points/README.md)
  * [Cache Eviction Strategies](building-blocks/caching-few-bullet-points/cache-eviction-strategies.md)
  * [Caching Read, Write, and Invalidation Patterns](building-blocks/caching-few-bullet-points/caching-read-write-and-invalidation-patterns.md)
* [Popular rate limit algorithm](building-blocks/popular-rate-limit-algorithm.md)
* [PID Controllers in Software Systems](building-blocks/pid-controllers-in-software-systems.md)

## Data and storage

* [LSM Tree, SSTable, Skip List for fast write](data-and-storage/lsm-tree-sstable-skip-list-for-fast-write.md)
* [LSMTree is not a Tree, but kind of a tree](data-and-storage/lsmtree-is-not-a-tree-but-kind-of-a-tree.md)
* [Strategies to Optimize Processing of Large Datasets](data-and-storage/strategies-to-optimize-processing-of-large-datasets.md)

## Case studies: ad tech and RTB

* [Programmatic Advertising Reference](case-studies/programmatic-advertising-reference.md)
* [Real-time Bidding System (RTB)](case-studies/real-time-bidding-system-rtb.md)
* [DSP's Data system](case-studies/dsp-data-system.md)
* [Designing High-Throughput Event Ingestion (DSP-side RTB)](case-studies/designing-high-throughput-event-ingestion-dsp-side-rtb.md)
* [Impression / Click / Conversion Tracking in RTB (Pipeline)](case-studies/impression-click-conversion-tracking-in-rtb-pipeline.md)
* [Click-Log Stream Processing for an Ads Platform](case-studies/click-log-stream-processing-for-an-ads-platform.md)
* [An attribution engine in an RTB (real-time bidding) system](case-studies/an-attribution-engine-in-an-rtb-real-time-bidding-system.md)
* [Campaign Pacing System Design](case-studies/campaign-pacing-system-design.md)
* [Designing a high-volume Key-Value state store + event processing system](case-studies/designing-a-high-volume-key-value-state-store-and-event-processing-system.md)

## Testing and operations

* [Many service dependencies, how to blackbox test?](testing-and-operations/many-service-dependencies-how-to-blackbox-test.md)
* [Cloud Cost Comparison: GCP vs AWS vs Azure (2025)](testing-and-operations/cloud-cost-comparison-gcp-vs-aws-vs-azure-2025.md)
