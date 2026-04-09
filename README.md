# Factorio Throughput Unlimitedness Tester

> **Note:** This project is in an early exploratory stage and far from complete.

A Python tool for testing whether Factorio belt balancers satisfy the **throughput unlimited (TU)** property. Balancers are modeled as flow networks, and TU is verified by solving max-flow problems over all combinations of active inputs and outputs.

## What is Throughput Unlimitedness?

A balancer is *throughput unlimited* if, for any subset of inputs and any subset of outputs, the flow through the network equals `min(|inputs|, |outputs|)` — i.e., the balancer never artificially bottlenecks throughput when belt capacity allows it. This is tested exhaustively over all input/output subsets using max-flow. See the [Factorio wiki](https://wiki.factorio.com/Balancer_mechanics) for an official explanation.

## Project Structure

```
.
├── main.py                   # Run TU tests on example balancers
├── BalancerTester.py         # Core TU testing logic
├── balancer_examples.py      # Hand-written example balancer graphs
├── BlueprintStringDecoder.py # Decode Factorio blueprint strings into flow networks
├── Direction.py              # Direction enum (UP, DOWN, LEFT, RIGHT)
├── EntityType.py             # Entity enum (belt, splitter, underground belt)
└── requirements.txt
```

## Current Status

- The balancer examples can be tested from `main.py`.
- The blueprint decoder can currently parse blueprint entities into an intermediate grid.
- Flow-network construction from blueprint strings is the main intended use case, but that part is not finished yet.

## Requirements

- Python 3
- `networkx`

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the example tests:

```bash
python main.py
```

## Notes

The balancer designs used here are taken from Raynquist's blueprint book (Spring 2022):
https://factoriobin.com/post/Y5h0w60K
