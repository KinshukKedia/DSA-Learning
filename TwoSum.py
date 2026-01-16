prevMap = {}  # This is your empty Notebook

# enumerate gives us both the index (i) and the number (n)
# i=0, n=2 ... then i=1, n=7 ...
for i, n in enumerate(nums):
    
    diff = target - n   # The number we are LOOKING for.
    
    # Check the Notebook (Instant lookup)
    if diff in prevMap:
        # Found it! Return the saved index and the current index
        return [prevMap[diff], i]
    
    # Not found? Write current number in Notebook and move on.
    prevMap[n] = i