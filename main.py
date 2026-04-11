import networkx as nx
from BlueprintStringDecoder import BlueprintStringDecoder
from BalancerTester import BalancerTester
from balancer_examples import balancer_4x4_nonTU, balancer_4x4_TU, balancer_1x3_TU, balancer_6x3_TU, balancer_6x4_nonTU

if __name__ == '__main__':
    decoder = BlueprintStringDecoder()
    tester = BalancerTester()
    testcases = [
        {
            "name": "4x4 non-TU",
            "blueprint_string": "0eNqlluuKgzAQhd8lv9OSm9dXKcvSSygBGyWJS0vx3TfasltWZ7XOL1Ey3zlk5iTeyaFqdeOMDaS8E3OsrSfl7k68Odt91X+z+4smJdHXxmnvN8HtrW9qFzYHXQXSUWLsSV9JyTv6T5lvKhOCdi8FovugRNtggtEP0eHl9mnbyyGuLDmdEaekqX0sr22vGJEblattQsktFrNim3S9pz9UsYYq56hyDVXMUdUaKp+jJqh95WyamuKofJqaobo1UCk5GaePjyVcTIjkqOaNRdSERjHSaGMM3NnV8blEhQ0q4db0jLoNTdunbxwatk5Ivi3EUcMJjREXOCwwR1zixlMu6TFXuEGSgPdxYH+O08lWPnECwKW4TEEuM1zj5KKo8hzXRwWYL3DYBLhrGDb16jWMxgJZFHzdhEC2BfYMWWhb4kYGaKbAXZvgriDvzQzAIuMIYTPcWQRh8/cmTT1xKYArcK0CXEr2nkvx6jL+lZqgL7H299+Yki/t/FCTpKJQRZHkigmm8q77BnW6sno=",
            "expected": False
        },
        {
            "name": "4x4 TU",
            "blueprint_string": "0eJyll91u4jAQhV/FmqtdyUGJSUqbx6jYq6pChsyCJWNH/qFQxLuvIGqW3cRNHC4NzPGZGX8ec4a19FgboRyUZ6jQboyondAKSljujPbbXe1d4pUUe+GwIj+Wv36SNZdcbdBYwuUHP1lSG30QFZLfXkri2rgZIa+49ZKb+xCDRCt5IlvPDVcOsSJOhyTIxw4V4VISoWrvLNHmttLe3ZZXNe+EFJ9YzYCC2GhloXw7gxVbxeU1LXeqEUo4COM8l0BB8f31g+YXSQ4XCkJVeIQyu9CJkSwqcnkXOb+8U0DlhBPYWL8tTivl92s0UGZtNB5rg9YmznBla21cskbpgEKtrWjadoYjlEk6KyicoEzyWXG5OvtPksVLZgOS82jJIcU8WnEo7aKjaGspnEPTl3AjNe+XenqggqxfctGR9KpCszXaq2qw01dR+nXuGjygZ5PniBJ8X4GXCXZj3Wbp9FMVqHI2AadWMwtoTuApvdekUAmDm+b7p74duniF+5Y2wmnA7ANcdbyyvg26mI1uWqjAD+CWjvLchW90B0N17qI22nOoDFOYa31m98zdxmkfciweuYFCsHjigr3rY4N16Rt/E40syvTpFmgli6ewPR2Bm43FjLf0W6UuboODMjAlWDxYQ2nGj7CQty5Oo3sQegXF09PyGZKMx2dIMX5c/ZP2OwXhcA/l3d8HCpKvUUIJ+SpfOb/6evEDhQMa29y8z1m+eGGLIs/mRVr8fQPnlz/KqzOA",
            "expected": True
        }
    ]

    print("\n" + "="*30 + "\n")
    for index, testcase in enumerate(testcases):
        name, blueprint_string, expected = testcase["name"], testcase["blueprint_string"], testcase["expected"]
        
        balancer_network = decoder.balancer_network(blueprint_string)
        result, counterexample = tester.test_all(balancer_network)
        
        print("TEST: " + str(index))
        print("Name: " + name)
        print("Expected: " + str(expected))
        print("Received: " + str(result))
        print("-"*15)
        print("ACCEPTED" if result == expected else "REJECTED")
        print("\n" + "="*30 + "\n")