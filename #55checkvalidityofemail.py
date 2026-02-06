#55checkvalidityofemail

def isvalidEmail(email):

    if email.endswith(".com"):
                      if email[0]!="@" or email.count["@"]==-1:
                          for ch in email:
                              if ch.isalpha() or ch.isdigit() or ch==" " or ch=="." or ch=="@":
                                  
                                   continue
                              else:
                                   return False

                          else:
                              return True

                      else:
                          return False
                          
                                  
    else:
        return False
            
                         
email=(input("Enter an email:"))
if isvalidEmail(email):
    print("It is a valid email.")
else:
    print("Not a valid email.")
                        
                                              
                            
                      

                    
       
                
                
        

    
                        
                        
                      
