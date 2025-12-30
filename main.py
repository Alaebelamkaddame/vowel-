def voel():
    print("------VOEL APP------")
    word = input("Enter The World : ")
    vowels = "aeiou"
    count = 0

    for letters in word.lower:
        if letters in  vowels:
            count +=1
        break

    print("Number of vowels:", count)