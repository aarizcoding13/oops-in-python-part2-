class emplyee:

    def __init__(self):
        print("employee created")

    def __del__(self):
        print("destructor called")

def create_obj():
    print("making object ...")
    obj  = emplyee()
    print("function end ...")
    return obj 

print("calling create_obj() function ")
create_obj()
print("program end...")
