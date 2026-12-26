
def conditional_probability(data, x, y):
  """
  Returns the probability 
  P(Y=y|X=x) from list of (X, Y) pairs.
  
  Args:
    data: List of (X, y) tuples
    x: value of X to condition on
    y: value of Y to check
    
  Returns:
    float: conditional probability,
    rounded to 4 decimal places
  """
  
  # Your code here
  
  counting_x = 0
  counting_y = 0
  
  for color, animal in data:
    if x == color:
      counting_x += 1
    
    if x == color and y == animal:
      counting_y += 1
      
  if counting_x == 0:
    return 0.0
    
  result = 1.0 
  result = counting_y / counting_x
  
  result = round(result, 4)
  
  return result 