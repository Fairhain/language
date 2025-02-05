import base

with open("script.txt", "r") as file:
    for line in file:
        line = line.strip()

        if line:
            result, error = base.run('<stdin>', line)

            if error: print(error.as_string())
            elif result: print(result)
       


        


    
