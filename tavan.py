
number = int(input("لطفا یک عدد دو رقمی وارد کنید: "))


digit1 = number // 10  
digit2 = number % 10

result1 = digit1 ** digit2
result2 = digit2 ** digit1

print(f"رقم اول به توان رقم دوم: {result1}")
print(f"رقم دوم به توان رقم اول: {result2}")
