#FUNCTIONS() IN PYTHON 
#It is a name used to store block of code undder a specific name with or without parameter
#example:
def Thoheed():
    result = "Hello, I am Thoheed"
    return result
print(Thoheed())

#Parameter : It is a variable that is used to pass value to a function.
#example:
# def love_stages(Hub, Uns, Ishq, Aqeedath, Ibadath, Junoon, Mauth):
#     return f"Hub: {Hub}, Uns: {Uns}, Ishq: {Ishq}, Aqeedath: {Aqeedath}, Ibadath: {Ibadath}, Junoon: {Junoon}, Mauth: {Mauth}"


# Hub = input("Enter Hub: ")
# Uns = input("Enter Uns: ")
# Ishq = input("Enter Ishq: ")
# Aqeedath = input("Enter Aqeedath: ")
# Ibadath = input("Enter Ibadath: ")
# Junoon = input("Enter Junoon: ")
# Mauth = input("Enter Mauth: ")

# print(love_stages(Hub, Uns, Ishq, Aqeedath, Ibadath, Junoon, Mauth))
#example:
# def love_stages(Hub, Uns, Ishq, Aqeedath, Ibadath, Junoon, Mauth):
#     print(f"Hub: {Hub}, Uns: {Uns}, Ishq: {Ishq}, Aqeedath: {Aqeedath}, Ibadath: {Ibadath}, Junoon: {Junoon}, Mauth: {Mauth}")
#     return f"{Hub} it means Attracion, {Uns} it means Affection, {Ishq} it means Love, {Aqeedath} it means Devotion, {Ibadath} it means Worship, {Junoon} it means Madness, {Mauth} it means Death"
# love_stages(str(input("Enter Hub: ")), str(input("Enter Uns: ")), str(input("Enter Ishq: ")), str(input("Enter Aqeedath: ")), str(input("Enter Ibadath: ")), str(input("Enter Junoon: ")), str(input("Enter Mauth: ")))
# print(love_stages(str(input("Enter Hub: ")), str(input("Enter Uns: ")), str(input("Enter Ishq: ")), str(input("Enter Aqeedath: ")), str(input("Enter Ibadath: ")), str(input("Enter Junoon: ")), str(input("Enter Mauth: "))))

#ARGUMENTS : It is a value that is passed to a function when it is called.
#Arguments can be of three types:
#1.POSITIONAL ARGUMENTS : It is a type of argument that is passed to a function in the order in which they are defined.
#example:
def love_stages(Hub, Uns, Ishq, Aqeedath, Ibadath, Junoon, Mauth):
    return f"Hub: {Hub}, Uns: {Uns}, Ishq: {Ishq}, Aqeedath: {Aqeedath}, Ibadath: {Ibadath}, Junoon: {Junoon}, Mauth: {Mauth}"
print(love_stages("Attraction", "Affection", "Love", "Devotion", "Worship", "Madness", "Death"))
#2.KEYWORD ARGUMENTS : It is a type of argument that is passed to a function by specifying the name of the parameter.
#example:
def love_stages(Hub, Uns, Ishq, Aqeedath, Ibadath, Junoon, Mauth):
    return f"Hub: {Hub}, Uns: {Uns}, Ishq: {Ishq}, Aqeedath: {Aqeedath}, Ibadath: {Ibadath}, Junoon: {Junoon}, Mauth: {Mauth}"
print(love_stages(Hub="Attraction", Uns="Affection", Ishq="Love", Aqeedath="Devotion", Ibadath="Worship", Junoon="Madness", Mauth="Death"))
#3.DEFAULT ARGUMENTS : It is a type of argument that is passed to a function by specifying the default value of the parameter.
#example:
def love_stages(Hub="Attraction", Uns="Affection", Ishq="Love", Aqeedath="Devotion", Ibadath="Worship", Junoon="Madness", Mauth="Death"):
    return f"Hub: {Hub}, Uns: {Uns}, Ishq: {Ishq}, Aqeedath: {Aqeedath}, Ibadath: {Ibadath}, Junoon: {Junoon}, Mauth: {Mauth}"
print(love_stages())
