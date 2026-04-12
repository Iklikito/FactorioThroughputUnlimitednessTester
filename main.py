import networkx as nx
from BlueprintStringDecoder import BlueprintStringDecoder
from BalancerTester import BalancerTester
from balancer_examples import balancer_4x4_nonTU, balancer_4x4_TU, balancer_1x3_TU, balancer_6x3_TU, balancer_6x4_nonTU

if __name__ == '__main__':
    decoder = BlueprintStringDecoder()
    tester = BalancerTester()
    testcases = [
        {
            "name": "mixed logistics 4x4 TU(?)",
            "blueprint_string": "0eNqlluFugjAUhd+lv6uhhZbCqyzLgtqZJlhIWxaN4d1X0MxlcodwfxkM97sn555beiW7utOtMzaQ8krMvrGelG9X4s3RVvXwn61OmpREn1unvd8EV1nfNi5sdroOpKfE2IM+k5L19J8y39YmBO1+FfD+nRJtgwlG35qOD5cP25128c2S0ZnmlLSNj+WNHTpG5CZNiq2g5BKLhdiKftD0h8rXUNUcNV1Dzeeo2RqqnKOKJ2oXJ+KOrom/r3gQdccxhks7MJoutN0QhKc+Eje/fFp9TsFsTfLuNDlNUziHAY3FOofzpQ6zZJkZ+f9mMIbbDTWqPhin97dXGJ/qwnG5UID4FDdKCJvhNvvJk2yqiVg2R3WHF4Dmx+Z9Vj4sslcygJkjT40R/JNpY6FIK1QGZQLIL1ChG7GzY+QJKoKQ9Zwhj5MXreccJz95af057lMJDZhnq74LMgVwApcXDmDlqgMbVJnjJgapVKuOIxBX4FY6A65cCW5EEJbhPIWwHBf7ERsvzCboU2Q8ru2UfGnnxyoheZEVhVBZwpNM9f03juPkrg==",
            "expected": False
        },
        {
            "name": "4x4 non-TU",
            "blueprint_string": "0eNqlluuKgzAQhd8lv9OSm9dXKcvSSygBGyWJS0vx3TfasltWZ7XOL1Ey3zlk5iTeyaFqdeOMDaS8E3OsrSfl7k68Odt91X+z+4smJdHXxmnvN8HtrW9qFzYHXQXSUWLsSV9JyTv6T5lvKhOCdi8FovugRNtggtEP0eHl9mnbyyGuLDmdEaekqX0sr22vGJEblattQsktFrNim3S9pz9UsYYq56hyDVXMUdUaKp+jJqh95WyamuKofJqaobo1UCk5GaePjyVcTIjkqOaNRdSERjHSaGMM3NnV8blEhQ0q4db0jLoNTdunbxwatk5Ivi3EUcMJjREXOCwwR1zixlMu6TFXuEGSgPdxYH+O08lWPnECwKW4TEEuM1zj5KKo8hzXRwWYL3DYBLhrGDb16jWMxgJZFHzdhEC2BfYMWWhb4kYGaKbAXZvgriDvzQzAIuMIYTPcWQRh8/cmTT1xKYArcK0CXEr2nkvx6jL+lZqgL7H299+Yki/t/FCTpKJQRZHkigmm8q77BnW6sno=",
            "expected": False
        },
        {
            "name": "4x4 TU",
            "blueprint_string": "0eJyll91u4jAQhV/FmqtdyUGJSUqbx6jYq6pChsyCJWNH/qFQxLuvIGqW3cRNHC4NzPGZGX8ec4a19FgboRyUZ6jQboyondAKSljujPbbXe1d4pUUe+GwIj+Wv36SNZdcbdBYwuUHP1lSG30QFZLfXkri2rgZIa+49ZKb+xCDRCt5IlvPDVcOsSJOhyTIxw4V4VISoWrvLNHmttLe3ZZXNe+EFJ9YzYCC2GhloXw7gxVbxeU1LXeqEUo4COM8l0BB8f31g+YXSQ4XCkJVeIQyu9CJkSwqcnkXOb+8U0DlhBPYWL8tTivl92s0UGZtNB5rg9YmznBla21cskbpgEKtrWjadoYjlEk6KyicoEzyWXG5OvtPksVLZgOS82jJIcU8WnEo7aKjaGspnEPTl3AjNe+XenqggqxfctGR9KpCszXaq2qw01dR+nXuGjygZ5PniBJ8X4GXCXZj3Wbp9FMVqHI2AadWMwtoTuApvdekUAmDm+b7p74duniF+5Y2wmnA7ANcdbyyvg26mI1uWqjAD+CWjvLchW90B0N17qI22nOoDFOYa31m98zdxmkfciweuYFCsHjigr3rY4N16Rt/E40syvTpFmgli6ewPR2Bm43FjLf0W6UuboODMjAlWDxYQ2nGj7CQty5Oo3sQegXF09PyGZKMx2dIMX5c/ZP2OwXhcA/l3d8HCpKvUUIJ+SpfOb/6evEDhQMa29y8z1m+eGGLIs/mRVr8fQPnlz/KqzOA",
            "expected": True
        },
        {
            "name": "6x9 unknown",
            "blueprint_string": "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",
            "expected": False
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