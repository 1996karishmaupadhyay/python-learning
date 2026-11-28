name="John"
print(name)
name_multiline="""Hi i am local variable from name_multiline
I am multiline string"""
print(name_multiline)
name_single_quote_multiline='''Hi i am local variable from name_single_quote_multiline
I am multiline string'''
print(name_single_quote_multiline)
print(name[0])
print(name[-1])
print(name[0:4])
print(name[0:4:2])
print(name[::2])
print(name[::-1])
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.strip())
print(name.replace("John","Doe"))
print(name.split("o"))
print(name.find("o"))
print(name.isalpha())
print(name.isdigit())
for i in name:
    print(i)
print("Jon" in name)