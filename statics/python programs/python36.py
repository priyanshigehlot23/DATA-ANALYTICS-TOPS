quiz={
    1:{
        "que":"what is your name",
        "ans":"my name is priyanshi"
    },
    2:
    {
        "que":"what are you doing",
        "ans":"I AM learning python",

    },
    3:{
        "que":"what is your favourite colour",
        "ans":"my fav color is yellow"

    }
}
#print(quiz)
#print(len(quiz))
#print(quiz[1])
for i in range (1,len(quiz)+1):
    print(f"que.({i}) {quiz[i]["que"]}")
    ans=input("enter your answere:")
    if ans==quiz[i]["ans"]:
        print("correct answere")
    else:
        print("wrong answer")
