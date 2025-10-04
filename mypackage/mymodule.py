def top_n(items, n):
    """
    Return the top n items in an array in desc order.

    Args:
        items (array): list or array-like object
        n (int): number of top items to return

    Returns:
        array: top n items in desc order

    Egs:
        >>> top_n([8, 3, 2, 7, 4], 3)
        
    """
    # Create a copy of the list to avoid modifying the original
    # if the original list is not intended to be changed
    items_copy = list(items) 

    for i in range(n):  # We only need to ensure the top n elements are in place
        for j in range(len(items_copy) - 1 - i):
            if items_copy[j] > items_copy[j + 1]:
                items_copy[j], items_copy[j + 1] = items_copy[j + 1], items_copy[j]

    # After the loops, the largest elements will be at the end of the list.
    # We take the last 'n' elements and reverse them to get descending order.
    topn = items[-n:]
    return topn[::-1]