import math
import numpy 

def calculate_parameters(layers: list[dict]) -> int:
    
    """
    Calculate the total number of trainable parameters
    in a neural network.
    
    Args:
        laye∫rs: List of dictionaries, each describing a layer.
        
    Returns:
        Total number of trainable parameters(int).
    """
    
    
    # Your code here
    total_parameters = 0
    
    for layer in layers:
    
        if layer["type"] == "conv2d":
            total_parameters += (layer["kernel_size"] ** 2) * layer["in_channels"] * (layer["out_channels"])
            
            if layer.get("bias", True) == True:
                total_parameters += layer["out_channels"]
        else:
            total_parameters += layer["input_size"] * layer["output_size"]
            
            if layer.get("bias", True) == True:
                total_parameters += layer["output_size"]
    

    return total_parameters
