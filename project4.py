arr=[]
print("welcome to the Data Analyzer and Transformer Program") 

while(True):
    print(''' Select an option:  
              1.Input Data
              2.Display Data summary 
              3.Calculate Factorial 
              4.Filter Data by Threshold 
              5.Sort Data
              6.Display Dataset Statistics
              7.Exit program''')
    userinput= int(input("Enter your choice: "))

    if (userinput==1):
        arr =list(map(int,input("Enter numbers separated by comma:").split(",")))
        print("Data stored successfully!")
    
    elif(userinput==2):
        print("Total elements:",len(arr))
        print("Mininum value:",min(arr))
        print("maximum value:",max(arr))
        print("sum:",sum(arr))
        print("Average:",sum(arr)/len(arr))

    elif(userinput==3):
        num=int(input("enter a number to calculate its factorial :"))
        fact=1
        for i in range(1,num+1):
         fact=fact*i
        print(fact)

    elif(userinput==4):
        threshold=int(input("Enter a threshold value  to filter out data above this value :"))
        result=list(filter(lambda x:x>= threshold,arr))
        print("Filtered data:",result)
    
    elif(userinput==5):
        print("choose sorting option:")
        print("1.Ascending")
        print("2.Descending")
        value=input("Enter choice:")
        if value=="1":
            arr.sort()
            print("sorted data in Ascending Order:",arr)
        elif value=="2":
            arr.sort(reverse=True)
            print("sorted data in Decending Order:",arr)
        else:
            print("Invalid choice!")    

    elif(userinput==6):
        print("Dataset statistics:")
        print("Mininum value:",min(arr))
        print("maximum value:",max(arr))
        print("sum:",sum(arr))
        print("Average:",sum(arr)/len(arr))

    elif(userinput==7):
        print("Thank you for using the Data Analyzer and Transformer program.goodbye!")    
        break
    else:
        print("invalid choice")    
        