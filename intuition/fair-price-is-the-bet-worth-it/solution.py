def fair_price(payouts, chances):
    # payouts: what each outcome pays, e.g. [100, 0]
    # chances: how likely each outcome is, e.g. [0.1, 0.9] (they add up to 1)
    # return what is fair to pay to play once
    
    total_sums = 0
    
    for i in range(len(payouts)):
        total_sums += (payouts[i] * (chances[i] * 100))
    
    total_sums = total_sums / 100
    
    return total_sums