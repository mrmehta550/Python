name = "vishal mehta, VISHAL,vISHAAL"
print(name.title()) #cover into proper ways
print(name.lower()) #Covert into all letter into small case
print(name.upper()) #Covert into all letter into smalle letter

first_name = "vishal"
last_name = "mehtA"
full_name = F"{first_name} {last_name}" #f is f-string. f is for formate,bcz python formats the striing by replacing the name of any variable in braces with its value.
print(full_name.title())
print(f"Hello,{full_name.title()}")

#To add newline in a string,use the character combination \n
print("Language: \n\tPython\n\tC\n\tJava Script") #\t use for tab.

#Remove the whitespace from the string
favorite_language = ' python ' 
print(favorite_language.rstrip()) #remaove from the rightside
print(favorite_language.lstrip()) #remove from the leftside
print(favorite_language.strip())  #remove the whitespace from the both side