word = input("Enter a word: ").lower() 
v_count= 0
ch=''
con_count= 0
vowels = ['a', 'e', 'i', 'o', 'u']
for ch in word:
    if ch.isalpha():  
        if ch in vowels:
            v_count += 1
        else:
            con_count += 1
print("Vowels:", v_count)
print("Consonants:", con_count)
