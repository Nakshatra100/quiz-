import time 

questions = [
    ["Who is Shah Rukh Khan?", "1.WWE Wrestler", "2.Plumber", "3.Actor", "4.Astronaut", 3],
    ["What is the capital of France?", "Berlin", "Paris", "Rome", "London", 2],
    ["Which planet is known as the Red Planet?", "Earth", "Venus", "Mars", "Jupiter", 3],
    ["What is the largest mammal?", "Shark", "Blue Whale", "Elephant", "Giraffe", 2],
    ["Who wrote 'Romeo and Juliet'?", "William Shakespeare", "Jane Austen", "Charles Dickens", "Homer", 1],
    ["What is the square root of 64?", "8", "10", "6", "12", 1],
    ["Which country is known as the Land of the Rising Sun?", "India", "South Korea", "Japan", "China", 3],
    ["Who painted the Mona Lisa?", "Claude Monet", "Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh", 3],
    ["What is the fastest land animal?", "Horse", "Lion", "Cheetah", "Elephant", 3],
    ["Which ocean is the largest?", "Indian Ocean", "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean", 2],
    ["What is the smallest country in the world?", "San Marino", "Vatican City", "Monaco", "Liechtenstein", 2]
]
i=0 #i is here use for printing prizes in loop at the later part
    #using list indexing and with syntax prize[i],making increament i+=1
prizes=["1000","5000","10000","25000","450000"]

for q in questions:
    print(q[0])
    print(q[1])
    print(q[2])
    print(q[3])
    print(q[4])

    a=int(input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d->\n"))
    if q[5]==a:
        print("7 corrrrrrrrrrrrrerr!!!")
    else:
        print(f"The correct answer is {q[5]}\nBetter luck next time!")
        break
    print(f"You just won {prizes[i]}")
    i+=1
    print("next question loading.....")
    time.sleep(2)
