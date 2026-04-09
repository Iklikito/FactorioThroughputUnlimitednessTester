import networkx as nx

class BalancerTester:
    def test_input_output(self, balancer, input_subset, output_subset, source="s", sink="t"):
        G = balancer.copy()
        # Remove edges from source not in input_subset
        for node in balancer.successors(source):
            if node not in input_subset:
                if G.has_edge(source, node):
                    G.remove_edge(source, node)
        # Remove edges to sink not in output_subset
        for node in balancer.predecessors(sink):
            if node not in output_subset:
                if G.has_edge(node, sink):
                    G.remove_edge(node, sink)

        # Compute max flow
        flow_value, flow_dict = nx.maximum_flow(G, source, sink)
        expected_flow = min(len(input_subset), len(output_subset))

        if flow_value == expected_flow:
            return True, None  # TU condition satisfied
        else:
            # Compute min cut for this failing subset
            cut_value, (reachable, non_reachable) = nx.minimum_cut(G, source, sink)
            min_cut_edges = [(u, v) for u in reachable for v in G[u] if v in non_reachable]
            return False, min_cut_edges

    def test_all(self, balancer, source="s", sink="t"):
        input = list(balancer.successors(source))
        output = list(balancer.predecessors(sink))

        for i in range(1 << len(input)):
            input_subset = [input[j] for j in range(len(input)) if (i & (1 << j))]
            for j in range(1 << len(output)):
                output_subset = [output[k] for k in range(len(output)) if (j & (1 << k))]
                ok, min_cut_edges = self.test_input_output(balancer, input_subset, output_subset, source, sink)
                if not ok:
                    return False, {
                        "input_subset": input_subset,
                        "output_subset": output_subset,
                        "min_cut_edges": min_cut_edges
                    }
        return True, None