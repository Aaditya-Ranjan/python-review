try:
    text=input("Enter input:")
    
    if text == "":
        print({})
    
    if text.isdigit():
        raise InputNotAStringError
    
    else:
        words=text.split()
        dict={}
        
        for word in words:
            
            enc="".join(
                map(lambda ch:chr(ord(ch)+1),word)
            )
            
            dict[word]=enc
        
        print(dict)
        
except:
    print('Error: "Input must be a string"')