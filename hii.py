#write a code to reverse a string1

class StringReverser: #class helps to create objects
    def reverse_words(self, s: str) -> str: #self=object, #s:str= object will be string, #-> str=   we will get an answer in string
        words = s.split() #s.split= splits sentence into words
        reversed_words = words[::-1] #words[::-1]= It reverses the words
        return ' '.join(reversed_words) # return ' '.join= joins the words with space in between #''=empty string input
if __name__ == "__main__": #main function
    reverser = StringReverser()#creates object
    a =input("Enter a sentence:") #take input of string
    print(reverser.reverse_words(a)) #prints the reversed string
            
#take input of string and count how many times a is there in that string

c=(input("Enter any word")) #take input of string
d=input("Enter a letter to be counted") #take input of letter to be counted
count=0 #the count is at zero initially
if d in c: #checks wether d is in c or not
    for i in c: #to check how many times letter is present in string
        if i==d: #to check if letter is equal to the letter to be counted, if yes, count will increase by 1
            count=count+1 #increase count by 1
    print(count) #prints the count
else: #if letter is not present in string
    print("The letter is not present in the word") #prints the message
    
#write a code to write no.s from 1 to 10 in reversed order

for i in range(10,-1):
    print(i)
    