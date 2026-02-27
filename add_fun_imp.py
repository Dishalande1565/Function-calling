from add_fun_imp import add

def sign_up(en,age,sal,cn):
    print(f"employee name:{en}")
    print(f"employee age:{age}")
    print(f"employee salary:{sal}")
    print(f"employee company name:{cn}")

    #positional args
if __name__=="__main__":
    sign_up("jay",24,add(10000,8000,7000),"TCS")