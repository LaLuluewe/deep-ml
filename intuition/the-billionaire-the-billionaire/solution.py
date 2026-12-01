def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person

    salaries.sort()
    
    if len(salaries) % 2 != 0:
        return salaries[int(len(salaries) / 2)]         
    else:
        return (salaries[int(len(salaries) / 2)] + salaries[(int(len(salaries) / 2) - 1)]) / 2