clients = []
projects = []
employees = []

while True:

    print("\n=== SOFTWARE COMPANY SYSTEM ===")
    print("1. Add Client")
    print("2. View Clients")
    print("3. Add Project")
    print("4. View Projects")
    print("5. Add Employee")
    print("6. View Employees")
    print("7. Count Clients")
    print("8. Count Projects")
    print("9. Count Employees")
    print("10. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Client Name: ")
        clients.append(name)
        print("Client Added!")

    elif choice == "2":
        print("\nClients:")
        for client in clients:
            print(client)

    elif choice == "3":
        project = input("Project Name: ")
        projects.append(project)
        print("Project Added!")

    elif choice == "4":
        print("\nProjects:")
        for project in projects:
            print(project)

    elif choice == "5":
        employee = input("Employee Name: ")
        employees.append(employee)
        print("Employee Added!")

    elif choice == "6":
        print("\nEmployees:")
        for employee in employees:
            print(employee)

    elif choice == "7":
        print("Number of Clients:", len(clients))

    elif choice == "8":
        print("Number of Projects:", len(projects))

    elif choice == "9":
        print("Number of Employees:", len(employees))

    elif choice == "10":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")