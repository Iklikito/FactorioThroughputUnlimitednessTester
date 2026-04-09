import networkx as nx
from BalancerTester import BalancerTester
from balancer_examples import balancer_4x4_nonTU, balancer_4x4_TU, balancer_1x3_TU, balancer_6x3_TU, balancer_6x4_nonTU

if __name__ == '__main__':
    tester = BalancerTester()
    testcases = [
        (balancer_4x4_nonTU, "4x4 non-TU"),
        (balancer_4x4_TU, "4x4 TU"),
        (balancer_1x3_TU, "1x3 TU"),
        (balancer_6x3_TU, "6x3 TU"),
        (balancer_6x4_nonTU, "6x4 non-TU")
    ]

    for balancer, name in testcases:
        test_result = tester.test_all(balancer)
        print(f"Testing {name} balancer:", test_result[0])
        if not test_result[0]:
            print("Failing case:", test_result[1])