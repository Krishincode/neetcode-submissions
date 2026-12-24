class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0  # Position for next valid element

        for i in range(len(nums)):  # Traverse array
            if nums[i] != val:  # Skip unwanted elements
                nums[k] = nums[i]  # Place valid element
                k += 1  # Move slow pointer

        return k  # Number of remaining elements

# Time: O(N) | Space: O(1)
# Pattern: Two Pointers (Slow & Fast)