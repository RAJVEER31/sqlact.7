#give options and answer whether it represents a relational or non-relational database.

print("Which of the following databases is a relational database?")
print
print("B) MySQL")
answer = input("Enter your answer (A or B): ")
if answer.upper() == "B":
    print("Correct! MySQL is a relational database.")
else:
    print("Incorrect. MongoDB is a non-relational database, while MySQL is a relational database.")
print("\nWhich of the following databases is a non-relational database?")
print("A) PostgreSQL")
print("B) Cassandra")
answer = input("Enter your answer (A or B): ")
if answer.upper() == "B":
    print("Correct! Cassandra is a non-relational database.")
else:
    print("Incorrect. PostgreSQL is a relational database, while Cassandra is a non-relational database.")