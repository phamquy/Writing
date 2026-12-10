# Everything Distributed

Notes on how distributed systems work and fail: consistency, ordering and transactions; staying stable under overload and failure; and stream processing and message brokers.

## Foundations

* [Classic distributed algorithm & TLA+](foundations/classic-distributed-algorithms-and-tla.md)
* [Distributed System Consistency: A Comprehensive Primer](foundations/distributed-system-consistency-a-comprehensive-primer.md)
* [Linearizability vs Serializability vs Total Order](foundations/linearizability-vs-serializability-vs-total-order.md)
* [The Power of Total Order: Achieving Consistency Levels with a Global Log](foundations/the-power-of-total-order-achieving-consistency-levels-with-a-global-log.md)
* [The Power of Total Order: Delivery Semantics](foundations/the-power-of-total-order-delivery-semantics.md)
* [Distributed transactions](foundations/distributed-transactions.md)
* [Data Synchronization – Ensure consistency between two services.](foundations/data-synchronization-ensure-consistency-between-two-services.md)
* [Schema Evolution in Distributed Systems](foundations/schema-evolution-in-distributed-systems.md)

## Resilience

* [Stability and Metastable Failure](resilience/stability-and-metastable-failure.md)
* [Adaptive retry budget — the mechanism](resilience/adaptive-retry-budget.md)
* [Error Handling in Microservices: Best Practices](resilience/error-handling-in-microservices-best-practices.md)

## Streaming

* [Classes of Operations on Data Streams and Their Challenges](streaming/classes-of-operations-on-data-streams-and-their-challenges.md)
* [Delivery semantics - at most/least, exact 1](streaming/delivery-semantics-at-most-least-exact-1.md)
* [Time Window Aggregation in Stream Processing](streaming/time-window-aggregation-in-stream-processing.md)
* [Global stats across multiple sharded streams](streaming/global-stats-across-multiple-sharded-streams.md)
* [Apache Flink Architecture](streaming/apache-flink-architecture.md)
* [How Apache Flink distribute base on keyed windows?](streaming/how-apache-flink-distributes-keyed-windows.md)
* [AMQP vs Kafka/Pulsar](streaming/amqp-vs-kafka-pulsar.md)
* [Tuning Knobs in Kafka & Pulsar](streaming/tuning-knobs-in-kafka-and-pulsar.md)
* [Scaling up Kafka and Pulsar consumers](streaming/scaling-up-kafka-and-pulsar-consumers.md)
* [Backpressure + consumer scaling strategies](streaming/backpressure-and-consumer-scaling-strategies.md)
* [Common Problems in Message Broker Systems (Kafka, Pulsar, etc.)](streaming/common-problems-in-message-broker-systems-kafka-pulsar-etc.md)
* [Why Kinesis Data Analytics Has Limitations with Nested Arrays and Multiple Arrays](streaming/why-kinesis-data-analytics-has-limitations-with-nested-arrays-and-multiple-arrays.md)
