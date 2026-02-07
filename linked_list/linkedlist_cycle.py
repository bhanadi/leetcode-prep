# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
defm
,
        return None

    # Create nodes
    nodes = [ListNode(val) for val in values]

    # Link nodes
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    # Create cycle if cycle_index is valid
    if cycle_index != -1 and 0 <= cycle_index < len(nodes):
        nodes[-1].next = nodes[cycle_index]

    return nodes[0]


# Test cases
def test_hasCycle():
    print("Running test cases...\n")

    # Test 1: Empty list
    head = None
    result = hasCycle(head)
    print(f"Test 1 - Empty list: {result} (Expected: False)")
    assert result == False, "Test 1 failed"

    # Test 2: Single node, no cycle
    head = create_linked_list_with_cycle([1], -1)
    result = hasCycle(head)
    print(f"Test 2 - Single node, no cycle: {result} (Expected: False)")
    assert result == False, "Test 2 failed"

    # Test 3: Single node with cycle (points to itself)
    head = create_linked_list_with_cycle([1], 0)
    result = hasCycle(head)
    print(f"Test 3 - Single node with cycle: {result} (Expected: True)")
    assert result == True, "Test 3 failed"

    # Test 4: Two nodes, no cycle
    head = create_linked_list_with_cycle([1, 2], -1)
    result = hasCycle(head)
    print(f"Test 4 - Two nodes, no cycle: {result} (Expected: False)")
    assert result == False, "Test 4 failed"

    # Test 5: Two nodes with cycle
    head = create_linked_list_with_cycle([1, 2], 0)
    result = hasCycle(head)
    print(f"Test 5 - Two nodes with cycle: {result} (Expected: True)")
    assert result == True, "Test 5 failed"

    # Test 6: Multiple nodes, no cycle [1,2,3,4,5]
    head = create_linked_list_with_cycle([1, 2, 3, 4, 5], -1)
    result = hasCycle(head)
    print(f"Test 6 - Multiple nodes, no cycle: {result} (Expected: False)")
    assert result == False, "Test 6 failed"

    # Test 7: Cycle at index 1 [1,2,3,4] -> back to node at index 1 (value 2)
    head = create_linked_list_with_cycle([1, 2, 3, 4], 1)
    result = hasCycle(head)
    print(f"Test 7 - Cycle at index 1: {result} (Expected: True)")
    assert result == True, "Test 7 failed"

    # Test 8: Cycle at index 0 [1,2,3,4] -> back to head
    head = create_linked_list_with_cycle([1, 2, 3, 4], 0)
    result = hasCycle(head)
    print(f"Test 8 - Cycle at index 0: {result} (Expected: True)")
    assert result == True, "Test 8 failed"

    # Test 9: Cycle at last index [1,2,3,4] -> back to last node
    head = create_linked_list_with_cycle([1, 2, 3, 4], 3)
    result = hasCycle(head)
    print(f"Test 9 - Cycle at last index: {result} (Expected: True)")
    assert result == True, "Test 9 failed"

    # Test 10: Large list with no cycle
    head = create_linked_list_with_cycle(list(range(100)), -1)
    result = hasCycle(head)
    print(f"Test 10 - Large list, no cycle: {result} (Expected: False)")
    assert result == False, "Test 10 failed"

    # Test 11: Large list with cycle
    head = create_linked_list_with_cycle(list(range(100)), 50)
    result = hasCycle(head)
    print(f"Test 11 - Large list with cycle: {result} (Expected: True)")
    assert result == True, "Test 11 failed"

    print("\n✓ All tests passed!")


if __name__ == "__main__":
    test_hasCycle()