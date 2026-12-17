def permu(a,k=0):
    #lst=[]
    if k== len(a):
        print(a)
    else:
        for i in range(k,len(a)):
            a[k],a[i] =a[i],a[k]
            permu(a,k+1)
            a[k],a[i]=a[i],a[k]


li=[1,2,3] # work for n length list
k=0
permu(li)

# import os
#   folder = "logs"
#   filename = "app.log"
#   full_path = os.path.join(folder, filename) #path = os.path.join("logs", "2026", "app.log")
# # On Linux / macOS -> "logs/2026/app.log"
#
#   exists = os.path.exists(full_path) # this applicable for file and directory both
#   is_file = os.path.isfile(full_path) #print(os.path.isfile("notes.txt"))  # True if notes.txt exists and is a file ,this for file only not for directory
