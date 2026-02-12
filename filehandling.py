#open(filename,mode)
#mode w-write,r-read,a-append, x-create
x=open('example.try',"r")
print(x.read())
x.close()
#write
y=open('demo.txt',"w")
y.write("hello world")
y.close()
#append
z=open('example.try',"a")
z.write('\n This is some appended text')
z.close()
#read
x=open('example.try',"r")
print(x.read())
x.close()
