student = {
    "Website Developer":[],
    "Cybersecurity":[],
    "Documentation":[],
    "Creatives":[],
}


while True:
    student_name = input("Enter Student Name: ")
    teams = input("Enter Student teams")

    if teams == "Website Developer":
        student["Website Developer"] = student_name
        print(student)

    
