score = 0 
tQ1 = 0
total_Question = 0
import random 
print('''Welcome to the Quick Binary revsion, 
        it wil recall conversion of vice-versa.\t
        ------ All The Best ------\t\t
        Instruction\t\t\t
        a. If you type exit it will break your Quiz.\b
        b. There are two option for revison:\b 
            1.  decimal to binary.\b 
            2.  binary to decimal.''')
choice=input("What do you want to solve:")
if choice==1 or 2:
    if int(choice)==1:
        b = int(input('How many quetsion do you want solve: '))
        while True: 
                r = random.randint(0,100) 
                n = bin(r)[2:] 
                c = print(f'convert {r} into binary.')              
                a = input('Enter the binary number: ') 
                if(a=="exit"):
                    break
                elif(a==n): 
                    print('✅You are right.KEEP IT UP....')
                    score+=1
                    total_Question+=1
                elif(a!=n):
                    print(f'❌ You are incorrect. The actual answer is {n} ')
                    total_Question+=1
                else:
                    print('Keyboard Error occured..... ')
                    break
                if (total_Question==b):break 
                print(f'''final report
                score = {int(score)}\b
                total question {int(total_Question+tQ1)}\b
                wrong answer {int(total_Question+tQ1 - score)}\b
                right answer {int(score)}\b
                thank you binary ninja.''')
    if int(choice)==2:
        e = input('How many quetsion do you want solve: ')
        while True:
                            r = random.randint(0,100) 
                            binary = bin(r)[2:]
                            d = print(f'convert {binary} into decimal.') 
                            m = input('Enter the decimal number: ') 
                            if(m=="exit"):
                                  break
                            elif(int(m)==r): 
                                print('✅You are right.KEEP IT UP....')
                                score+=1
                                tQ1+=1
                                
                            elif(int(m)!=r):
                                print(f' ❌ You are incorrect. The actual answer is {r} ')
                                tQ1+=1
                           
                            else:
                                print('Keyboard Error occured..... ')
                                break
                            if(tQ1==int(e)):
                                 break
                            print(f'''final report
                            score = {int(score)}\b
                            total question {int(total_Question+tQ1)}\b
                            wrong answer {int(total_Question+tQ1 - score)}\b
                            right answer {int(score)}\b
                            thank you binary ninja.''')
print('''Program overed...
Run it again.....\t''')