def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    """
    Return a list where each element is the dot
    product of a row of 'a' with 'b'.

    If the number of columns in  'a' does not match the length of
    'b', return -1
    """

    dot_products = []

    if len(a) != len(b):
        return -1

    for a_list in a:

        single_dot_product = 0
        
        for i in range(len(a_list)):
            single_dot_product += (a_list[i] * b[i])


        dot_products.append(single_dot_product)
        
    return dot_products
