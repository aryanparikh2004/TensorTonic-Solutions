import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here

    entry=[]
    nums=[]
    
    counter=0;

    for i in range(len(A[0])):
        for j in range(len(A)):
            entry.append(A[j][i])
        nums.append(entry)
        entry=[]
        
            
    

 
    
        
    
    return (nums)
