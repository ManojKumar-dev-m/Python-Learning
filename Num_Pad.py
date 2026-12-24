#It is an Example program for 2D Collections .
#Num Pad Using Tuples because it is ordered and Unchangeable.

num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           ("*", 0, "#")
           )

for row in num_pad:
    for num in row:
        print(num, end="  ")
    print()