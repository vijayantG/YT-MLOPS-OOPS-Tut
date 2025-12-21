a = 'x' 
b = 'y'

# print(a+b) 

from oops_proj import chatbook
user1 = chatbook()
print(user1.id)

# Using Static Mehtod direclty from class rather than obj
# chatbook.set_id(10)
# user2 = chatbook()
# print(user2.id)

# user3 = chatbook()
# print(user3.id)





# Getter and Setter 
# print(user1.get_name())
# user1.set_name("Agent x")
# print(user1.get_name())

#Function vs Mehtod are below 
# function 
# lst = [1,2,3]
# a1 = len(lst)
# print(a1)

# Method are calling manually by send_Message()
# user1 = chatbook()
# user1.send_Message()