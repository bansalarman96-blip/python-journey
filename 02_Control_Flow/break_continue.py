# break and continue in loops

print("BREAK example")
for i in range(1, 11):
    if i == 5:
        print("Loop stopped at", i)
        break
    print(i)

print("\n-----------------\n")

print("CONTINUE example")
for i in range(1, 11):
    if i == 5:
        print("Skipping", i)
        continue
    print(i)


# break    -> loop poora stop
# continue -> current step skip, loop aage
