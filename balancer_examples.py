import networkx as nx

balancer_1x3_TU = nx.DiGraph()
balancer_1x3_TU.add_edge("s", "s1", capacity=1)
balancer_1x3_TU.add_edge("s1", "v0", capacity=1)
balancer_1x3_TU.add_edge("v0", "v1", capacity=1)
balancer_1x3_TU.add_edge("v0", "v2", capacity=1)
balancer_1x3_TU.add_edge("v1", "t1", capacity=1)
balancer_1x3_TU.add_edge("v1", "t2", capacity=1)
balancer_1x3_TU.add_edge("v2", "v0", capacity=1)
balancer_1x3_TU.add_edge("v2", "t3", capacity=1)
balancer_1x3_TU.add_edge("t1", "t", capacity=1)
balancer_1x3_TU.add_edge("t2", "t", capacity=1)
balancer_1x3_TU.add_edge("t3", "t", capacity=1)

balancer_4x4_nonTU = nx.DiGraph()
balancer_4x4_nonTU.add_edge("s", "s1", capacity=1)
balancer_4x4_nonTU.add_edge("s", "s2", capacity=1)
balancer_4x4_nonTU.add_edge("s", "s3", capacity=1)
balancer_4x4_nonTU.add_edge("s", "s4", capacity=1)

balancer_4x4_nonTU.add_edge("s1", "v00", capacity=1)
balancer_4x4_nonTU.add_edge("s2", "v00", capacity=1)
balancer_4x4_nonTU.add_edge("s3", "v01", capacity=1)
balancer_4x4_nonTU.add_edge("s4", "v01", capacity=1)

balancer_4x4_nonTU.add_edge("v00", "v10", capacity=1)
balancer_4x4_nonTU.add_edge("v01", "v10", capacity=1)
balancer_4x4_nonTU.add_edge("v00", "v11", capacity=1)
balancer_4x4_nonTU.add_edge("v01", "v11", capacity=1)

balancer_4x4_nonTU.add_edge("v10", "t1", capacity=1)
balancer_4x4_nonTU.add_edge("v10", "t2", capacity=1)
balancer_4x4_nonTU.add_edge("v11", "t3", capacity=1)
balancer_4x4_nonTU.add_edge("v11", "t4", capacity=1)

balancer_4x4_nonTU.add_edge("t1", "t", capacity=1)
balancer_4x4_nonTU.add_edge("t2", "t", capacity=1)
balancer_4x4_nonTU.add_edge("t3", "t", capacity=1)
balancer_4x4_nonTU.add_edge("t4", "t", capacity=1)

balancer_4x4_TU = nx.DiGraph()
balancer_4x4_TU.add_edge("s", "s1", capacity=1)
balancer_4x4_TU.add_edge("s", "s2", capacity=1)
balancer_4x4_TU.add_edge("s", "s3", capacity=1)
balancer_4x4_TU.add_edge("s", "s4", capacity=1)

balancer_4x4_TU.add_edge("s1", "v00", capacity=1)
balancer_4x4_TU.add_edge("s2", "v00", capacity=1)
balancer_4x4_TU.add_edge("s3", "v01", capacity=1)
balancer_4x4_TU.add_edge("s4", "v01", capacity=1)

balancer_4x4_TU.add_edge("v00", "v10", capacity=1)
balancer_4x4_TU.add_edge("v01", "v10", capacity=1)
balancer_4x4_TU.add_edge("v00", "v11", capacity=1)
balancer_4x4_TU.add_edge("v01", "v11", capacity=1)

balancer_4x4_TU.add_edge("v10", "v20", capacity=1)
balancer_4x4_TU.add_edge("v11", "v20", capacity=1)
balancer_4x4_TU.add_edge("v10", "v21", capacity=1)
balancer_4x4_TU.add_edge("v11", "v21", capacity=1)

balancer_4x4_TU.add_edge("v20", "t1", capacity=1)
balancer_4x4_TU.add_edge("v20", "t2", capacity=1)
balancer_4x4_TU.add_edge("v21", "t3", capacity=1)
balancer_4x4_TU.add_edge("v21", "t4", capacity=1)

balancer_4x4_TU.add_edge("t1", "t", capacity=1)
balancer_4x4_TU.add_edge("t2", "t", capacity=1)
balancer_4x4_TU.add_edge("t3", "t", capacity=1)
balancer_4x4_TU.add_edge("t4", "t", capacity=1)

balancer_6x3_TU = nx.DiGraph()
balancer_6x3_TU.add_edge("s", "s1", capacity=1)
balancer_6x3_TU.add_edge("s", "s2", capacity=1)
balancer_6x3_TU.add_edge("s", "s3", capacity=1)
balancer_6x3_TU.add_edge("s", "s4", capacity=1)
balancer_6x3_TU.add_edge("s", "s5", capacity=1)
balancer_6x3_TU.add_edge("s", "s6", capacity=1)

balancer_6x3_TU.add_edge("s1", "v1", capacity=1)
balancer_6x3_TU.add_edge("s2", "v1", capacity=1)
balancer_6x3_TU.add_edge("s3", "v2", capacity=1)
balancer_6x3_TU.add_edge("s4", "v2", capacity=1)
balancer_6x3_TU.add_edge("s5", "v3", capacity=1)
balancer_6x3_TU.add_edge("s6", "v3", capacity=1)

balancer_6x3_TU.add_edge("v1", "v4", capacity=1)
balancer_6x3_TU.add_edge("v1", "v5", capacity=1)

balancer_6x3_TU.add_edge("v2", "v5", capacity=1)
balancer_6x3_TU.add_edge("v2", "v9", capacity=1)

balancer_6x3_TU.add_edge("v3", "v9", capacity=1)
balancer_6x3_TU.add_edge("v3", "v7", capacity=1)

balancer_6x3_TU.add_edge("v4", "v11", capacity=1)
balancer_6x3_TU.add_edge("v4", "v10", capacity=1)

balancer_6x3_TU.add_edge("v5", "v6", capacity=1)
balancer_6x3_TU.add_edge("v5", "v8", capacity=1)

balancer_6x3_TU.add_edge("v6", "v4", capacity=1)
balancer_6x3_TU.add_edge("v6", "v7", capacity=1) # SIX SEVEN

balancer_6x3_TU.add_edge("v7", "v8", capacity=1)
balancer_6x3_TU.add_edge("v7", "v6", capacity=1)

balancer_6x3_TU.add_edge("v8", "v13", capacity=1)

balancer_6x3_TU.add_edge("v9", "v10", capacity=1)
balancer_6x3_TU.add_edge("v9", "v11", capacity=1)

balancer_6x3_TU.add_edge("v10", "v14", capacity=1)

balancer_6x3_TU.add_edge("v11", "v12", capacity=1)

balancer_6x3_TU.add_edge("v12", "v13", capacity=1)
balancer_6x3_TU.add_edge("v12", "t1", capacity=1)

balancer_6x3_TU.add_edge("v13", "v14", capacity=1)
balancer_6x3_TU.add_edge("v13", "v12", capacity=1)

balancer_6x3_TU.add_edge("v14", "t2", capacity=1)
balancer_6x3_TU.add_edge("v14", "t3", capacity=1)

balancer_6x3_TU.add_edge("t1", "t", capacity=1)
balancer_6x3_TU.add_edge("t2", "t", capacity=1)
balancer_6x3_TU.add_edge("t3", "t", capacity=1)

balancer_6x4_nonTU = nx.DiGraph()

balancer_6x4_nonTU.add_edge("s", "s1", capacity=1)
balancer_6x4_nonTU.add_edge("s", "s2", capacity=1)
balancer_6x4_nonTU.add_edge("s", "s3", capacity=1)
balancer_6x4_nonTU.add_edge("s", "s4", capacity=1)
balancer_6x4_nonTU.add_edge("s", "s5", capacity=1)
balancer_6x4_nonTU.add_edge("s", "s6", capacity=1)

balancer_6x4_nonTU.add_edge("s1", "v1", capacity=1)
balancer_6x4_nonTU.add_edge("s2", "v1", capacity=1)
balancer_6x4_nonTU.add_edge("s3", "v2", capacity=1)
balancer_6x4_nonTU.add_edge("s4", "v2", capacity=1)
balancer_6x4_nonTU.add_edge("s5", "v3", capacity=1)
balancer_6x4_nonTU.add_edge("s6", "v3", capacity=1)

balancer_6x4_nonTU.add_edge("v1", "v7", capacity=1)
balancer_6x4_nonTU.add_edge("v1", "v4", capacity=1)

balancer_6x4_nonTU.add_edge("v2", "v4", capacity=1)
balancer_6x4_nonTU.add_edge("v2", "v8", capacity=1)

balancer_6x4_nonTU.add_edge("v3", "v8", capacity=1)
balancer_6x4_nonTU.add_edge("v3", "v5", capacity=1)

balancer_6x4_nonTU.add_edge("v4", "v6", capacity=1)

balancer_6x4_nonTU.add_edge("v5", "v6", capacity=1)

balancer_6x4_nonTU.add_edge("v6", "v7", capacity=1)
balancer_6x4_nonTU.add_edge("v6", "v5", capacity=1)

balancer_6x4_nonTU.add_edge("v7", "v9", capacity=1)
balancer_6x4_nonTU.add_edge("v7", "v10", capacity=1)

balancer_6x4_nonTU.add_edge("v8", "v10", capacity=1)
balancer_6x4_nonTU.add_edge("v8", "v9", capacity=1)

balancer_6x4_nonTU.add_edge("v9", "t1", capacity=1)
balancer_6x4_nonTU.add_edge("v9", "t2", capacity=1)
balancer_6x4_nonTU.add_edge("v10", "t3", capacity=1)
balancer_6x4_nonTU.add_edge("v10", "t4", capacity=1)

balancer_6x4_nonTU.add_edge("t1", "t", capacity=1)
balancer_6x4_nonTU.add_edge("t2", "t", capacity=1)
balancer_6x4_nonTU.add_edge("t3", "t", capacity=1)
balancer_6x4_nonTU.add_edge("t4", "t", capacity=1)