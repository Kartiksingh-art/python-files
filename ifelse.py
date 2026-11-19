# wap to check whether the data is mutable or not.
data=eval(input('enter the data:'))
if type(data) in [list,set,dict]:
    print(data,'mutable Data')
else:
    print(data,"Immutable Data")